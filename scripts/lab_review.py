'''Read-only review of the proposed shared research projects.'''
from collections import Counter
import json
import subprocess

import lab_fetch as fetch
from lab_profiles import revision, safe_path


REVIEW = fetch.ROOT / "lab/reviews/shared-research-v1.json"
# Freeze the brief independently of the decisions. A shorter report must not
# silently change the denominator, nor may an existing X assignment disappear.
SCOPE_V1 = {
    "OBSERVABILITY": "X04", "FOUNDATION": None, "PERSISTENCE": "X05",
    "PROVENANCE": "X09", "INVARIANTS": "X02", "RESEARCH-COORDINATION": "X10",
}
TEXT = ("question", "rationale", "test", "baseline", "reject", "reopen")
FIELDS = set(TEXT) | {"decision", "owner", "experiment", "sources"}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate review key: {key}")
        result[key] = value
    return result


def load():
    return json.loads(REVIEW.read_bytes(), object_pairs_hook=unique)


def validate(doc, projects, experiments):
    if not isinstance(doc, dict) or doc.get("version") != 1:
        raise ValueError("Invalid review version")
    revision(doc.get("lab_revision"))
    cards = doc.get("reviews")
    if not isinstance(cards, dict) or cards.keys() != SCOPE_V1.keys():
        raise ValueError("Each candidate in scope needs exactly one review")
    for name, assigned in SCOPE_V1.items():
        card = cards[name]
        if not isinstance(card, dict) or set(card) != FIELDS:
            raise ValueError(f"{name}: incomplete or unexpected fields")
        for field in TEXT:
            value = card[field]
            if not isinstance(value, str) or value.strip().lower() in {"", "-", "?", "todo", "tbd"}:
                raise ValueError(f"{name}: missing {field}")
        action, owner, xid = card["decision"], card["owner"], card["experiment"]
        if action not in ("retain", "compare", "propose"):
            raise ValueError(f"{name}: missing decision")
        refs = card["sources"]
        if (not isinstance(refs, dict) or len(refs) < 2 or not isinstance(owner, str)
                or owner not in refs or set(refs) - set(projects) - {"clickbytes"}):
            raise ValueError(f"{name}: check source projects and owner")
        for path in refs.values():
            safe_path(path)
        if xid != assigned:
            raise ValueError(f"{name}: expected experiment {assigned}")
        if xid is not None or action == "compare":
            if not isinstance(xid, str) or xid not in experiments:
                raise ValueError(f"{name}: unknown experiment")
            participants = experiments[xid][0]["repositories"]
            if owner not in participants or set(participants) - set(refs):
                raise ValueError(f"{name}: check owner and sources for {xid}")
        if action == "propose" and not refs.get("clickbytes", "").startswith("lab/reviews/proposals/"):
            raise ValueError(f"{name}: a separate proposal with pilot evidence is required")


def verify_sources(doc, projects):
    # Read the recorded parent's gitlinks. Never use a contributor's working HEAD.
    base = doc["lab_revision"]
    refs = {(repo, path) for card in doc["reviews"].values()
            for repo, path in card["sources"].items()}
    paths = {repo: safe_path(projects[repo][1]) for repo, _ in refs if repo != "clickbytes"}
    if fetch.git("cat-file", "-t", base) != "commit":
        raise ValueError(f"Expected a lab commit: {base}")
    entries = fetch.git("ls-tree", base, "--", *sorted(paths.values()))
    pins = {}
    for line in entries.splitlines():
        meta, path = line.split("\t", 1)
        mode, kind, sha = meta.split()
        if (mode, kind) == ("160000", "commit"):
            pins[path] = revision(sha)
    for repo, path in sorted(refs):
        folder, sha = fetch.ROOT, base
        if repo != "clickbytes":
            rel = paths[repo]
            folder = fetch.ROOT / rel
            if rel not in pins or not (folder / ".git").exists():
                raise ValueError(f"Missing gitlink or checkout: {rel} at {base}")
            sha = pins[rel]
        try:
            kind = fetch.git("cat-file", "-t", f"{sha}:{path}", cwd=folder)
        except subprocess.CalledProcessError as exc:
            raise ValueError(f"Missing source: {repo}@{sha}:{path}") from exc
        if kind != "blob":
            raise ValueError(f"Expected a file: {repo}@{sha}:{path}")
    return len(refs)


def report(projects, rows, target=None, verify=False):
    doc = load()
    experiments = {row["id"]: (row, state) for row, state in rows}
    validate(doc, projects, experiments)
    if target and target.upper() not in doc["reviews"]:
        raise ValueError(f"Unknown review candidate: {target}")
    if verify:
        print(f"Verified {verify_sources(doc, projects)} Git source files at {doc['lab_revision']}")
    else:
        print("Review structure only. Use --verify-sources to check pinned Git files.")
    cards = doc["reviews"]
    counts = Counter(card["decision"] for card in cards.values())
    print(f"{len(cards)}/{len(SCOPE_V1)} recommendations | retain {counts['retain']} | "
          f"compare {counts['compare']} | propose {counts['propose']}")
    for name in ([target.upper()] if target else SCOPE_V1):
        card = cards[name]
        xid = card["experiment"]
        status = f"{xid} {experiments[xid][1]['state']}" if xid else "no X ID"
        print(f"{name} | {card['decision']} | {card['owner']} | {status}")
        if target:
            for field in TEXT:
                print(f"  {field}: {card[field]}")
            for repo, path in card["sources"].items():
                print(f"  source: {repo}/{path}")
    print("Scope: review only. No scientific verdict or approval to publish.")
