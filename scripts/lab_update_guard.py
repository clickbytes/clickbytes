"""Protect active nested Git directories while switching a parent revision."""
import os

import lab_fetch as fetch
from lab_profiles import safe_path


def gitlinks(folder, revision):
    tree = fetch.git("ls-tree", "-r", "-z", revision, cwd=folder)
    result = {}
    for entry in tree.split("\0"):
        if entry.startswith("160000 commit "):
            meta, path = entry.split("\t", 1)
            result[safe_path(path)] = meta.split()[2]
    return result


def nested_conflicts(folder, head, pin, inspect):
    before, after = gitlinks(folder, head), gitlinks(folder, pin)
    conflicts = []
    for path in sorted(before.keys() | after.keys()):
        child = folder / path
        marker = child / ".git"
        if (child.resolve() != folder.resolve() / path or child.is_symlink()
                or marker.is_symlink() or marker.resolve() != folder.resolve() / path / ".git"):
            reason = "redirected"
        elif not os.path.lexists(child) or (child.is_dir() and not any(child.iterdir())):
            continue
        elif not child.is_dir() or not marker.exists() or path not in before:
            reason = "occupied"
        elif path not in after:
            reason = "initialized child removed or replaced"
        elif before[path] != after[path]:
            reason = "initialized child pin changes"
        else:
            state, _ = inspect(child, before[path])
            if state == "ready":
                continue
            reason = f"child is {state}"
        conflicts.append(f"{path}: {reason}")
    return conflicts
