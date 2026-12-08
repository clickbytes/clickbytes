"""The relations between the lab's physics and mathematics projects (relations.toml).

    python scripts/relations.py check                 the registry is consistent
    python scripts/relations.py check --readmes DIR   and every project's README in DIR/<name>/README.md carries its block
    python scripts/relations.py check --fetch         the same, reading the READMEs of the public repositories from GitHub
    python scripts/relations.py render NAME           the block that belongs in NAME's README
    python scripts/relations.py write                 regenerate RELATIONS.md

Standard library only (Python 3.11+). The block is deterministic, so a README either carries it or does not.
"""
from __future__ import annotations

import argparse
import sys
import tomllib
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "relations.toml"
OWNER = "clickbytes"
START = "<!-- related:start · generated from the relations registry of clickbytes/clickbytes; do not edit -->"
END = "<!-- related:end -->"
SYMMETRIC = {"sibling-of"}


def load(path: Path = REGISTRY) -> dict:
    return tomllib.loads(path.read_text(encoding="utf-8"))


def url(name: str) -> str:
    return f"https://github.com/{OWNER}/{name}"


def problems(reg: dict) -> list[str]:
    out: list[str] = []
    projects, kinds = reg["project"], reg["kinds"]
    seen = set()
    for e in reg.get("edge", []):
        tag = f"{e.get('from')} {e.get('kind')} {e.get('to')}"
        for end in ("from", "to"):
            if e.get(end) not in projects:
                out.append(f"{tag}: unknown project {e.get(end)!r}")
        if e.get("kind") not in kinds:
            out.append(f"{tag}: unknown kind")
        if e.get("status") not in ("declared", "proposed"):
            out.append(f"{tag}: status must be declared or proposed")
        if not e.get("note") or not e.get("evidence"):
            out.append(f"{tag}: a note and the evidence are required")
        elif ":" not in e["evidence"] or e["evidence"].split(":")[0] not in (e["from"], e["to"]):
            out.append(f"{tag}: evidence must be 'REPO:path' in one of the two repositories")
        if e.get("from") == e.get("to"):
            out.append(f"{tag}: an edge to itself")
        pair = frozenset((e.get("from"), e.get("to"))) if e.get("kind") in SYMMETRIC else (e.get("from"), e.get("to"))
        if (pair, e.get("kind")) in seen:
            out.append(f"{tag}: said twice")
        seen.add((pair, e.get("kind")))
    # one relation per ordered pair of different kinds is allowed only if they are not contradictory
    pairs: dict[frozenset, set] = {}
    for e in reg.get("edge", []):
        if e.get("status") == "declared":
            pairs.setdefault(frozenset((e["from"], e["to"])), set()).add(e["kind"])
    for p, ks in pairs.items():
        if len(ks) > 1:
            out.append(f"{' and '.join(sorted(p))}: two declared kinds {sorted(ks)}; state one")
    return out


def rows(reg: dict, name: str) -> list[tuple[str, str, str]]:
    """(project, relation as seen from `name`, note), declared edges only, in a fixed order."""
    res = []
    for e in reg.get("edge", []):
        if e["status"] != "declared":
            continue
        if e["from"] == name:
            res.append((e["to"], e["kind"].replace("-", " ") if e["kind"] in SYMMETRIC else {
                "continues": "continues", "spin-off-of": "is a spin-off of", "imports": "imports from",
                "applies": "applies", "depends-on": "depends on", "part-of": "is part of"}[e["kind"]], e["note"]))
        elif e["to"] == name:
            res.append((e["from"], reg["kinds"][e["kind"]], e["note"]))
    return sorted(res, key=lambda r: (r[0].lower(), r[1]))


def render(reg: dict, name: str) -> str:
    if name not in reg["project"]:
        raise SystemExit(f"unknown project {name}")
    lines = [START, "## Related projects", "",
             "Projects of the same lab that this one continues, uses or is used by. The list is generated from "
             f"[`relations.toml`]({url('clickbytes')}/blob/main/relations.toml); the terms are in the "
             f"[glossary]({url('clickbytes')}/blob/main/GLOSSARY.md).", "",
             "| Project | Relation | What it means here |", "|---|---|---|"]
    for other, rel, note in rows(reg, name):
        lines.append(f"| [{reg['project'][other]['title']}]({url(other)}) | {rel} | {note} |")
    if len(lines) == 8:
        lines.append("| none declared | | |")
    lines += ["", END]
    return "\n".join(lines)


def has_block(readme: str, block: str) -> bool:
    return block.replace("\r\n", "\n") in readme.replace("\r\n", "\n")


def mermaid(reg: dict) -> str:
    lines = ["```mermaid", "flowchart LR"]
    for name, p in reg["project"].items():
        lines.append(f'  {name.replace("-", "_")}["{p["title"]}"]')
    for e in reg.get("edge", []):
        if e["status"] != "declared":
            continue
        a, b = e["from"].replace("-", "_"), e["to"].replace("-", "_")
        lines.append(f"  {a} ---|{e['kind']}| {b}" if e["kind"] in SYMMETRIC else f"  {a} -->|{e['kind']}| {b}")
    for e in reg.get("edge", []):
        if e["status"] == "proposed":
            lines.append(f"  {e['from'].replace('-', '_')} -.->|proposed| {e['to'].replace('-', '_')}")
    lines.append("```")
    return "\n".join(lines)


def document(reg: dict) -> str:
    L = ["<!-- generated by scripts/relations.py write; do not edit -->", "# How the projects relate", "",
         "The physics and mathematics projects of the lab, and what flows between them. Source: "
         "[`relations.toml`](relations.toml). Terms: [`GLOSSARY.md`](GLOSSARY.md). Differences between the projects that "
         "are known and how each is settled: [`CONSISTENCY.md`](CONSISTENCY.md).", "",
         "Solid lines are declared and are printed in both projects' READMEs; dotted lines are proposals for the author.", "",
         mermaid(reg), "", "## Projects", "", "| Project | Field | What it asks | Declared relations |", "|---|---|---|---|"]
    for name, p in reg["project"].items():
        n = len(rows(reg, name))
        L.append(f"| [{p['title']}]({url(name)}) | {p['field']} | {p['line']} | {n or 'none yet'} |")
    L += ["", "## Declared relations", "", "| From | Relation | To | Evidence |", "|---|---|---|---|"]
    for e in reg["edge"]:
        if e["status"] == "declared":
            repo, path = e["evidence"].split(":", 1)
            L.append(f"| {reg['project'][e['from']]['title']} | {e['kind']} | {reg['project'][e['to']]['title']} | "
                     f"[{e['evidence']}]({url(repo)}/blob/HEAD/{path}) |")
    L += ["", "## Proposed, for the author to accept or drop", "", "| From | Relation | To | Why |", "|---|---|---|---|"]
    for e in reg["edge"]:
        if e["status"] == "proposed":
            L.append(f"| {reg['project'][e['from']]['title']} | {e['kind']} | {reg['project'][e['to']]['title']} | {e['note']} |")
    return "\n".join(L) + "\n"


def fetch_readme(name: str) -> str | None:
    try:
        with urllib.request.urlopen(f"https://raw.githubusercontent.com/{OWNER}/{name}/HEAD/README.md", timeout=20) as r:
            return r.read().decode("utf-8")
    except OSError:
        return None


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["check", "render", "write"])
    ap.add_argument("name", nargs="?")
    ap.add_argument("--readmes")
    ap.add_argument("--fetch", action="store_true")
    a = ap.parse_args(argv)
    reg = load()
    if a.cmd == "render":
        print(render(reg, a.name))
        return 0
    if a.cmd == "write":
        (ROOT / "RELATIONS.md").write_text(document(reg), encoding="utf-8", newline="\n")
        print("wrote RELATIONS.md")
        return 0
    errs = problems(reg)
    cur = (ROOT / "RELATIONS.md")
    if not cur.exists() or cur.read_text(encoding="utf-8").replace("\r\n", "\n") != document(reg):
        errs.append("RELATIONS.md is out of date (python scripts/relations.py write)")
    involved = sorted({e[end] for e in reg.get("edge", []) if e["status"] == "declared" for end in ("from", "to")})
    for name in involved:
        text = None
        if a.readmes and (Path(a.readmes) / name / "README.md").exists():
            text = (Path(a.readmes) / name / "README.md").read_text(encoding="utf-8")
        elif a.fetch:
            text = fetch_readme(name)
            if text is None:
                print(f"note: {name}: README not readable (private or offline); skipped")
                continue
        else:
            continue
        if not has_block(text, render(reg, name)):
            errs.append(f"{name}: README does not carry its current block (python scripts/relations.py render {name})")
    for e in errs:
        print("-", e)
    print("relations:", "clean" if not errs else f"{len(errs)} problem(s)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
