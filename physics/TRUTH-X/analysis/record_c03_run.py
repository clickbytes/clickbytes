"""Run the CPU point-source C03 model and write a provenance manifest."""

from __future__ import annotations

import hashlib
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / "analysis" / "crop_c03_point_source.py"
RECORDER = Path(__file__).resolve()
PROTOCOL = ROOT / "protocols" / "CROP-P-0001-draft.md"
OUTPUT = ROOT / "results" / "crop" / "C03-point-source-run-001.json"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    command = [sys.executable, str(MODEL)]
    started = datetime.now(timezone.utc)
    completed = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=False)
    finished = datetime.now(timezone.utc)
    try:
        parsed_output = json.loads(completed.stdout)
    except json.JSONDecodeError:
        parsed_output = None

    manifest = {
        "run_id": "C03-point-source-run-001",
        "protocol": "CROP-P-0001-draft",
        "status": "simulated" if completed.returncode == 0 and parsed_output else "failed",
        "evidence_class": "simulated_cpu_reference_point_and_uniform_disk",
        "started_utc": started.isoformat(),
        "finished_utc": finished.isoformat(),
        "command": command,
        "working_directory": str(ROOT),
        "python": platform.python_version(),
        "platform": platform.platform(),
        "repository_revision": None,
        "revision_note": "This workspace is an isolated directory; no project revision is asserted.",
        "inputs": {
            "crop_c03_point_source.py_sha256": sha256(MODEL),
            "record_c03_run.py_sha256": sha256(RECORDER),
            "CROP-P-0001-draft.md_sha256": sha256(PROTOCOL),
        },
        "return_code": completed.returncode,
        "stdout_json": parsed_output,
        "stderr": completed.stderr,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "manifest": str(OUTPUT),
        "status": manifest["status"],
        "model_sha256": manifest["inputs"]["crop_c03_point_source.py_sha256"],
        "python": manifest["python"],
        "numpy": parsed_output.get("numpy") if parsed_output else None,
    }, indent=2))
    return completed.returncode if parsed_output else (completed.returncode or 1)


if __name__ == "__main__":
    raise SystemExit(main())
