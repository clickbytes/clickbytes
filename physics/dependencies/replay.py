"""Replay fixed, child-free checks from local, pinned offline clones."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import audit

sys.path.insert(0, str(audit.ROOT / "scripts"))
try:
    import lab_fetch
    import lab_profiles
    import lab_scope
finally:
    sys.path.pop(0)


# Only execute these literal argument tuples, never shell commands from the manifest.
CASES = {
    "ASAP": ("manifest", "tools/check-submodules.mjs", (("node", "tools/check-submodules.mjs"),)),
    "FRACTALS": ("schedule", "graph_task.py", (("python", "graph_task.py", "--list-ready"),)),
    "LINKZ": ("docs", "tools/check_docs.py", (("python", "tools/check_plan.py"),
                                              ("python", "tools/check_docs.py"))),
    "SEED-G": ("integrations", "tools/check_integrations.py", (("python", "tools/check_integrations.py"),)),
}


def check_public(projects, profiles, scope):
    eligible = lab_scope.allowed(projects, scope, public_only=True)
    for spec in profiles.values():
        if spec["project"] not in eligible:
            raise ValueError("Ineligible profile consumer")
        if any(m["provider"] not in eligible for m in spec["modules"]):
            raise ValueError("Ineligible profile provider")


def validate_cases(profiles):
    for name, (scenario, evidence, commands) in CASES.items():
        spec = profiles.get((name.lower(), scenario))
        expected = " && ".join(" ".join(command) for command in commands)
        if (not spec or spec["revision"] != audit.REVIEWED[name] or spec["modules"]
                or spec.get("history") or spec["evidence"] != evidence or spec["check"] != expected):
            raise ValueError(f"Unreviewed replay declaration: {name}/{scenario}")


def clone_local(root, name, project, missing_input=False):
    _, path, pin = project
    source = audit.ROOT / path
    if not (source / ".git").exists() or source.resolve() != source:
        raise ValueError(f"Missing or redirected checkout: {name}")
    clone = root / (name + "-negative" if missing_input else name)
    audit.git(root, "-c", "protocol.allow=never", "-c", "protocol.file.allow=always",
              "clone", "-q", "--no-checkout", "--no-hardlinks", "--no-recurse-submodules",
              str(source), clone.name)
    if missing_input:
        # Populate only the scheduler in this extra fixture, leaving its plan absent.
        audit.git(clone, "checkout", "-q", pin, "--", "graph_task.py")
    else:
        audit.git(clone, "checkout", "-q", "--no-recurse-submodules", "--detach", pin)
    return clone


def verify_clone(clone, pin):
    if audit.git(clone, "rev-parse", "HEAD").strip() != pin:
        raise ValueError(f"Unexpected revision in {clone.name}")
    children = audit.links(audit.git(clone, "ls-tree", "-r", "-z", pin))
    for child in children:
        audit.check_path(child)
        folder = clone / child
        if folder.resolve() != folder or (folder.exists() and (not folder.is_dir() or any(folder.iterdir()))):
            raise ValueError(f"Unexpected submodule contents at {child}")
    if audit.git(clone, "status", "--porcelain", "--untracked-files=all", "--ignore-submodules=none"):
        raise ValueError(f"Unexpected changes in temporary {clone.name}")
    return len(children)


def run_check(clone, command, negative=False):
    argv = ([sys.executable, "-B", "-X", "utf8", *command[1:]]
            if command[0] == "python" else list(command))
    return subprocess.run(argv, cwd=clone, timeout=90, check=not negative, capture_output=negative,
                          env=dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="",
                                   GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0"))


def missing_plan(root, project):
    clone = clone_local(root, "FRACTALS", project, missing_input=True)
    result = run_check(clone, CASES["FRACTALS"][2][0], negative=True)
    if result.returncode != 1 or b"[Errno 2]" not in result.stderr or b"graph-plan.json" not in result.stderr:
        raise ValueError(f"Unexpected missing-plan result: {result.returncode} {result.stderr[-300:]!r}")
    print("FRACTALS missing graph-plan.json: expected exit 1, observed exit 1.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-public", action="store_true", help="Validate named profiles before any checkout")
    args = parser.parse_args(argv)
    projects = lab_fetch.catalog()
    profiles = lab_profiles.load(projects)
    scope = json.loads((audit.ROOT / "registry/public-scope.json").read_bytes())
    check_public(projects, profiles, scope)
    validate_cases(profiles)
    print(f"Public eligibility verified for {len(profiles)} profiles and their providers.", flush=True)
    if args.check_public:
        return
    total = 0
    with tempfile.TemporaryDirectory(prefix="lab-no-children-") as tmp:
        root = Path(tmp).resolve()
        for name, (scenario, _, commands) in CASES.items():
            project = projects[name]
            pin = project[2]
            clone = clone_local(root, name, project)
            lab_profiles.verify_tree(clone, profiles[name.lower(), scenario])
            total += verify_clone(clone, pin)
            for command in commands:
                print(name, " ".join(command), flush=True)
                run_check(clone, command)
                verify_clone(clone, pin)
        missing_plan(root, projects["FRACTALS"])
    print(f"Replayed {len(CASES)} profiles with {total} uninitialized children.")


if __name__ == "__main__":
    main()
