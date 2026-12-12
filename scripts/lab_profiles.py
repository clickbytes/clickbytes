"""Versioned, non-recursive lab profiles. Commands in the manifest are display-only."""
import configparser
from graphlib import TopologicalSorter, CycleError
import json
import re
import subprocess

import lab_fetch as fetch

MANIFEST = fetch.ROOT / "registry" / "lab-profiles.json"


def safe_path(value):
    if not isinstance(value, str) or not all(
        re.fullmatch(r"\.?[a-zA-Z0-9_][a-zA-Z0-9_.-]*", part)
        and not part.endswith(".") and part.lower() != ".git"
        for part in value.split("/")
    ):
        raise ValueError(f"Invalid relative path: {value}")
    return value


def revision(value):
    if not isinstance(value, str) or not re.fullmatch("[0-9a-f]{40}", value):
        raise ValueError(f"Invalid revision: {value}")
    return value


def validate(doc, projects):
    if not isinstance(doc, dict) or doc.get("version") != 1 or not isinstance(doc.get("profiles"), list):
        raise ValueError("Invalid profile manifest version or list")
    profiles = {}
    edges = {}
    shared = {}
    for spec in doc["profiles"]:
        if not isinstance(spec, dict) or set(spec) - {"project", "name", "revision", "modules",
                                                     "history", "check", "evidence"}:
            raise ValueError("Malformed profile")
        name, scope = spec["project"], spec["name"]
        if not isinstance(name, str) or name not in projects:
            raise ValueError(f"Unknown project: {name}")
        if not isinstance(scope, str) or not re.fullmatch("[a-z][a-z0-9-]*", scope) or scope == "context":
            raise ValueError("Invalid profile name")
        key = name.lower(), scope
        if key in profiles:
            raise ValueError(f"Duplicate profile: {key}")
        if revision(spec["revision"]) != projects[name][2]:
            raise ValueError(f"{name} pin changed. Revalidate profile {scope}.")
        safe_path(spec["evidence"])
        if not isinstance(spec["check"], str) or not spec["check"].strip():
            raise ValueError("Missing check")
        if not isinstance(spec.get("history", []), list) or not isinstance(spec["modules"], list):
            raise ValueError("Expected arrays for history and modules")
        for commit in spec.get("history", []):
            revision(commit)
        paths = set()
        for dep in spec["modules"]:
            if not isinstance(dep, dict) or set(dep) != {"provider", "path", "revision"}:
                raise ValueError("Invalid module fields")
            provider = dep["provider"]
            if not isinstance(provider, str) or provider not in projects:
                raise ValueError(f"Unknown provider: {provider}")
            path = safe_path(dep["path"]).lower()
            if any(path == p or path.startswith(p + "/") or p.startswith(path + "/") for p in paths):
                raise ValueError(f"Duplicate or overlapping module path: {path}")
            paths.add(path)
            identity = provider, revision(dep["revision"])
            if shared.setdefault((name, path), identity) != identity:
                raise ValueError(f"Conflicting declarations for {name}/{path}")
            edges.setdefault(name, set()).add(provider)
        profiles[key] = spec
    try:
        TopologicalSorter(edges).prepare()
    except CycleError as error:
        raise ValueError(f"Mandatory profile cycle: {error.args[1]}") from error
    return profiles


def load(projects):
    profiles = validate(json.loads(MANIFEST.read_bytes()), projects)
    inventory = json.loads((fetch.ROOT / "physics/dependencies/inventory.json").read_bytes())
    links = {(r["consumer"], r["consumer_pin"], r["path"], r["provider"], r["provider_pin"])
             for r in inventory["edges"]}
    for spec in profiles.values():
        for dep in spec["modules"]:
            key = (spec["project"], spec["revision"], dep["path"], dep["provider"], dep["revision"])
            if key not in links:
                raise ValueError(f"Unverified dependency {spec['project']}/{dep['path']}. Check inventory.")
    return profiles


def verify_tree(folder, spec):
    """Check committed metadata, not the current contents of a dirty worktree."""
    sha = spec["revision"]
    def show(path):
        return fetch.git("show", f"{sha}:{path}", cwd=folder)
    if not fetch.git("ls-tree", sha, "--", spec["evidence"], cwd=folder).startswith("100"):
        raise ValueError(f"Missing evidence at {sha}: {spec['evidence']}")
    for commit in spec.get("history", []):
        fetch.git("merge-base", "--is-ancestor", commit, sha, cwd=folder)
    if not spec["modules"]:
        return
    config = configparser.ConfigParser(interpolation=None)
    config.read_string(show(".gitmodules"))
    lock = None
    if fetch.git("ls-tree", sha, "--", "submodules.lock.json", cwd=folder):
        lock = json.loads(show("submodules.lock.json"))["dependencies"]
    for dep in spec["modules"]:
        path, pin = dep["path"], dep["revision"]
        entry = fetch.git("ls-tree", sha, "--", path, cwd=folder)
        if entry != f"160000 commit {pin}\t{path}":
            raise ValueError(f"Gitlink mismatch for {path}")
        urls = [config[s]["url"].removesuffix(".git").lower() for s in config
                if config[s].get("path") == path]
        if urls != ["https://github.com/clickbytes/" + dep["provider"].lower()]:
            raise ValueError(f"Unexpected provider URL for {path}")
        if lock is not None and [d["sha"] for d in lock if d["path"] == path] != [pin]:
            raise ValueError(f"Lock mismatch for {path}")


def inspect_profile(folder, spec, inspect):
    """Return (input, pin, state, actual) rows. Never run the declared check."""
    rows = []

    def probe(path, pin, label):
        if (path.resolve() != path.absolute() or path.is_symlink()
                or (path / ".git").resolve() != path.absolute() / ".git"):
            state, head = "redirected", "-"
        else:
            state, head = inspect(path, pin)
        if head != "-" and head != pin:
            state += " (wrong SHA)"
        rows.append((label, pin, state, head))
        return state

    sha = spec["revision"]
    state = probe(folder, sha, spec["project"])
    available = state.split()[0] in {"ready", "dirty", "on-branch", "detached"}
    for history in spec.get("history", []):
        try:
            if available:
                fetch.git("merge-base", "--is-ancestor", history, sha, cwd=folder)
            rows.append(("history", history, "ready" if available else "unavailable", "-"))
        except subprocess.CalledProcessError:
            rows.append(("history", history, "missing or unrelated history", "-"))
    if available:
        try:
            verify_tree(folder, dict(spec, history=[]))
        except (ValueError, KeyError, configparser.Error, subprocess.CalledProcessError) as error:
            rows.append(("metadata", sha, f"invalid: {error}", "-"))
    for dep in spec["modules"]:
        if available:
            probe(folder / safe_path(dep["path"]), dep["revision"], dep["path"])
        else:
            rows.append((dep["path"], dep["revision"], "unavailable", "-"))
    return rows


def materialize(folder, spec, inspect):
    verify_tree(folder, spec)
    missing = []
    for dep in spec["modules"]:
        path = folder / dep["path"]
        if path.resolve() != folder.resolve() / dep["path"]:
            raise ValueError(f"Linked path refused: {path}")
        state, _ = inspect(path, dep["revision"])
        if state == "missing":
            missing.append(dep["path"])
        elif state != "ready":
            raise ValueError(f"{path}: {state}. Existing checkout preserved.")
    if missing:
        subprocess.run(["git", "-c", "submodule.recurse=false", "submodule", "update",
                        "--init", "--checkout", "--", *missing], cwd=folder, check=True)
    for dep in spec["modules"]:
        if inspect(folder / dep["path"], dep["revision"])[0] != "ready":
            raise ValueError(f"Failed verification of {dep['path']}")
