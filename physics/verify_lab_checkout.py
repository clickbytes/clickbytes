"""Reproduce the lab selection in a disposable checkout, without recursive clones."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]


def verify(folder, remote, targets):
    def run(*cmd):
        env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
        if not remote:
            env["GIT_ALLOW_PROTOCOL"] = "file"
        result = subprocess.run(cmd, cwd=folder, capture_output=True, encoding="utf-8",
                                errors="replace", env=env)
        if result.returncode:
            raise RuntimeError(f"{cmd}: {result.stdout[-300:]} {result.stderr[-1100:]}")
        return result.stdout.strip()

    url = "https://github.com/clickbytes/clickbytes.git" if remote else str(ROOT)
    run("git", "clone", "--quiet", "--depth=1", "--no-recurse-submodules", url, ".")
    print("Parent:", run("git", "rev-parse", "HEAD"), flush=True)
    for path in ["scripts/lab_cli.py", "scripts/lab_fetch.py", "scripts/lab_profiles.py",
                 "registry/lab-links.json", "registry/lab-profiles.json",
                 "physics/dependencies/inventory.json"]:
        if (ROOT / path).exists():
            (folder / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / path, folder / path)
    if not remote:
        for line in run("git", "config", "-f", ".gitmodules", "--get-regexp",
                        r"^submodule\..*\.path$").splitlines():
            key, path = line.split(maxsplit=1)
            run("git", "config", key[:-4] + "url", str(ROOT / path))
    cli = [sys.executable, "-B", "scripts/lab_cli.py", "get"]
    for target in targets:
        args = target.split(":")
        if len(args) == 2:
            args.insert(1, "--profile")
        start = time.monotonic()
        run(*cli, *args, "--dry-run")
        run(*cli, *args)
        first = time.monotonic() - start
        repeat = run(*cli, *args)
        if "Initialized " in repeat or "missing " in repeat:
            raise ValueError(f"{target}: repeated checkout was not stable")
        print(target, round(first, 2), "seconds", repeat.splitlines()[-1], flush=True)
        if target == "PRISM:records":
            print(run(sys.executable, "-B", "physics/PRISM/workflow/run.py", "check").splitlines()[-1])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--github", action="store_true")
    parser.add_argument("--isolated", action="store_true", help="Fresh parent checkout per target")
    parser.add_argument("targets", nargs="+")
    args = parser.parse_args()
    for targets in ([[t] for t in args.targets] if args.isolated else [args.targets]):
        with tempfile.TemporaryDirectory(prefix="lab-verify-") as directory:
            verify(Path(directory), args.github, targets)
