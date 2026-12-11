"""List script-hash matches in simulated CROP outputs without rerunning them."""

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def audit():
    scripts = {digest(p): p.name for p in (ROOT / "analysis").glob("*.py")}
    records = []
    for path in sorted((ROOT / "results/crop").glob("*.json")):
        run = json.loads(path.read_bytes())
        environment = run.get("environment", {})
        sha = run.get("script_sha256") or environment.get("script_sha256")
        if sha is None:
            continue
        deps = run.get("dependencies_sha256", {})
        checks = {}
        if isinstance(deps, dict):
            for name, value in deps.items():
                # This catalog is local and only checks allowlisted script basenames.
                checks[name] = isinstance(value, str) and scripts.get(value) == Path(name).name
        if single_dep := run.get("dependency_sha256"):
            checks["single_dependency_hash"] = single_dep in scripts
        if roi_hash := environment.get("RoiFourier_sha256"):
            checks["crop_roi_fourier.py"] = scripts.get(roi_hash) == "crop_roi_fourier.py"
        records.append(dict(record=path.name, script=scripts.get(sha), dependencies=checks,
                            current=sha in scripts and all(checks.values())))
    return records


if __name__ == "__main__":
    records = audit()
    print(json.dumps(records, indent=2))
    raise SystemExit(0 if records and all(r["current"] for r in records) else 1)
