#!/usr/bin/env python3
"""Compile the findings of every clickbytes project into README.md. Standard library only (plus `git`, `gh`,
and optionally `opencode` on PATH).

    python scripts/compile.py                 every project; reuse the cache where the project has not moved
    python scripts/compile.py --force         read every project again
    python scripts/compile.py --only NAME     one project (repeatable)
    python scripts/compile.py --no-llm        never call opencode; projects without records get a plain entry

How a project is read, in order:

1. `tools/findings.py` exists: it is run, and its JSON (schema `clickbytes-findings/1`) is taken as is.
2. `tools/records.py` and `tools/generate.py` exist (a project made from research-boilerplate before
   findings.py was added): `scripts/vendor/findings.py` is copied into its tools and run.
3. Otherwise opencode reads the clone and writes a summary in the same shape, marked `"source": "summary"`.
   If opencode is missing or fails, the entry holds the description and the README's first paragraph.

Each project's JSON is cached in `findings/<name>.json` with the commit it was read at, so a project that has not
moved costs nothing. The README is rewritten only between `<!-- findings:start -->` and `<!-- findings:end -->`.
"""

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

from lab_scope import allowed

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = os.path.join(ROOT, "index.json")
CACHE = os.path.join(ROOT, "findings")
README = os.path.join(ROOT, "README.md")
VENDOR = os.path.join(ROOT, "scripts", "vendor", "findings.py")
PROMPTS = os.path.join(ROOT, "scripts", "prompts")
# The written highlights, keyed by the facts they were written from: the same facts never cost a second call,
# and the README does not change from one run to the next while no project moves.
HIGHLIGHTS = os.path.join(ROOT, "highlights.cache.json")
START, END = "<!-- findings:start -->", "<!-- findings:end -->"
# Bump when the way a project is read changes, so that the cache is read again.
GENERATOR = 3

STATUS_WEIGHT = {"derived": 5, "reproduced": 4, "refuted": 4, "computed": 3, "checked": 3, "supported": 3,
                 "reported": 1, "open": 1, "assumed": 0, "withdrawn": 0}
NOVELTY_WEIGHT = {"new": 3, "reformulation": 1, "unknown": 0, "known": -1}
STANDING_OUT = ("refuted", "withdrawn")


def log(msg):
    print(msg, flush=True)


def run(args, cwd=None, timeout=600, env=None):
    return subprocess.run(args, cwd=cwd, capture_output=True, timeout=timeout, env=env)


SECRET = re.compile(r"TOKEN|SECRET|PASSWORD|API_KEY|CREDENTIAL", re.I)


def clean_env():
    """The environment for code that comes from a project: nothing that looks like a credential."""
    return {k: v for k, v in os.environ.items() if not SECRET.search(k)}


def text(b):
    return (b or b"").decode("utf-8", "replace")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, content):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


# --- which projects -------------------------------------------------------------------------------------------

def projects(cfg, only):
    visibility = [] if cfg.get("include_private") is True else ["--visibility", "public"]
    r = run(["gh", "repo", "list", cfg["owner"], "--limit", "500", *visibility, "--json",
             "name,description,url,isArchived,isFork,isPrivate,pushedAt,isEmpty"])
    if r.returncode != 0:
        sys.exit("gh repo list failed: check credentials and connectivity")
    skip = set(cfg.get("exclude", [])) | {cfg.get("index_repo", "clickbytes")}
    out = []
    for p in json.loads(text(r.stdout)):
        if p["name"] in skip or p["isArchived"] or p["isFork"]:
            continue
        if p["isPrivate"] and cfg.get("include_private") is not True:
            continue
        if only and p["name"] not in only:
            continue
        out.append(p)
    order = cfg.get("order", [])
    out.sort(key=lambda p: (order.index(p["name"]) if p["name"] in order else len(order), p["name"]))
    return out


def head(owner, name):
    r = run(["gh", "api", "repos/%s/%s/commits/HEAD" % (owner, name), "--jq", ".sha"], timeout=60)
    return text(r.stdout).strip() if r.returncode == 0 else ""


def clone(owner, name, into):
    r = run(["gh", "repo", "clone", "%s/%s" % (owner, name), into, "--", "--depth", "1", "-q"], timeout=300)
    if r.returncode != 0:
        raise RuntimeError("clone failed")


# --- one shape for everything that reaches the page -----------------------------------------------------------

SCHEMA = "clickbytes-findings/1"


def s_(v, limit=0):
    """Any value as one line of text; None, lists and objects become ''."""
    if not isinstance(v, (str, int, float)) or isinstance(v, bool):
        return ""
    v = " ".join(str(v).split())
    return v if not limit or len(v) <= limit else v[:limit - 1].rstrip() + "…"


def safe_path(v):
    """A path inside the repository, or ''."""
    v = re.sub(r"^(\./)+", "", s_(v))
    if not v or v.startswith(("/", "~")) or ".." in v.split("/") or "://" in v or "\\" in v:
        return ""
    return v


CLUE_KEYS = (("id", 40), ("title", 300), ("status", 30), ("step", 40), ("shown", 40), ("certainty", 5),
             ("discriminates", 5), ("strength", 5), ("introduced", 30), ("observed", 400),
             ("standard_explanation", 400))


def shared_scale(d):
    """The optional `road` and `clues` of a project's findings, in a fixed shape; a key is present only when the
    project printed something usable, so a project without them is read exactly as before."""
    out = {}
    road = d.get("road")
    if isinstance(road, dict) and isinstance(road.get("steps"), list):
        steps = []
        for st in road["steps"]:
            if isinstance(st, dict) and s_(st.get("step")):
                one = lambda v: [s_(x, 40) for x in v if s_(x)] if isinstance(v, list) else []
                steps.append({"step": s_(st.get("step"), 40), "shown": one(st.get("shown")),
                              "claims": [safe_id(x) for x in one(st.get("claims")) if safe_id(x)]})
        if steps:
            out["road"] = {"steps": steps}
    clues = d.get("clues")
    if isinstance(clues, list):
        kept = []
        for c in clues:
            if isinstance(c, dict) and s_(c.get("title")):
                one = {k: s_(c.get(k), n) for k, n in CLUE_KEYS}
                one["path"] = safe_path(c.get("path"))
                for key in ("cites", "dois"):
                    items = [s_(x, 200) for x in c.get(key, []) if s_(x)] if isinstance(c.get(key), list) else []
                    one[key] = items[:20]
                kept.append(one)
        if kept:
            out["clues"] = kept
    return out


def safe_id(v):
    return re.sub(r"[^A-Za-z0-9._-]", "", v)[:40]


def normalise(d, name, url):
    """Whatever a project printed, a model answered or the cache held, in the one shape the page is built from.
    Nothing here raises: a field of the wrong type becomes empty, a claim without a title is dropped, a claim
    printed twice is kept once, and two claims that share an id get distinct ones."""
    d = d if isinstance(d, dict) else {}
    out = {"schema": SCHEMA, "title": s_(d.get("title"), 120) or name, "repository": url,
           "version": s_(d.get("version"), 30) or None, "state": s_(d.get("state"), 30) or None,
           "released": d.get("released") if isinstance(d.get("released"), dict) else None,
           "hypothesis": s_(d.get("hypothesis"), 1200) or None,
           "counts": d.get("counts") if isinstance(d.get("counts"), dict) else None,
           "claims": [], "overturned": [], "last_iteration": None, "open_questions": [],
           "source": s_(d.get("source"), 20) or "project"}
    seen, used = set(), set()
    claims = d.get("claims") if isinstance(d.get("claims"), list) else []
    for n, c in enumerate([c for c in claims if isinstance(c, dict)], start=1):
        title = s_(c.get("title"), 300)
        if not title:
            continue
        cid = s_(c.get("id"), 40) or "F-%02d" % n
        if (cid, title) in seen:
            continue
        seen.add((cid, title))
        base, k = re.sub(r" \(\d+\)$", "", cid), 1
        cid = base
        while cid in used:
            k += 1
            cid = "%s (%d)" % (base, k)
        used.add(cid)
        out["claims"].append({"id": cid, "path": safe_path(c.get("path")), "title": title,
                              "type": s_(c.get("type"), 30), "status": s_(c.get("status"), 30) or "reported",
                              "novelty": s_(c.get("novelty"), 30) or "unknown",
                              "statement_check": s_(c.get("statement_check"), 30) or "not compared",
                              "introduced": s_(c.get("introduced"), 30), "statement": s_(c.get("statement"), 600)})
        # Optional: how much the project itself says the claim weighs, 0 to 2. It only orders; nothing else reads it.
        w = c.get("weight")
        if isinstance(w, (int, float)) and not isinstance(w, bool) and w == w:
            out["claims"][-1]["weight"] = max(0, min(2, w))
        # Optional, kept as the project printed them so that two projects can be set beside each other: where the
        # claim stands on the project's own scale (`step`, `shown`) and the published work it rests on, as
        # bibliography keys and DOIs. Nothing here orders or ranks.
        for key, limit in (("step", 40), ("shown", 40)):
            if s_(c.get(key)):
                out["claims"][-1][key] = s_(c.get(key), limit)
        for key in ("cites", "dois"):
            items = [s_(x, 200) for x in c.get(key, []) if s_(x)] if isinstance(c.get(key), list) else []
            if items:
                out["claims"][-1][key] = items[:20]
    out["overturned"] = [c["id"] for c in out["claims"] if c["status"] in STANDING_OUT]
    it = d.get("last_iteration")
    if isinstance(it, dict) and (s_(it.get("decision")) or s_(it.get("title"))):
        out["last_iteration"] = {"id": s_(it.get("id"), 40), "path": safe_path(it.get("path")),
                                 "title": s_(it.get("title"), 300), "question": s_(it.get("question"), 40),
                                 "closed": s_(it.get("closed"), 20), "decision": s_(it.get("decision"), 400),
                                 "direction": s_(it.get("direction"), 20) or None}
    out.update(shared_scale(d))
    questions = d.get("open_questions") if isinstance(d.get("open_questions"), list) else []
    for q in questions:
        t = s_(q.get("title"), 300) if isinstance(q, dict) else s_(q, 300)
        if t:
            needs = q.get("needs") if isinstance(q, dict) and isinstance(q.get("needs"), list) else []
            out["open_questions"].append({"id": s_(q.get("id"), 40) if isinstance(q, dict) else "", "title": t,
                                          "needs": [s_(x, 30) for x in needs if s_(x)]})
    return out


def load_cache(path):
    """A cached project, normalised, or None when the file is missing or is not one."""
    try:
        d = json.loads(read(path))
        meta = d["_index"]
        if not (isinstance(meta, dict) and s_(meta.get("name")) and s_(meta.get("url")).startswith("https://")):
            return None
    except Exception:
        return None
    if os.path.basename(path).casefold() != (s_(meta["name"]) + ".json").casefold():
        return None
    out = normalise(d, s_(meta["name"]), s_(meta["url"]))
    out["_index"] = {"sha": s_(meta.get("sha")), "generator": meta.get("generator"), "name": s_(meta["name"]),
                     "url": s_(meta["url"]), "description": s_(meta.get("description")),
                     "pushed": s_(meta.get("pushed"), 10), "stale": bool(meta.get("stale")),
                     "read_sha": s_(meta.get("read_sha")) or s_(meta.get("sha"))}
    return out


# --- reading one project --------------------------------------------------------------------------------------

def from_records(work):
    """Strategies 1 and 2: the project's own findings.py, then the vendored one in a boilerplate-shaped project.
    The code is the project's, so it runs without this job's credentials."""
    if __package__:
        from .findings_contract import validate_export
    else:
        from findings_contract import validate_export
    tries = []
    own = os.path.join(work, "tools", "findings.py")
    if os.path.isfile(own):
        tries.append((own, "project"))
    if os.path.isfile(os.path.join(work, "tools", "records.py")) and \
            os.path.isfile(os.path.join(work, "tools", "generate.py")):
        script = os.path.join(work, "tools", "_index_findings.py")
        shutil.copyfile(VENDOR, script)
        tries.append((script, "vendored"))
    for script, source in tries:
        try:
            r = run([sys.executable, script], cwd=work, timeout=180, env=clean_env())
        except subprocess.TimeoutExpired:
            log("  findings.py (%s) timed out" % source)
            continue
        if r.returncode != 0:
            log("  findings.py failed (%s)" % source)
            continue
        try:
            data = validate_export(json.loads(text(r.stdout)))
        except (ValueError, RecursionError):
            log("  findings.py (%s) returned an invalid export" % source)
            continue
        data["source"] = source
        return data
    return None


def extract_json(out):
    m = re.search(r"```(?:json)?\s*(\{.*\})\s*```", out, re.S)
    raw = m.group(1) if m else out[out.find("{"):out.rfind("}") + 1]
    return json.loads(raw)


ANSI = re.compile(r"\x1b\[[0-9;]*m")


def opencode(prompt, models, accept, timeout=300):
    """What the first model of the list answers in a form `accept` takes, or an error.

    The model is run in an empty directory with everything it needs in the prompt: let loose as an agent in a
    clone, it went looking outside it and took minutes. Free models come and go, so the config names several."""
    exe = shutil.which("opencode")
    if not exe:
        raise RuntimeError("opencode is not on PATH")
    errors = []
    env = clean_env()
    if "OPENCODE_API_KEY" in os.environ:
        env["OPENCODE_API_KEY"] = os.environ["OPENCODE_API_KEY"]
    empty = tempfile.mkdtemp(prefix="index-llm-")
    try:
        for model in ([models] if isinstance(models, str) else models):
            try:
                r = run([exe, "run", "-m", model, prompt], cwd=empty, timeout=timeout, env=env)
            except subprocess.TimeoutExpired:
                errors.append("%s: timed out" % model)
                continue
            out = ANSI.sub("", text(r.stdout))
            try:
                return accept(out)
            except Exception:
                # The model's diagnostics and invalid responses may echo input or credentials.
                errors.append("%s: invalid response (exit %d)" % (model, r.returncode))
    finally:
        shutil.rmtree(empty, ignore_errors=True)
    raise RuntimeError("no model answered; " + " | ".join(errors))


# What a summary is written from, read from the clone by this script: the README, the other top-level notes, and
# the head of every record in the folders where research repositories keep them.
NOTES_SKIP = {"AGENTS.md", "CLAUDE.md", "TODO.md", "CHANGELOG.md", "VERSIONS.md", "CONTRIBUTING.md"}
RECORD_DIRS = ["claims", "registry", "register", "cards", "conjectures", "research", "findings", "results",
               "questions", "threads", "paradoxes", "directions", "analyses", "analysis"]
# Characters of repository text in one prompt. The prompt is one command-line argument, which Linux caps at 128 KiB.
BUDGET = 45000


def context(work):
    parts, used = [], 0

    def add(label, body, cap):
        nonlocal used
        body = body.strip()
        if not body or used >= BUDGET:
            return
        body = body[:min(cap, BUDGET - used)]
        parts.append("=== %s ===\n%s" % (label, body))
        used += len(body)

    tops = sorted(os.listdir(work))
    add("top-level entries", "\n".join(n + ("/" if os.path.isdir(os.path.join(work, n)) else "")
                                       for n in tops if not n.startswith(".")), 3000)
    readme = next((n for n in tops if n.lower() == "readme.md"), None)
    if readme:
        add(readme, read(os.path.join(work, readme)), 15000)
    for n in tops:
        if n.lower().endswith(".md") and n != readme and n not in NOTES_SKIP:
            add(n, read(os.path.join(work, n)), 6000)
    for d in RECORD_DIRS:
        base = os.path.join(work, d)
        if not os.path.isdir(base):
            continue
        for folder, dirs, names in os.walk(base):
            dirs.sort()
            for n in sorted(names):
                if n.endswith(".md"):
                    p = os.path.join(folder, n)
                    add(os.path.relpath(p, work), read(p), 1200)
    return "\n\n".join(parts)


def take_summary(out):
    got = extract_json(out)
    if not isinstance(got, dict) or not isinstance(got.get("findings"), list):
        raise ValueError("not a summary")
    return got


def first_paragraph(work):
    for name in ("README.md", "README.MD", "readme.md"):
        p = os.path.join(work, name)
        if os.path.isfile(p):
            for block in re.split(r"\n\s*\n", read(p)):
                block = block.strip()
                if block and not block.startswith(("#", "<!--", "[!", "![", "|", "```")):
                    return " ".join(block.split())[:600]
    return ""


def from_summary(work, p, cfg, use_llm):
    """Strategy 3: opencode reads the clone and answers in the shape of clickbytes-findings/1."""
    base = {"schema": "clickbytes-findings/1", "title": p["name"], "repository": p["url"], "version": None,
            "state": None, "released": None, "hypothesis": p.get("description") or first_paragraph(work) or None,
            "counts": None, "claims": [], "overturned": [], "last_iteration": None, "open_questions": []}
    if not use_llm:
        base["source"] = "plain"
        return base
    try:
        prompt = read(os.path.join(PROMPTS, "summarize.md")).replace("{{name}}", p["name"]).replace(
            "{{description}}", p.get("description") or "").replace("{{files}}", context(work))
        got = opencode(prompt, cfg["model"], take_summary)
    except Exception as e:  # the index is compiled anyway; the entry says how it was made
        log("  summary failed: %s" % type(e).__name__)
        base["source"] = "plain"
        return base
    base["title"] = got.get("title") or base["title"]
    base["hypothesis"] = got.get("hypothesis") or base["hypothesis"]
    for f in [f for f in got["findings"] if isinstance(f, dict)][:12]:
        status = f.get("status") if f.get("status") in ("supported", "refuted", "open", "reported") else "reported"
        # A path the model names is linked only if the file is there: a link to nothing is worse than none.
        path = safe_path(f.get("path"))
        if path and not os.path.exists(os.path.join(work, path)):
            path = ""
        base["claims"].append({"id": f.get("id"), "path": path, "title": f.get("title"), "type": "summary",
                               "status": status, "statement": f.get("statement")})
    questions = got.get("open_questions") if isinstance(got.get("open_questions"), list) else []
    base["open_questions"] = questions[:5]
    base["source"] = "summary"
    return base


def read_project(p, cfg, force, use_llm):
    owner, name = cfg["owner"], p["name"]
    cached_path = os.path.join(CACHE, name + ".json")
    if p.get("isEmpty") is True:
        # A newly registered empty repository has no HEAD to clone.
        data = unread(p)
        data["source"] = "plain"
        write(cached_path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")
        return data
    cached = load_cache(cached_path)
    sha = head(owner, name)
    if not force and cached:
        meta = cached["_index"]
        # An entry that lacks its summary, or holds the summary of an earlier commit, is read again whenever
        # opencode may be called: it may answer this time.
        again = use_llm and (cached["source"] in ("plain", "unread") or meta["stale"])
        if sha and meta["sha"] == sha and meta["generator"] == GENERATOR and not again:
            log("  unchanged at %s, from the cache" % sha[:7])
            return cached
    tmp = tempfile.mkdtemp(prefix="index-")
    try:
        work = os.path.join(tmp, name)
        clone(owner, name, work)
        data = normalise(from_records(work) or from_summary(work, p, cfg, use_llm), name, p["url"])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    index = {"sha": sha, "generator": GENERATOR, "name": name, "url": p["url"],
             "description": p.get("description") or "", "pushed": (p.get("pushedAt") or "")[:10],
             "stale": False, "read_sha": sha}
    if data["source"] == "plain" and cached and cached["source"] == "summary":
        # No model answered. The summary of an earlier commit says more than a bare description, so it stays,
        # marked, until a model answers.
        data, index["read_sha"] = cached, cached["_index"]["read_sha"]
        index["stale"] = index["read_sha"] != sha
        log("  no summary this time: the one of %s is kept" % index["read_sha"][:7])
    data["_index"] = index
    write(cached_path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    log("  read from %s at %s" % (data["source"], sha[:7]))
    return data


def unread(p):
    """A project that could not be read and has no cache: its name and description, so that it is not dropped."""
    data = normalise({"hypothesis": p.get("description"), "source": "unread"}, p["name"], p["url"])
    data["_index"] = {"sha": "", "generator": GENERATOR, "name": p["name"], "url": p["url"],
                      "description": p.get("description") or "", "pushed": (p.get("pushedAt") or "")[:10],
                      "stale": False, "read_sha": ""}
    return data


# --- ranking and the page -------------------------------------------------------------------------------------

def score(claim, project):
    if claim.get("type") == "assumption" or claim.get("status") == "withdrawn":
        return None
    s = STATUS_WEIGHT.get(claim.get("status"), 0) + NOVELTY_WEIGHT.get(claim.get("novelty"), 0)
    if claim.get("statement_check") in ("found", "found in part"):
        s += 0.5
    s += claim.get("weight", 0)
    v = project.get("version") or ""
    if v and claim.get("introduced") and claim["introduced"].split(".")[:2] == v.split(".")[:2]:
        s += 1  # introduced in the version now on main: recent
    return s


def link(project, claim):
    url = project["_index"]["url"]
    if claim.get("path"):
        return "%s/blob/HEAD/%s" % (url, claim["path"])
    return url


def cell(s, limit=0):
    s = " ".join((s or "").split()).replace("|", "\\|")
    return s if not limit or len(s) <= limit else s[:limit - 1].rstrip() + "…"


def candidates(data, per_project, total):
    """The findings shown first. Every project that has one is represented by its best before any project gets a
    second: a project whose results are checks of known work would otherwise never be seen beside new ones."""
    first, rest = [], []
    for proj in data:
        scored = [(score(c, proj), c) for c in proj.get("claims", [])]
        scored = sorted([x for x in scored if x[0] is not None], key=lambda x: -x[0])[:per_project]
        first += [(s, proj, c) for s, c in scored[:1]]
        rest += [(s, proj, c) for s, c in scored[1:]]
    first.sort(key=lambda x: -x[0])
    rest.sort(key=lambda x: -x[0])
    out = first[:total]
    out += rest[:max(0, total - len(out))]
    out.sort(key=lambda x: -x[0])
    return out


def narrative(top, cfg, use_llm):
    if not top or not cfg.get("narrative", True):
        return ""
    facts = [{"project": p["title"], "id": c["id"], "link": link(p, c), "title": c["title"],
              "status": c["status"], "novelty": c["novelty"], "statement": c["statement"]} for _, p, c in top]
    key = hashlib.sha256(json.dumps([facts, cfg["model"]], sort_keys=True).encode("utf-8")).hexdigest()
    previous = ""
    try:
        cached = json.loads(read(HIGHLIGHTS))
        previous = cached["text"] if isinstance(cached.get("text"), str) else ""
        if cached.get("key") == key and previous:
            return previous
    except Exception:
        pass
    links = {f["link"] for f in facts}
    # A stale bullet may combine a current citation with an excluded project's summary.
    standing_in = ""
    if cfg.get("include_private") is True:
        standing_in = "\n".join(line for line in previous.split("\n") if any(l in line for l in links))
    if not use_llm:
        return standing_in
    prompt = read(os.path.join(PROMPTS, "highlights.md")).replace("{{facts}}", json.dumps(facts, indent=1,
                                                                                       ensure_ascii=False))
    def take(out):
        m = re.search(r"<highlights>(.*?)</highlights>", out, re.S)
        if not m:
            raise ValueError("no <highlights> block")
        # Keep only bullets that link to a fact given: a sentence that cites nothing is not taken.
        lines = [line.strip() for line in m.group(1).split("\n")]
        kept = "\n".join(line for line in lines if line.startswith("- ") and any(l in line for l in links))
        if not kept:
            raise ValueError("no bullet cites a given finding")
        return kept

    try:
        kept = opencode(prompt, cfg["model"], take)
    except Exception as e:
        log("highlights failed: %s" % type(e).__name__)
        return standing_in
    if kept:
        write(HIGHLIGHTS, json.dumps({"key": key, "text": kept}, indent=2, ensure_ascii=False) + "\n")
    return kept


def standing(p):
    claims = p.get("claims", [])
    return len([c for c in claims if c["status"] not in STANDING_OUT]), len(p.get("overturned", []))


def label(text):
    """The text of a link, in a table or out of one: no pipe that ends a cell, no bracket that ends the link."""
    return cell(text).replace("[", "\\[").replace("]", "\\]")


def page(data, cfg, use_llm):
    top = candidates(data, cfg.get("per_project", 3), cfg.get("top", 10))
    out = [START, "",
           "<!-- Compiled by .github/workflows/compile.yml from every project's findings. Edits between the "
           "markers are overwritten. -->", ""]
    out += ["## Most interesting findings", ""]
    story = narrative(top, cfg, use_llm)
    if story:
        out += [story, ""]
    if top:
        out += ["| Finding | Project | Status | Novelty |", "| --- | --- | --- | --- |"]
        for _, p, c in top:
            out.append("| [%s](%s) %s | [%s](%s) | %s | %s |" % (
                label(c["id"]), link(p, c), cell(c["title"], 160), label(p["title"]), p["_index"]["url"],
                cell(c["status"]), cell(c["novelty"]) if c["novelty"] != "unknown" else "–"))
        out.append("")
    else:
        out += ["No project has recorded a finding yet.", ""]
    out += ["## Projects", "", "| Project | Version | Claims standing | Overturned | Last push | Read from |",
            "| --- | --- | --- | --- | --- | --- |"]
    for p in data:
        up, down = standing(p)
        ver = cell(p.get("version")) or "–"
        if p.get("state") == "in progress":
            ver += " (in progress)"
        out.append("| [%s](%s) | %s | %s | %s | %s | %s |" % (
            label(p["title"]), p["_index"]["url"], ver, up, down, cell(p["_index"]["pushed"]) or "–", cell(p["source"])))
    out.append("")
    for p in data:
        out += ["### [%s](%s)" % (label(p["title"]), p["_index"]["url"]), ""]
        if p.get("hypothesis"):
            out += ["> " + cell(p["hypothesis"], 700).replace("\\|", "|"), ""]
        it = p.get("last_iteration")
        if it:
            way = (" · cut %s" % it["direction"]) if it.get("direction") else ""
            out += ["- **Last decision** (%s, %s%s): %s" % (cell(it["id"]) or "–", it.get("closed") or "–", way,
                                                            cell(it.get("decision") or it.get("title"), 300))]
        ranked = sorted([(s, c) for s, c in ((score(c, p), c) for c in p.get("claims", [])) if s is not None],
                        key=lambda x: -x[0])
        for s, c in ranked[:cfg.get("per_project_list", 5)]:
            out.append("- [%s](%s) · %s · %s" % (label(c["id"]), link(p, c), cell(c["status"]), cell(c["title"], 200)))
        fallen = [c for c in p.get("claims", []) if c["status"] in STANDING_OUT]
        if fallen:
            out.append("- **Overturned:** " + "; ".join("[%s](%s) %s" % (label(c["id"]), link(p, c), cell(c["title"], 120))
                                                       for c in fallen[:5]))
        if p["source"] == "unread":
            out.append("- *This repository could not be read on the last run.*")
        elif p["source"] in ("summary", "plain"):
            out.append("- *This entry is a %s of the repository, not computed from records.*" %
                       ("machine summary" if p["source"] == "summary" else "plain description"))
        if p["_index"].get("stale"):
            out.append("- *The summary is of an earlier commit (%s); the repository has moved since.*"
                       % p["_index"]["read_sha"][:7])
        out.append("")
    out.append(END)
    return "\n".join(out)


def splice(readme, block, cfg):
    """The README with the block between the markers replaced. A README with one marker missing, or with markers
    twice or out of order, keeps what stands before the first marker and gets one block."""
    ok = readme.count(START) == 1 and readme.count(END) == 1 and readme.index(START) < readme.index(END)
    if ok:
        return readme[:readme.index(START)] + block + readme[readme.index(END) + len(END):]
    cut = min([readme.index(m) for m in (START, END) if m in readme] or [len(readme)])
    head = readme[:cut].rstrip()
    if not head:
        head = "# %s\n\n%s" % (cfg.get("title", "clickbytes"), cfg.get("intro", ""))
    return head.rstrip() + "\n\n" + block + "\n"


def verify(readme, data):
    """What must hold of the page before it is written. A list of what does not."""
    wrong = []
    if readme.count(START) != 1 or readme.count(END) != 1 or readme.index(START) > readme.index(END):
        wrong.append("the markers are not one pair in order")
    for p in data:
        if "](%s)" % p["_index"]["url"] not in readme:
            wrong.append("%s is not on the page" % p["_index"]["name"])
    inside = readme[readme.index(START):readme.index(END)] if not wrong else ""
    for line in inside.split("\n"):
        if line.startswith("|") and len(re.findall(r"(?<!\\)\|", line)) not in (5, 7):
            wrong.append("a table row has the wrong number of cells: %s" % line[:80])
    return wrong


def main(argv):
    cfg = json.loads(read(CONFIG))
    force, use_llm = "--force" in argv, "--no-llm" not in argv
    only = [argv[i + 1] for i, a in enumerate(argv) if a == "--only" and i + 1 < len(argv)]
    data, failed = [], []
    scope = json.loads(read(os.path.join(ROOT, "registry", "public-scope.json")))
    listed = projects(cfg, [])
    visible = allowed([p["name"] for p in listed], scope, public_only=cfg.get("include_private") is not True)
    listed = [p for p in listed if p["name"] in visible]
    for p in listed:
        cached = load_cache(os.path.join(CACHE, p["name"] + ".json"))
        if only and p["name"] not in only and cached:
            data.append(cached)
            continue
        log("%s" % p["name"])
        try:
            data.append(read_project(p, cfg, force, use_llm))
        except Exception as e:  # one broken project does not stop the index, and does not leave it
            log("  FAILED: %s" % type(e).__name__)
            failed.append(p["name"])
            data.append(cached or unread(p))
    # A cache file of a repository that is gone, archived or excluded is removed: findings/ holds what is shown.
    names = {p["name"] for p in listed}
    for n in sorted(os.listdir(CACHE)) if os.path.isdir(CACHE) else []:
        if n.endswith(".json") and n[:-5] not in names:
            os.remove(os.path.join(CACHE, n))
            log("removed findings/%s: the repository is no longer listed" % n)
    old = read(README) if os.path.isfile(README) else ""
    new = splice(old, page(data, cfg, use_llm), cfg)
    wrong = verify(new, data)
    if wrong:
        for w in wrong:
            log("::error::README not written: %s" % w)
        return 2
    if new != old:
        write(README, new)
        log("README.md rewritten")
    else:
        log("README.md unchanged")
    if failed:
        log("::warning::could not be read, shown from the cache or by description: %s" % ", ".join(failed))
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
            f.write("failed=%s\n" % " ".join(failed))
    return 1 if failed and "--require-complete" in argv else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
