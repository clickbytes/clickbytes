#!/usr/bin/env python3
"""Check the lab's shared facts (facts.toml) against the notes of the workspace and the projects checked out in it.

    python scripts/facts.py            print every fact and every stale citation found (exit 0)
    python scripts/facts.py --strict   the same, exit 1 if a stale citation was found

A stale citation is a line of a Markdown file that matches a fact's `stale` pattern and does not contain the word
"superseded". Standard library only. It reads files; it changes none.
"""

import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Notes that discuss the facts themselves (they name old values to retire them) are not checked.
META = {"ALIGNMENT.md", "JUNCTION.md", "PLAN.md", "RUN-PLAN.md", "CONCLUSIONS.md", "LOG.md", "CONSISTENCY.md", "QUEUE.md", "BETS.md", "MODELS-ABC.md"}
SKIP = {"big-unknown", "reviews", "runs", ".git", "node_modules", "__pycache__", "archive", "related", "_archive", "private", "personal", "drafts"}


def markdown_files():
    for domain in ("physics", "astrophysics", "origins", "computation", "systems", "tooling", "lab"):
        base = ROOT / domain
        if not base.is_dir():
            continue
        for path in base.rglob("*.md"):
            if SKIP.isdisjoint(path.relative_to(ROOT).parts) and path.name not in META:
                yield path
    for name in ("README.md",):
        if (ROOT / name).is_file():
            yield ROOT / name


def main(argv):
    facts = tomllib.loads((ROOT / "facts.toml").read_text(encoding="utf-8"))["fact"]
    patterns = [(f["id"], re.compile(s)) for f in facts for s in f.get("stale", [])]
    print(f"{len(facts)} facts")
    for f in facts:
        print(f"  [{f['status']}] {f['id']}: {f['value']}  (owner: {f['owner']})")
    found = []
    for path in markdown_files():
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError):
            continue
        for number, line in enumerate(lines, 1):
            if "superseded" in line.lower():
                continue
            for fact_id, pattern in patterns:
                if pattern.search(line):
                    found.append((fact_id, path.relative_to(ROOT).as_posix(), number))
    print(f"{len(found)} stale citations")
    for fact_id, rel, number in found:
        print(f"  {fact_id}: {rel}:{number}")
    return 1 if found and "--strict" in argv else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
