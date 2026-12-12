"""Replay pinned PRISM R01 in two disposable clones using only local Git objects."""
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile

os.environ.update(OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", OMP_NUM_THREADS="1",
                  PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", GIT_ALLOW_PROTOCOL="file")
import numpy as np

PHYSICS = Path(__file__).resolve().parents[2]
PRISM = PHYSICS / "PRISM"
PIN = "0e1f9429df6359a77e59238c7598cd3512f067af"
TOOLS = "submodules/research-boilerplate"
PILOT = Path("research/R01-qcd")


def run(folder, *args):
    p = subprocess.run(args, cwd=folder, capture_output=True, encoding="utf-8", errors="replace")
    if p.returncode:
        raise RuntimeError(f"{args} returned {p.returncode}\n{p.stdout}\n{p.stderr}")
    return p.stdout.strip()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def verify(folder, with_tools):
    run(folder.parent, "git", "clone", "--no-recurse-submodules", "--no-hardlinks",
        "--no-checkout", "--quiet", str(PRISM), str(folder))
    run(folder, "git", "checkout", "--detach", "--quiet", PIN)
    if with_tools:
        local = PHYSICS.parent / "lab/research-boilerplate"
        run(folder, "git", "-c", f"submodule.{TOOLS}.url={local.as_posix()}",
            "submodule", "update", "--init", "--checkout", "--", TOOLS)
    modules = [p for p in (folder / "submodules").iterdir() if (p / ".git").exists()]
    require(len(modules) == int(with_tools), "Unexpected nested submodule count")
    checkouts = {p.name: run(p, "git", "rev-parse", "HEAD") for p in modules}
    if with_tools:
        require(checkouts["research-boilerplate"] == run(folder, "git", "rev-parse", "HEAD:" + TOOLS),
                "Unexpected tools revision")
    replay = run(folder, sys.executable, PILOT / "replay.py")
    comparison = json.loads(run(folder, sys.executable, PILOT / "compare.py"))
    require(comparison["comparison_passed"], "PRISM comparison failed")
    require(not run(folder, "git", "status", "--porcelain"), "Replay changed checkout")
    raw = folder / PILOT / "raw"
    hashes = {}
    for kind in ("analytic", "nonlinear"):
        meta = json.loads((raw / f"{kind}-metadata.json").read_bytes())
        for name, checksum in meta["output_sha256"].items():
            hashes[name] = hashlib.sha256((raw / name).read_bytes()).hexdigest()
            require(hashes[name] == checksum, f"Unexpected checksum for {name}")
    analytic = json.loads((raw / "analytic.json").read_bytes())
    ranks = {}
    for name, case in analytic["cases"].items():
        singular = np.linalg.svd(case["matrix"], compute_uv=False)
        ranks[name] = int(np.count_nonzero(singular > singular[0] * 1e-10))
    expected = {"base": 4, "kaon": 5, "duplicate": 4, "planted_4": 4, "planted_5": 5}
    expected.update({f"{key}_times_{factor}": 5 for key in "abr" for factor in (0.9, 1.1)})
    require(all(ranks[k] == v for k, v in expected.items()), "Unexpected control rank")
    j = np.asarray(analytic["J4"])
    duplicate = np.vstack((np.eye(4), np.eye(4)[0]))
    expanded = duplicate @ j
    change = np.max(np.abs(j.T @ j - expanded.T @ np.linalg.pinv(duplicate @ duplicate.T) @ expanded))
    require(change < 1e-10, "Duplicate information control failed")
    return checkouts, dict(replay=replay.splitlines(), hashes=hashes, comparison=comparison,
                           ranks=ranks, duplicate_information_error=float(change))


def main():
    require(platform.python_version() == "3.14.7" and np.__version__ == "2.5.4",
            "Use CPython 3.14.7 and NumPy 2.5.4 for byte replay")
    with tempfile.TemporaryDirectory(prefix="prism-r01-", dir=Path(__file__).resolve().parent) as temp:
        os.environ.update(TEMP=temp, TMPDIR=temp, TMP=temp)
        without, first = verify(Path(temp) / "without", False)
        with_tools, second = verify(Path(temp) / "with", True)
        require(first == second, "The two contexts differ")
        print(json.dumps(dict(prism=PIN, python=platform.python_version(), numpy=np.__version__,
                              platform=platform.platform(), modules=[without, with_tools],
                              result=first), indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
