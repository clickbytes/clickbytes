"""Compare direct dependencies absent/present in disposable pinned checkouts."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SCENARIOS = {
    "engine": ("-m pytest -rs -p no:cacheprovider tests/test_fastrun.py", "related/dessert"),
    "q0002": ("analysis/q0002/run.py", "vendor/NOVA"),
    "examples": ("experiments/build_archived_examples.py --check", "No module named 'client_pilot'"),
    "m0": ("experiments/m0.py --help", "Initialize the pinned submodule"),
    "validation": ("tools/dessert.py check", "upstream/seed"),
}


def checkout(source, folder, rev):
    subprocess.run(["git", "clone", "-q", "--no-checkout", "--shared", str(source),
                    str(folder)], check=True)
    subprocess.run(["git", "-c", "core.autocrlf=false", "checkout", "-q", "--detach", rev],
                   cwd=folder, check=True)


def verify(spec, paths):
    args, expected = SCENARIOS[spec["name"]]
    dep, = spec["modules"]
    with tempfile.TemporaryDirectory(prefix="lab-inputs-") as directory:
        folder = Path(directory) / "consumer"
        checkout(paths[spec["project"]], folder, spec["revision"])
        cmd = [sys.executable, "-B", *args.split()]
        if spec["name"] == "q0002" and os.name == "nt":
            cmd = ["wsl", "--distribution", "Ubuntu-24.04", "--exec", "python3", "-B", *args.split()]
        for enabled in (False, True):
            if enabled:
                checkout(paths[dep["provider"]], folder / dep["path"], dep["revision"])
            result = subprocess.run(cmd, cwd=folder, capture_output=True, timeout=300,
                                    env=dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"))
            output = (result.stdout + result.stderr).decode("utf-8", "replace")
            print(spec["name"], "with" if enabled else "without", dep["path"], result.returncode,
                  output.strip()[-260:], flush=True)
            if enabled and result.returncode:
                raise ValueError(output[-1200:])
            if not enabled and (not result.returncode or expected.lower() not in output.lower()):
                raise ValueError(f"Unexpected negative control: {output[-1200:]}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenarios", choices=list(SCENARIOS), nargs="+")
    args = parser.parse_args()
    paths = {r["name"]: ROOT / r["path"] for d in json.loads(
        (ROOT / "domains.json").read_bytes())["domains"] for r in d["repos"]}
    specs = json.loads((ROOT / "registry/lab-profiles.json").read_bytes())["profiles"]
    for name in args.scenarios:
        spec, = [s for s in specs if s["name"] == ("examples" if name == "m0" else name)]
        spec = dict(spec, name=name)
        verify(spec, paths)
