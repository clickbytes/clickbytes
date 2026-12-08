#!/usr/bin/env python3
"""Who each project rests on: a contributors list per project, built from what the project cites.

    python scripts/contributors.py                  the physics domain
    python scripts/contributors.py --domain all     every domain
    python scripts/contributors.py --offline        no lookups; unresolved identifiers stay as they are

For every project it reads the tracked text files (.md, .py, .bib, .tex, .toml, .cff) at the head of the default
branch of the local checkout, and collects:

  1. structured records: references.bib entries (with the reading level of the sources/ record that names the key)
     and literature/*.md records with TOML front matter (dessert);
  2. every arXiv identifier and DOI, resolved to authors, title and year through the arXiv and Crossref APIs
     (cached in contributors.cache.json, so a rerun asks only for new identifiers);
  3. author-year citations in prose ("Kaloper and Padilla 2014", "Dicke (1962)"), attached to a resolved work of
     the same first author and year when there is one, else listed as cited in prose only.

It writes <domain>/contributors/<repository>.md and <domain>/contributors/README.md. A name in these lists is
credit, not endorsement. The reading level is the project's own record where it keeps one; an identifier alone
says the work is cited, not that it was read.
"""

import collections
import datetime
import json
import os
import re
import subprocess
import sys
import time
import unicodedata
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAINS = os.path.join(ROOT, "domains.json")
LOCAL = os.path.join(ROOT, "workspace.local.json")
CACHE = os.path.join(ROOT, "contributors.cache.json")
OWNER = "clickbytes"
UA = "lab-contributors-index/1.0"
TEXT = (".md", ".py", ".bib", ".tex", ".toml", ".cff", ".txt")
MAX_AUTHORS = 12  # beyond this a work is credited as "first author et al. (n authors)"

ARXIV_NEW = re.compile(r"(?:arXiv[:\s]*|arxiv\.org/(?:abs|pdf|html)/)(\d{4}\.\d{4,5})(?:v\d+)?", re.I)
ARXIV_OLD = re.compile(r"\b((?:hep-th|hep-ph|hep-ex|hep-lat|gr-qc|astro-ph|quant-ph|nucl-th|nucl-ex|cond-mat|math-ph|physics)(?:\.[A-Z]{2})?/\d{7})")
DOI = re.compile(r"\b(10\.\d{4,9}/(?:[^\s\"'<>|\]\[(){},;`*]|\([^\s()]*\))+)")
NAME = r"(?:(?:von |van |de |di |della |le |la )?(?:[DO]['’]|Mc|Mac)?[A-ZÀ-ÖØ-ÞŁŚŻĆŃČŠŽŘ][^\W\d_]+(?:-[A-ZÀ-ÖØ-ÞŁŚŻĆŃČŠŽŘ]?[^\W\d_]+)*(?:['’]s)?)"
PROSE = re.compile(r"(%s(?:(?:,? and |,? & |, )%s){0,5})(?: et al\.?| and co-authors| and collaborators)?,? \(?((?:1[6-9]|20)\d\d)\b(?![\-–.]\d)" % (NAME, NAME))
# Words that open an author-year match but are not authors.
STOP = set("""
A About Above Accessed According Added After Again Against All Also Although Among An And Another Any Apr April As At
August Aug Autumn Background Based Because Before Below Between Both But By CMB CODATA Case Chapter Check Checked
Commit Compare Compiled Computed Corrected Data Date Dec December Decision Directions Done During Each Earlier
Edition Either Else Equation Even Every Ever Example Expected Fall Feb February Figure First Five For Found Four From
Further Given Hence Here However If In Including Into Is It Iteration Jan January July Jul June Jun Last Later
Lemma Like Mar March May Model Models More Most Next No Nor Not Note Notes November Nov Now Number Oct October Of On
One Only Or Our Ours Over Part Per Phase Plan Planck Previous Proposition Published Read Received Release Released
Report Review Revised Round Run Same Search Section See Sep Sept September Seven Since Six So Some Spring Step Still
Such Summer Table Than That The Their Then There These This Those Three Through Thus Title To Today Two Under Until
Up Updated Upon Use Used Version Vol Volume Was We What When Where Which While Why Winter With Within Without Year
Years Yet Zenodo PDG Phys Rev Lett Nature Science Living Lect MNRAS ApJ JHEP Nucl Ann Astron Astrophys Eur Class Quant
Grav Rept Prog Mod Int Proc Science Ours Theorem Definition Corollary Gate Gates Study Studies Issue Issues Task
Tasks Agent Agents Session Answer Answers Claim Claims Result Results Status Source Sources Record Records Ledger
Budget Budgets Python Markdown GitHub Git Copyright License MIT Apache Fig Eq Eqs Sec Ref Refs Appendix Paper Papers
Book Books Volume Era Epoch Physics Group Monthly Reports Studio Principia Collaboration Journal Letters Proceedings Institute University Press Society Annals Annual Physical Review Reviews Sci Studio Keck Bin Bins Sample Samples Catalogue Catalog Run Runs Era Total Mean Median Max Min
""".split())


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).lower().replace("’", "'").strip()


def surname(full):
    full = full.strip()
    if "," in full:
        return full.split(",")[0].strip()
    parts = full.split()
    return parts[-1] if parts else full


def git(repo, *args):
    return subprocess.run(["git", "-c", "safe.directory=*", "-C", repo] + list(args), capture_output=True).stdout


def default_ref(repo):
    """The default branch, or the newest origin/version/* branch when it is ahead of it (work in progress lives there)."""
    out = git(repo, "symbolic-ref", "--short", "refs/remotes/origin/HEAD").decode().strip()
    base = next((r for r in ([out] if out else []) + ["origin/main", "origin/master", "HEAD"]
                 if git(repo, "rev-parse", "--verify", "-q", r).strip()), None)
    versions = git(repo, "for-each-ref", "--sort=-committerdate", "--format=%(refname:short)", "refs/remotes/origin/version/").decode().split()
    for v in versions:
        ahead = git(repo, "rev-list", "--count", "%s..%s" % (base, v)).decode().strip() if base else "1"
        if ahead and int(ahead) > 0:
            return v
    return base


def checkout(path):
    """The local folder of a project: its place in the workspace, else where workspace.local.json moves it from."""
    full = os.path.join(ROOT, path)
    if os.path.isdir(os.path.join(full, ".git")) or os.path.isfile(os.path.join(full, ".git")):
        return full
    if os.path.exists(LOCAL):
        for m in json.load(open(LOCAL, encoding="utf-8")).get("moves", []):
            if m["to"].replace("\\", "/") == path:
                old = os.path.join(ROOT, m["from"])
                if os.path.exists(os.path.join(old, ".git")):
                    return old
    return None


def files(repo, ref):
    names = [n for n in git(repo, "ls-tree", "-r", "-z", "--name-only", ref).decode("utf-8", "replace").split("\0")
             if n.lower().endswith(TEXT) and not n.startswith(("related/", "external/", "vendor/", "node_modules/"))]
    out = {}
    for n in names:
        data = git(repo, "show", "%s:%s" % (ref, n))
        if len(data) < 2_000_000:
            out[n] = data.decode("utf-8", "replace")
    return out


# ---------------------------------------------------------------- structured records

def bib_entries(text):
    out = []
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,(.*?)\n\}", text, re.S):
        body = m.group(3)
        field = lambda k: (re.search(r"\b%s\s*=\s*[{\"](.*?)[}\"]\s*,?\s*\n" % k, body, re.S | re.I) or [None, ""])[1]
        authors = [a.strip().replace("{", "").replace("}", "") for a in re.split(r"\s+and\s+", field("author")) if a.strip()]
        out.append({"key": m.group(2), "authors": authors, "title": re.sub(r"[{}\s]+", " ", field("title")).strip(),
                    "year": field("year").strip(), "doi": field("doi").strip(), "arxiv": field("eprint").strip()})
    return out


def front_matter(text):
    m = re.match(r"(?:\+\+\+|---)\s*\n(.*?)\n(?:\+\+\+|---)", text, re.S)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        kv = re.match(r"\s*([\w-]+)\s*[:=]\s*(.*)$", line)
        if kv:
            out[kv.group(1)] = kv.group(2).strip().strip('"').strip("'")
    return out


# ---------------------------------------------------------------- lookups

def load_cache():
    return json.load(open(CACHE, encoding="utf-8")) if os.path.exists(CACHE) else {"arxiv": {}, "doi": {}}


def save_cache(c):
    with open(CACHE, "w", encoding="utf-8", newline="\n") as f:
        json.dump(c, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - a lookup failure leaves the identifier unresolved
            last = e
            time.sleep(3 * (attempt + 1))
    print("  lookup failed:", url[:90], last, file=sys.stderr)
    return None


def resolve_arxiv(ids, cache):
    todo = sorted(i for i in ids if i not in cache["arxiv"])
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for k in range(0, len(todo), 80):
        chunk = todo[k:k + 80]
        got = arxiv_batch(chunk)
        if got is None or len(got) < len(chunk):
            # one malformed identifier makes arXiv answer the whole batch with an error: ask one at a time
            got = got or {}
            for i in chunk:
                if i in got:
                    continue
                one = arxiv_batch([i])
                if one is not None:
                    got.update(one)
                    if i not in one:
                        cache["arxiv"][i] = {"missing": True}
                time.sleep(3)
        for i, info in got.items():
            cache["arxiv"][i] = info
        time.sleep(3)
    return cache


def arxiv_batch(chunk):
    """{id: info} for the identifiers arXiv knows; None if the request failed."""
    ns = {"a": "http://www.w3.org/2005/Atom"}
    data = fetch("http://export.arxiv.org/api/query?max_results=100&id_list=" + ",".join(chunk))
    if data is None:
        return None
    got = {}
    for e in ET.fromstring(data).findall("a:entry", ns):
        eid = (e.findtext("a:id", "", ns) or "").split("/abs/")[-1]
        eid = re.sub(r"v\d+$", "", eid)
        title = " ".join((e.findtext("a:title", "", ns) or "").split())
        if not eid or title == "Error":
            continue
        got[eid] = {"title": title, "year": (e.findtext("a:published", "", ns) or "")[:4],
                    "authors": [a.findtext("a:name", "", ns) for a in e.findall("a:author", ns)]}
    return got


def resolve_doi(dois, cache):
    for d in sorted(x for x in dois if x not in cache["doi"]):
        data = fetch("https://api.crossref.org/works/" + urllib.parse.quote(d))
        if data is None:
            continue
        try:
            msg = json.loads(data)["message"]
        except Exception:  # noqa: BLE001
            cache["doi"][d] = {"missing": True}
            continue
        auth = [" ".join(x for x in (a.get("given", ""), a.get("family", "")) if x) or a.get("name", "")
                for a in msg.get("author", [])]
        year = ""
        for k in ("published-print", "published-online", "issued", "created"):
            parts = (msg.get(k) or {}).get("date-parts") or [[None]]
            if parts[0] and parts[0][0]:
                year = str(parts[0][0])
                break
        cache["doi"][d] = {"title": " ".join((msg.get("title") or [""])[0].split()), "year": year, "authors": auth,
                           "container": (msg.get("container-title") or [""])[0]}
        time.sleep(0.2)
    return cache


# ---------------------------------------------------------------- one project

def scan(texts):
    arxiv, dois, prose = collections.defaultdict(set), collections.defaultdict(set), collections.defaultdict(set)
    records = []
    sources_level = {}
    for name, t in texts.items():
        for m in ARXIV_NEW.finditer(t):
            arxiv[m.group(1)].add(name)
        for m in ARXIV_OLD.finditer(t):
            arxiv[m.group(1)].add(name)
        for m in DOI.finditer(t):
            d = m.group(1).rstrip(".:").rstrip("_")
            if d.lower().startswith("10.48550/arxiv."):
                arxiv[re.split(r"(?i)arxiv\.", d, 1)[1]].add(name)
            elif len(d) > 8:
                dois[d.lower()].add(name)
        if name.endswith(".bib"):
            for e in bib_entries(t):
                e["files"] = {name}
                records.append(e)
        if name.endswith(".md"):
            fm = front_matter(t)
            if fm.get("bibkey"):
                sources_level[fm["bibkey"]] = fm.get("reading_level", "")
            if fm.get("authors") and fm.get("title"):
                records.append({"key": fm.get("id", name), "authors": [a.strip() for a in re.split(r",| and ", fm["authors"]) if a.strip()],
                                "title": fm["title"], "year": fm.get("year", ""), "arxiv": fm.get("id", "") if re.match(r"\d{4}\.\d{4,5}$|[a-z\-]+/\d{7}$", fm.get("id", "")) else "",
                                "doi": fm.get("doi", ""), "level": fm.get("level", ""), "files": {name}})
        if name.endswith((".md", ".py", ".tex")):
            for m in PROSE.finditer(t):
                who, year = m.group(1).strip(), m.group(2)
                first = who.split()[0].strip(",")
                if first in STOP or norm(first) in {norm(s) for s in ("the", "and")} or int(year) > datetime.date.today().year:
                    continue
                names = [re.sub(r"['’]s$", "", n) for n in re.split(r",? and |,? & |, ", who) if n]
                if any(n.split()[-1] in STOP for n in names):
                    continue
                prose[(tuple(names), year, "et al" in t[m.start():m.end()])].add(name)
    for r in records:
        r["level"] = r.get("level") or sources_level.get(r["key"], "")
    return arxiv, dois, prose, records


def build(texts, cache):
    arxiv, dois, prose, records = scan(texts)
    works = {}  # key -> work

    def add(key, authors, title, year, ident, level, where):
        w = works.setdefault(key, {"authors": authors, "title": title, "year": year, "id": ident, "level": level,
                                   "files": set(), "prose": 0})
        w["files"] |= set(where)
        if level and not w["level"]:
            w["level"] = level
        return w

    for r in records:
        a = r.get("arxiv")
        key = ("arXiv:" + a) if a else ("doi:" + r["doi"].lower()) if r.get("doi") else "bib:" + r["key"]
        add(key, r["authors"], r["title"], r["year"], key if not key.startswith("bib:") else "", r.get("level", ""), r["files"])
    for a, where in arxiv.items():
        info = cache["arxiv"].get(a, {})
        if "arXiv:" + a in works:
            works["arXiv:" + a]["files"] |= where
        elif info and not info.get("missing"):
            add("arXiv:" + a, info["authors"], info["title"], info["year"], "arXiv:" + a, "", where)
        else:
            add("arXiv:" + a, [], "*(not resolved: %s)*" % ("no such arXiv identifier" if info.get("missing") else "no record returned (a dataset DOI of another registry, a typo, or a failed lookup)"), "", "arXiv:" + a, "", where)
    for d, where in dois.items():
        info = cache["doi"].get(d, {})
        if "doi:" + d in works:
            works["doi:" + d]["files"] |= where
        elif info and not info.get("missing"):
            add("doi:" + d, info["authors"], info["title"], info["year"], "doi:" + d, "", where)
        else:
            add("doi:" + d, [], "*(not resolved: %s)*" % ("unknown to Crossref" if info.get("missing") else "no record returned (a dataset DOI of another registry, a typo, or a failed lookup)"), "", "doi:" + d, "", where)

    # prose citations: attach to a work of the same first author and year, else keep as prose-only
    index = collections.defaultdict(list)
    for k, w in works.items():
        if w["authors"] and w["year"]:
            index[(norm(surname(w["authors"][0])), w["year"])].append(k)
    prose_only = collections.defaultdict(lambda: {"files": set(), "count": 0, "etal": False})
    for (names, year, etal), where in prose.items():
        hit = index.get((norm(names[0].split()[-1]), year))
        if hit:
            for k in hit:
                works[k]["files"] |= where
                works[k]["prose"] += 1
        else:
            label = " and ".join(names) if len(names) < 3 else ", ".join(names[:-1]) + " and " + names[-1]
            label = next((k[0] for k in prose_only if k[1] == year and norm(k[0]) == norm(label)), label)
            p = prose_only[(label, year)]
            p["files"] |= where
            p["count"] += len(where)
            p["etal"] = p["etal"] or etal
    # drop prose-only entries that are a fragment of a longer one with the same year ("Padilla 2014" inside "Kaloper and Padilla 2014")
    keys = list(prose_only)
    for k in keys:
        for other in keys:
            if other != k and other[1] == k[1] and k[0] in other[0] and k in prose_only and other in prose_only:
                prose_only[other]["files"] |= prose_only[k]["files"]
                del prose_only[k]
                break
    return works, prose_only


def credited(w):
    a = [x for x in w["authors"] if x]
    if len(a) > MAX_AUTHORS:
        return a[:1], len(a)
    return a, len(a)


def where_text(files, n=4):
    f = sorted(files, key=lambda x: (x.count("/"), x))
    s = ", ".join("`%s`" % x for x in f[:n])
    return s + (" +%d" % (len(f) - n) if len(f) > n else "")


def cell(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")


SCRIPT_URL = "https://github.com/%s/clickbytes/blob/main/scripts/contributors.py" % OWNER


def page(repo, ref, sha, works, prose_only, curated, script_url="../../scripts/contributors.py"):
    people = collections.defaultdict(lambda: {"works": [], "files": set()})
    for k, w in works.items():
        a, n = credited(w)
        for x in a:
            p = people[norm(x)]
            p.setdefault("name", x)
            if len(x) > len(p["name"]):
                p["name"] = x
            p["works"].append(k)
            p["files"] |= w["files"]
    url = "https://github.com/%s/%s" % (OWNER, repo)
    out = ["# Contributors to %s" % repo, "",
           "Everyone whose work [%s](%s) cites: the people it rests on, repeats or tests. A name here is credit, not endorsement; none of these people has reviewed the project." % (repo, url), "",
           "Generated by [`scripts/contributors.py`](%s) from `%s` at `%s`: the project's own source records, every arXiv identifier and DOI in its text (resolved through arXiv and Crossref), and author-year citations in prose. **Read** is the project's own record of how far a work was read; an empty cell means the work is cited, not that it was read." % (script_url, ref, sha[:7]), ""]
    if curated:
        out += ["The project also keeps a hand-written list with what each person holds and where it enters: [%s](%s/blob/%s/%s)." % (curated, url, ref.split("/", 1)[-1], curated), ""]
    resolved = [w for w in works.values() if w["authors"]]
    unresolved = [(k, w) for k, w in works.items() if not w["authors"]]
    out += ["**%d people, %d works with authors, %d citations in prose without an identifier, %d identifiers not resolved.**" % (
        len(people), len(resolved), len(prose_only), len(unresolved)), ""]

    out += ["## 1. People", "", "Ranked by the number of cited works. Works with more than %d authors credit the first author only." % MAX_AUTHORS, "",
            "| # | Person | Works | Where cited |", "|--:|---|--:|---|"]
    ranked = sorted(people.values(), key=lambda p: (-len(p["works"]), norm(surname(p["name"]))))
    for i, p in enumerate(ranked, 1):
        out.append("| %d | %s | %d | %s |" % (i, cell(p["name"]), len(p["works"]), where_text(p["files"], 3)))
    out.append("")

    out += ["## 2. Works", "", "| Year | Authors | Title | Identifier | Read | Where cited |", "|---|---|---|---|---|---|"]
    def wkey(kw):
        k, w = kw
        return (w["year"] or "9999", norm(surname(w["authors"][0])) if w["authors"] else "~", k)
    for k, w in sorted(((k, w) for k, w in works.items() if w["authors"]), key=wkey):
        a, n = credited(w)
        who = ", ".join(a) + (" et al. (%d authors)" % n if n > len(a) else "")
        ident = w["id"]
        link = ("[%s](https://arxiv.org/abs/%s)" % (ident, ident[6:]) if ident.startswith("arXiv:") else
                "[%s](https://doi.org/%s)" % (ident, ident[4:]) if ident.startswith("doi:") else "")
        out.append("| %s | %s | %s | %s | %s | %s |" % (w["year"], cell(who), cell(w["title"]), link, cell(w["level"]), where_text(w["files"])))
    out.append("")

    out += ["## 3. Cited in prose only", "",
            "Author-year citations with no arXiv identifier, DOI or source record in the project, so their full author list is not known here. Each needs a reference before it supports anything.", "",
            "| Cited as | Year | Where cited |", "|---|---|---|"]
    for (who, year), p in sorted(prose_only.items(), key=lambda kv: (norm(kv[0][0]), kv[0][1])):
        out.append("| %s%s | %s | %s |" % (cell(who), " et al." if p["etal"] else "", year, where_text(p["files"], 3)))
    out.append("")

    if unresolved:
        out += ["## 4. Identifiers not resolved", "",
                "An arXiv identifier that arXiv does not know, or a DOI that Crossref does not know, is either a typo or a source that cannot be checked. Each one is a finding for the project.", "",
                "| Identifier | Status | Where cited |", "|---|---|---|"]
        for k, w in sorted(unresolved):
            out.append("| `%s` | %s | %s |" % (k, w["title"], where_text(w["files"], 3)))
        out.append("")
    return "\n".join(out), len(people), len(resolved), len(prose_only), len(unresolved)


def main(argv):
    dom_arg = argv[argv.index("--domain") + 1] if "--domain" in argv else "physics"
    offline = "--offline" in argv
    domains = json.load(open(DOMAINS, encoding="utf-8"))["domains"]
    cache = load_cache()
    plan = []
    for d in domains:
        if dom_arg not in ("all", d["id"]):
            continue
        for r in d["repos"]:
            local = checkout(r["path"])
            if not local:
                print("skip %s: no local checkout" % r["name"])
                continue
            ref = default_ref(local)
            texts = files(local, ref)
            sha = git(local, "rev-parse", ref).decode().strip()
            plan.append((d, r, ref, sha, texts))
            print("read %-36s %4d files at %s" % (r["name"], len(texts), ref))
    if not offline:
        ids, dois = set(), set()
        for *_, texts in plan:
            a, dd, _, recs = scan(texts)
            ids |= set(a) | {x["arxiv"] for x in recs if x.get("arxiv")}
            dois |= set(dd)
        print("resolving %d arXiv identifiers and %d DOIs (cached: %d, %d)" % (
            len(ids), len(dois), len(set(ids) & set(cache["arxiv"])), len(set(dois) & set(cache["doi"]))))
        resolve_arxiv(ids, cache)
        save_cache(cache)
        resolve_doi(dois, cache)
        save_cache(cache)
    summary = collections.defaultdict(list)
    for d, r, ref, sha, texts in plan:
        works, prose_only = build(texts, cache)
        curated = "CONTRIBUTORS.md" if "CONTRIBUTORS.md" in texts else ""
        text, np, nw, npr, nu = page(r["name"], ref, sha, works, prose_only, curated)
        folder = os.path.join(ROOT, d["id"], "contributors")
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, r["name"] + ".md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
        summary[d["id"]].append((r["name"], np, nw, npr, nu))
        print("wrote %s/contributors/%s.md: %d people, %d works, %d prose-only, %d unresolved" % (d["id"], r["name"], np, nw, npr, nu))
    for did, rows in summary.items():
        title = next(d["title"] for d in domains if d["id"] == did)
        out = ["# Contributors, per project: %s" % title, "",
               "Who each project of the domain cites, generated by [`scripts/contributors.py`](../../scripts/contributors.py). Rerun it after a project adds sources.", "",
               "| Project | People | Works | Cited in prose only | Identifiers not resolved |", "|---|--:|--:|--:|--:|"]
        for name, np, nw, npr, nu in rows:
            out.append("| [%s](%s.md) | %d | %d | %d | %d |" % (name, name, np, nw, npr, nu))
        with open(os.path.join(ROOT, did, "contributors", "README.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(out) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
