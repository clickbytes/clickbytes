#!/usr/bin/env python3
"""Put every folder of the workspace in its place. Safe to run again: what is in place is skipped.

    python scripts/workspace.py            show what would move, and what is locked
    python scripts/workspace.py --apply    move what can be moved

The moves are read from workspace.local.json (not tracked: it names private folders). A folder is locked when a
process has its working directory inside it (a Claude or Codex session, a terminal); Windows then refuses the
rename. Close that process and run again.

On each move it also copies the Claude Code project memory kept for the old path
(~/.claude/projects/<old>/memory) to the new path, so that sessions opened in the new place keep it.
"""

import json
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLAN = os.path.join(ROOT, "workspace.local.json")
CLAUDE = os.path.join(os.path.expanduser("~"), ".claude", "projects")


def claude_key(path):
    """The folder name Claude Code uses for a project path: D:\\Git\\seed -> D--Git-seed."""
    return "".join("-" if c in ":\\/._ " else c for c in os.path.abspath(path))


def copy_memory(old, new):
    src = os.path.join(CLAUDE, claude_key(old), "memory")
    dst = os.path.join(CLAUDE, claude_key(new), "memory")
    if os.path.isdir(src) and os.listdir(src) and not os.path.exists(dst):
        shutil.copytree(src, dst)
        return True
    return False


def locked(path):
    probe = path.rstrip("/\\") + ".__locktest"
    try:
        os.rename(path, probe)
    except OSError:
        return True
    os.rename(probe, path)
    return False


def main(argv):
    apply = "--apply" in argv
    plan = json.load(open(PLAN, encoding="utf-8"))
    done, waiting, blocked, missing = [], [], [], []
    for m in plan["moves"]:
        old, new = os.path.join(ROOT, m["from"]), os.path.join(ROOT, m["to"])
        if os.path.exists(new) and not os.path.exists(old):
            done.append(m)
            continue
        if not os.path.exists(old):
            missing.append(m)
            continue
        if os.path.exists(new):
            blocked.append((m, "the target exists"))
            continue
        if not apply:
            (blocked.append((m, "locked")) if locked(old) else waiting.append(m))
            continue
        os.makedirs(os.path.dirname(new), exist_ok=True)
        try:
            os.rename(old, new)
        except OSError as e:
            blocked.append((m, "locked" if getattr(e, "winerror", 0) in (5, 32) or e.errno in (13, 16) else str(e)))
            continue
        mem = copy_memory(old, new)
        print("moved %s -> %s%s" % (m["from"], m["to"], " (Claude memory copied)" if mem else ""))
        done.append(m)
    if apply:
        for p in plan.get("remove_if_empty", []):
            full = os.path.join(ROOT, p)
            try:
                if os.path.isdir(full) and not os.listdir(full):
                    os.rmdir(full)
                    print("removed empty", p)
            except OSError:
                print("could not remove empty", p, "(locked)")
    print("\nin place: %d   %s: %d   locked or blocked: %d   not found: %d" % (
        len(done), "moved now" if apply else "can move", len(waiting) if not apply else 0, len(blocked), len(missing)))
    for m in waiting:
        print("  can move  %s -> %s" % (m["from"], m["to"]))
    for m, why in blocked:
        print("  %-8s  %s -> %s" % (why, m["from"], m["to"]))
    for m in missing:
        print("  not found %s (target %s)" % (m["from"], m["to"]))
    return 1 if blocked else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
