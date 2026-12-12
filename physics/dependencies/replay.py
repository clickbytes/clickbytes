"""Run four consumers' metadata checks from pinned offline clones without children."""
from pathlib import Path
import subprocess
import sys
import tempfile

import audit


PY = [sys.executable, "-B", "-X", "utf8"]
CASES = {
    "ASAP": [["node", "tools/check-submodules.mjs"]],
    "FRACTALS": [[*PY, "graph_task.py", "--list-ready"]],
    "LINKZ": [[*PY, "tools/check_plan.py"], [*PY, "tools/check_docs.py"]],
    "SEED-G": [[*PY, "tools/check_integrations.py"]],
}


def main():
    projects = audit.catalog()
    with tempfile.TemporaryDirectory(prefix="lab-no-children-") as tmp:
        for name, commands in CASES.items():
            path, pin = projects[name]
            if audit.REVIEWED[name] != pin:
                raise ValueError(f"Review the new revision first: {name}")
            clone = Path(tmp) / name
            audit.git(Path(tmp), "clone", "-q", "--no-checkout", "--no-hardlinks",
                      "--no-recurse-submodules", str(audit.ROOT / path), name)
            audit.git(clone, "checkout", "-q", "--detach", pin)
            for command in commands:
                print(name, command[-1], flush=True)
                subprocess.run(command, cwd=clone, check=True, timeout=90)
            for child in audit.links(audit.git(clone, "ls-tree", "-r", "-z", pin)):
                if (clone / child / ".git").exists():
                    raise ValueError(f"Unexpected submodule {child}")
            if audit.git(clone, "status", "--porcelain"):
                raise ValueError(f"Unexpected changes in temporary {name}")


if __name__ == "__main__":
    main()
