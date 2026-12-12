"""Verify archived bytes and independently replay PRISM's frozen numerical gates."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import numpy as np

PROJECT = Path(__file__).resolve().parents[2] / "PRISM"
PILOT = PROJECT / "research/R01-qcd"
FROZEN = "b67fd796bff9ef79ff2a0f4957aab5cc5b77e4b0"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(folder):
    checkout = folder / "prediction"
    subprocess.run(["git", "clone", "--quiet", "--no-local", "--no-checkout",
                    str(PROJECT), str(checkout)], check=True)
    subprocess.run(["git", "checkout", "--quiet", "--detach", FROZEN], cwd=checkout, check=True)
    raw = folder / "raw"
    raw.mkdir()
    for kind in ("analytic", "nonlinear"):
        meta = json.loads((PILOT / "raw" / f"{kind}-metadata.json").read_bytes())
        script = PILOT / f"{kind}.py"
        if meta["input_commit"] != FROZEN or digest(script) != (
            meta.get("source_sha256") or meta["implementation_sha256"]
        ):
            raise ValueError(f"{kind}: implementation or frozen commit mismatch")
        target = checkout / "research/R01-qcd" / script.name
        shutil.copyfile(script, target)
        out = folder / kind
        options = ["--out"] if kind == "nonlinear" else []
        subprocess.run([sys.executable, target, *options, out], cwd=checkout, check=True)
        for file, expected in meta["output_sha256"].items():
            saved = PILOT / "raw" / file
            new = out / file
            if digest(saved) != expected:
                raise ValueError(f"Archived bytes changed: {file}")
            match = digest(new) == expected
            print(file, "identical" if match else "different bytes",
                  "same after EOL normalization:", new.read_text() == saved.read_text())
            shutil.copyfile(new, raw / file)
    # compare.py reads raw/ next to itself. Use the regenerated outputs.
    shutil.copyfile(PILOT / "compare.py", folder / "compare.py")
    subprocess.run([sys.executable, folder / "compare.py"], check=True)
    for name, field in (("analytic.json", "J5"), ("nonlinear.json", "J5_fd")):
        original = json.loads((PILOT / "raw" / name).read_bytes())
        replay = json.loads((raw / name).read_bytes())
        j = np.asarray(original[field])
        delta = np.abs(np.asarray(replay[field]) - j)
        if not np.all((delta <= 1e-8) | (delta <= 1e-6 * np.abs(j))):
            raise ValueError(f"{field} exceeds frozen derivative tolerance")
        print(field, "maximum absolute difference vs archive:", float(delta.max()))
    analytic = json.loads((raw / "analytic.json").read_bytes())
    if not all(analytic["checks"].values()):
        raise ValueError("Analytic control failed")
    original = json.loads((PILOT / "raw/analytic.json").read_bytes())
    for key, case in original["cases"].items():
        fresh = analytic["cases"][key]
        if fresh["rank"] != case["rank"]:
            raise ValueError(f"Rank changed: {key}")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        main(Path(directory))
