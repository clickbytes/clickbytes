"""Report identical source and data blobs touching physics at parent Git pins.

Run python physics/audit_shared.py from the populated lab. No working tree
content or nested checkout is scanned. Output is Markdown on stdout.
"""
from collections import defaultdict
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
EXTENSIONS = {".py", ".cpp", ".hpp", ".jl", ".rs", ".f90", ".ipynb", ".toml", ".csv"}


def git(folder, *args):
    return subprocess.check_output(["git", *args], cwd=folder).decode("utf-8")


def inventory(selected=None, skipped=None):
    domains = json.loads((ROOT / "domains.json").read_bytes())["domains"]
    core = json.loads((ROOT / "registry/public-scope.json").read_bytes())["core_repositories"]
    pins = {}
    for line in git(ROOT, "ls-files", "--stage").splitlines():
        if line.startswith("160000 "):
            _, sha, stage, path = line.split(maxsplit=3)
            if stage != "0":
                raise ValueError(f"Unmerged pin for {path}")
            pins[path] = sha
    blobs = defaultdict(list)
    revisions = {}
    for domain in domains:
        for repo in domain["repos"]:
            name, path = repo["name"], repo["path"]
            if name not in core or (selected is not None and name not in selected):
                continue
            folder = ROOT / path
            if not (folder / ".git").exists():
                if skipped is not None:
                    skipped.append(name)
                    continue
                raise ValueError(f"Missing checkout {path}")
            try:
                tree = git(folder, "ls-tree", "-rlz", pins[path])
            except subprocess.CalledProcessError:
                if skipped is None:
                    raise
                skipped.append(name)
                continue
            revisions[name] = pins[path]
            for entry in tree.split("\0"):
                if not entry.startswith("100"):
                    continue
                metadata, filename = entry.split("\t", 1)
                _, _, oid, size = metadata.split()
                if int(size) and Path(filename).suffix.lower() in EXTENSIONS:
                    blobs[oid].append((domain["id"], name, filename, int(size)))
    return revisions, blobs


def report(revisions, blobs):
    print("# Shared files in the physics lab\n")
    print(f"Compared {len(revisions)} registered checkouts at parent index pins.")
    print("Nonempty files only. Nested submodules excluded. Extensions", ", ".join(sorted(EXTENSIONS)))
    print("\nIdentical content indicates a review candidate. Keep historical records and independent tests.\n")
    for oid, copies in sorted(blobs.items(), key=lambda item: -len(item[1])):
        names = {copy[1] for copy in copies}
        if len(names) < 2 or not any(copy[0] == "physics" for copy in copies):
            continue
        print(f"## {oid[:12]} ({copies[0][3]} bytes, {len(names)} projects)\n")
        paths = defaultdict(list)
        for _, name, path, _ in copies:
            paths[path].append(name)
        for path, owners in sorted(paths.items()):
            print(f"- `{path}` — {', '.join(sorted(owners))}")
        print()
    print("## Parent pins\n")
    for name, sha in sorted(revisions.items()):
        print(f"- {name} `{sha}`")


if __name__ == "__main__":
    report(*inventory())
