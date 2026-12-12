"""Replay the PRISM dependency pilot in disposable, non-recursive clones."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
PY = [sys.executable, "-B", "-X", "utf8"]
TOOL = "submodules/research-boilerplate"


def run(folder, *cmd, fail=False):
    p = subprocess.run(cmd, cwd=folder, text=True, encoding="utf-8", errors="replace",
                       capture_output=True, env=dict(os.environ, GIT_TERMINAL_PROMPT="0"))
    if bool(p.returncode) != fail:
        raise RuntimeError(f"{cmd}: {p.returncode}\n{p.stdout[-800:]}\n{p.stderr[-1200:]}")
    return (p.stdout + p.stderr if fail else p.stdout).strip()


def git(folder, *args):
    return run(folder, "git", *args)


def footprint(folder):
    return sum(f.stat().st_size for f in folder.rglob("*") if f.is_file() and not f.is_symlink())


def pilot(base):
    repo = base / "lab"
    git(base, "clone", "-q", "--depth=1", "--no-recurse-submodules",
        "https://github.com/clickbytes/clickbytes.git", "lab")
    for path in ["scripts/lab_cli.py", "scripts/lab_fetch.py", "scripts/lab_profiles.py",
                 "registry/lab-profiles.json", "registry/lab-links.json",
                 "physics/dependencies/inventory.json"]:
        (repo / path).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / path, repo / path)
    cli = [*PY, "scripts/lab_cli.py", "get", "PRISM"]
    before = footprint(repo)
    start = time.monotonic()
    print(run(repo, *cli, "--dry-run"), flush=True)
    run(repo, *cli)
    elapsed = time.monotonic() - start
    size = footprint(repo) - before
    repeated = run(repo, *cli)
    print(repeated, flush=True)
    prism = repo / "physics/PRISM"
    lock = json.loads((prism / "submodules.lock.json").read_bytes())["dependencies"]
    paths = {r["name"].lower(): r["path"] for d in json.loads(
        (repo / "domains.json").read_bytes())["domains"] for r in d["repos"]}
    pins = {}
    for row in lock:
        name = row["url"].split("/")[-1].removesuffix(".git")
        sha = git(prism, "rev-parse", "HEAD:" + row["path"])
        if sha != row["sha"]:
            raise ValueError(f"PRISM lock mismatch for {name}")
        pins[name] = [sha, git(repo, "rev-parse", "HEAD:" + paths[name.lower()])]
    print("LOCK", json.dumps(pins), flush=True)
    check = [*PY, "workflow/run.py", "check"]
    graph = [*PY, "graphs/check_lab_plan.py"]
    print("Graph without nested modules", run(prism, *graph)[:240])
    failure = run(prism, *check, fail=True)
    if "not a tree object" not in failure and "not a valid object" not in failure:
        raise RuntimeError(f"Unexpected cause of failure: {failure}")
    print("Expected failure without nested tools", failure[:250], flush=True)
    minimal = base / "minimal"
    start = time.monotonic()
    git(base, "clone", "-q", "--no-recurse-submodules",
        "https://github.com/clickbytes/PRISM.git", "minimal")
    git(minimal, "checkout", "-q", "--detach", git(prism, "rev-parse", "HEAD"))
    git(minimal, "submodule", "update", "--init", "--checkout", "--", TOOL)
    duration = time.monotonic() - start
    initialized = [d["path"] for d in lock if (minimal / d["path"] / ".git").exists()]
    if initialized != [TOOL]:
        raise ValueError(initialized)
    print("Fresh PRISM with one direct submodule", run(minimal, *check))
    print("Graph with tools", run(minimal, *graph)[:240])
    print("Footprints in bytes, elapsed seconds", size, round(elapsed, 2),
          footprint(minimal), round(duration, 2), flush=True)
    print(run(repo, *cli, "--profile", "records"))
    print(run(repo, *cli, "--profile", "records"))
    print("Context after initializing tools", run(prism, *check))
    for folder in (prism, minimal):
        if git(folder, "status", "--porcelain"):
            raise ValueError("Unexpected change in temporary PRISM checkout")
    print("PASS", git(repo, "rev-parse", "HEAD"), git(minimal, "rev-parse", "HEAD"))


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="prism-pilot-") as directory:
        pilot(Path(directory))
