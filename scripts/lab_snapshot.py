"""Verify the context snapshot, then compare locally available pinned trees."""
from collections import Counter
import os
from pathlib import Path
import sys

from lab_profiles import revision, safe_path

# Import the repository's existing read-only scanner even when lab runs elsewhere.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
try:
    from physics.dependencies import audit
finally:
    sys.path.pop(0)

EXTERNAL = {("LINKZ", "vendor/omnithreads", "omnithreads"): "0b27c0c0abd49823188c84d1fbc762dc162e1a03"}


def validate_snapshot(projects, links, inventory):
    if (inventory.get("schema") != 1 or inventory.get("checked_projects") != len(projects)
            or set(links) != set(projects)):
        raise ValueError("Core differs from lab-links.json or dependency inventory")
    by_name = {name.casefold(): name for name in projects}
    grouped = {name: {} for name in projects}
    for row in inventory["edges"]:
        name, path = row["consumer"], safe_path(row["path"])
        if name not in projects or row["consumer_pin"] != projects[name][2]:
            raise ValueError(f"Stale inventory consumer: {name}")
        key = path.casefold()
        if key in grouped[name]:
            raise ValueError(f"Duplicate dependency path: {name}/{path}")
        provider = row["provider"].casefold()
        pin = revision(row["provider_pin"])
        target = by_name.get(provider)
        parent = projects[target][2] if target else None
        if not target and EXTERNAL.get((name, path, provider)) != pin:
            raise ValueError(f"Unreviewed external dependency at {name}/{path}")
        version = "external" if not target else "same" if parent == pin else "different"
        if (row["parent_pin"] != parent or row["version"] != version
                or row["url"].removesuffix(".git").casefold() != "https://github.com/clickbytes/" + provider):
            raise ValueError(f"Provider mismatch at {name}/{path}")
        grouped[name][key] = row
    for name, (_, _, pin) in projects.items():
        record = links[name]
        targets = record.get("links")
        if (record.get("pin") != pin or not isinstance(targets, list)
                or not all(isinstance(t, str) for t in targets)
                or len(set(t.casefold() for t in targets)) != len(targets)
                or {t.casefold() for t in targets} != {r["provider"].casefold() for r in grouped[name].values()}):
            raise ValueError(f"Stale lab-links.json for {name}. Check pins and dependency targets.")
    return grouped


def audit_trees(root, projects, links, grouped, selected):
    counts = Counter()
    reduced = {name: (path, pin) for name, (_, path, pin) in projects.items()}
    for name, (directory, pin) in reduced.items():
        if name not in selected:
            counts["excluded"] += 1
            continue
        folder = root / safe_path(directory)
        marker = folder / ".git"
        if (folder.resolve() != root.resolve() / directory or marker.is_symlink()
                or marker.resolve() != root.resolve() / directory / ".git"):
            raise ValueError(f"Redirected checkout: {directory}")
        if not os.path.lexists(marker):
            counts["absent"] += 1
            continue
        actual = audit.consumer_rows(folder, name, pin, reduced, links[name])
        if {r["path"].casefold(): r for r in actual} != grouped[name]:
            raise ValueError(f"Git tree and inventory differ for {name} at {pin}")
        counts["checked"] += 1
    return counts
