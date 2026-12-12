"""Reproduce the bounded comparison in PLAN.md, using committed blobs only."""
import ast
from hashlib import sha256
import inspect
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PINS = {
    "SEED": "d52415943c928275dd2272ad2275470bfbcd32da",
    "dessert": "531ad8e064572b3763bff2b9efa262b9f31e762a",
    "AVED": "d17643a4955079bcaeb43b0497193840912726e8",
}


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(ROOT / repo), *args])


def stage(base):
    nested = git("AVED", "rev-parse", PINS["AVED"] + ":related/dessert").decode().strip()
    files = {}

    def copy(repo, pin, source, target):
        body = git(repo, "show", pin + ":" + source)
        dest = base / target
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(body)
        files[target] = sha256(body).hexdigest()

    copy("SEED", PINS["SEED"], "experiments/2026-12-07-iter134/rge134.py", "rge134.py")
    copy("AVED", PINS["AVED"], "analysis/fastrun.py", "analysis/fastrun.py")
    for file in ("__init__.py", "matching.py", "sm.py", "engine.py"):
        src = "src/dessert/" + file
        copy("dessert", PINS["dessert"], src, "parent_dessert/" + file)
        if file != "engine.py":
            copy("dessert", nested, src, "related/dessert/" + src)
    return {"pins": dict(PINS, AVED_dessert=nested), "file_sha256": files}


def error(a, b):
    if not np.isfinite(a).all() or not np.isfinite(b).all():
        raise ValueError("Non-finite state")
    return float(np.max(np.abs(a - b)))


def compare(base):
    report = stage(base)
    sys.path.insert(0, str(base))
    sys.path.insert(0, str(base / "analysis"))
    os.environ["AVED_NUMPY"] = "1"
    import rge134 as seed
    from parent_dessert import engine, matching, sm
    import fastrun as aved

    for mod in (seed, engine, matching, sm, aved, aved.sm, aved.matching):
        if not Path(mod.__file__).resolve().is_relative_to(base):
            raise RuntimeError(f"Unpinned import: {mod}")
    kernels = (seed, sm, aved.sm)
    syntax = {ast.dump(ast.parse(inspect.getsource(mod.beta))) for mod in kernels}
    report.update(python=sys.version.split()[0], numpy=np.__version__,
                  same_beta=len(syntax) == 1, same_K=len({m.K for m in kernels}) == 1,
                  protocol_sha256=sha256((HERE / "PLAN.md").read_bytes()).hexdigest())
    masses = np.array([171.0, 172.6, 174.0])
    inputs = (masses, 125.20, 0.1180, 80.3692)
    initial = matching.start(*inputs)
    aved_initial = aved.matching.start(*inputs)
    report["matching_error"] = error(initial, aved_initial)
    report["runs"] = []
    t0 = np.array([2 * math.log(m) for m in masses])
    for endpoint in (1e4, 1e12):
        t1 = np.full_like(t0, 2 * math.log(endpoint))
        prev = None
        for steps in (128, 256):
            ref = np.stack([seed.run(x, m, endpoint, loops=3, steps=steps)
                            for x, m in zip(initial, masses)])
            candidate = engine._cpu(initial, t0, t1, steps, 3)[:, :5]
            replay = aved._rk4_nodes_numpy(aved_initial.T, np.stack([t0, t1]), steps)[-1].T
            states = np.stack([ref, candidate, replay])
            report["runs"].append({
                "endpoint_GeV": endpoint, "steps": steps,
                "max_error": max(error(ref, candidate), error(candidate, replay), error(ref, replay)),
                "step_drift": error(states, prev) if prev is not None else None,
                "reference_lambda": ref[:, 4].tolist(),
            })
            prev = states
    wrong = engine._cpu(initial, t0, (t0 + t1) / 2, 256, 3)[:, :5]
    report["wrong_interval_error"] = error(ref, wrong)
    report["passed"] = (report["same_beta"] and report["same_K"]
                        and report["matching_error"] <= 1e-14
                        and report["wrong_interval_error"] > 1e-12
                        and all(r["max_error"] <= 1e-12 and (r["step_drift"] or 0) < 1e-8
                                for r in report["runs"]))
    return report


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir=HERE) as folder:
        result = compare(Path(folder).resolve())
    print(json.dumps(result, indent=2, allow_nan=False))
    sys.exit(0 if result["passed"] else 1)
