#!/usr/bin/env python3
"""Export the parent repository's submodule pins and local checkout revisions."""

import configparser
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def command(*args):
    result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or "command failed: " + " ".join(args))
    return result.stdout.rstrip("\r\n")


def main():
    config = configparser.ConfigParser()
    config.read(ROOT / ".gitmodules", encoding="utf-8")
    modules = {config[section]["path"]: config[section]["url"] for section in config.sections()}
    staged = command("git", "ls-files", "--stage")
    pins = {
        fields[3]: fields[1]
        for line in staged.splitlines()
        if line.startswith("160000 ")
        for fields in [line.replace("\t", " ").split()]
    }
    if set(modules) != set(pins):
        raise ValueError(".gitmodules and indexed gitlink paths differ")

    status_text = command("git", "submodule", "status")
    status_by_path = {}
    for line in status_text.splitlines():
        match = re.match(r"^([-+ U])([0-9a-f]{40,64})\s+(\S+)", line)
        if not match:
            raise ValueError(f"Unrecognized submodule status: {line!r}")
        status_by_path[match.group(3)] = {"marker": match.group(1).strip() or "matched", "revision": match.group(2)}

    projects = []
    for path, url in sorted(modules.items()):
        folder = ROOT / path
        if not (folder / ".git").exists() or Path(command("git", "-C", path, "rev-parse", "--show-toplevel")).resolve() != folder.resolve():
            raise ValueError(f"Missing project checkout: {path}")
        head = command("git", "-C", path, "rev-parse", "--verify", "HEAD")
        branch = command("git", "-C", path, "branch", "--show-current")
        pin = pins[path]
        projects.append({
            "path": path,
            "url": url,
            "parent_pin": pin,
            "checked_out_revision": head,
            "checked_out_branch": branch or "detached",
            "checkout_state": "matches_parent_pin" if head == pin else "advanced_worktree",
            "submodule_status": status_by_path[path]["marker"],
        })

    lock = {
        "schema_version": 1,
        "source": "Generated from .gitmodules, the parent index and current submodule checkouts.",
        "root": {"repository": "clickbytes/clickbytes", "revision": command("git", "rev-parse", "HEAD")},
        "submodules": projects,
    }
    output = ROOT / "registry" / "dependency-lock.json"
    output.write_text(json.dumps(lock, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {len(projects)} submodule pins; {sum(p['checkout_state'] == 'advanced_worktree' for p in projects)} checkouts differ from parent pins")


if __name__ == "__main__":
    main()
