"""Select lab projects in a non-recursive clone of clickbytes/clickbytes.

Python 3.11+. Run from any directory. Preview by default, add --apply to fetch.
    python scripts/lab_fetch.py project PRISM
    python scripts/lab_fetch.py domain physics --apply
    python scripts/lab_fetch.py all --apply

One checkout per registered project at the parent index revision. This gives
research context, not nested build directories or package dependencies.
After changing pins, run refresh in a populated checkout and track the JSON.
"""
import argparse
import json
import os
import subprocess
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "registry" / "lab-links.json"


def git(*args, cwd=ROOT):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0", GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="")
    return subprocess.check_output(["git", *args], cwd=cwd, text=True, env=env).strip()


def catalog():
    domains = json.loads((ROOT / "domains.json").read_bytes())["domains"]
    scope = json.loads((ROOT / "registry/public-scope.json").read_bytes())
    core = set(scope["core_repositories"])
    pins = {}
    for line in git("ls-files", "--stage").splitlines():
        if line.startswith("160000 "):
            _, sha, stage, path = line.split(maxsplit=3)
            if stage != "0":
                raise ValueError(f"Unmerged submodule {path}")
            pins[path] = sha
    return {r["name"]: (d["id"], r["path"], pins[r["path"]])
            for d in domains for r in d["repos"] if r["name"] in core}


def refresh(projects):
    links = {}
    for name, (_, path, sha) in sorted(projects.items()):
        cwd = ROOT / path
        if not (cwd / ".git").exists():
            raise ValueError(f"Missing checkout {path}")
        targets = set()
        if git("ls-tree", sha, "--", ".gitmodules", cwd=cwd):
            urls = git("config", "--blob", sha + ":.gitmodules",
                       "--get-regexp", r"^submodule\..*\.url$", cwd=cwd)
            for line in urls.splitlines():
                url = line.split(maxsplit=1)[1]
                if "/clickbytes/" not in url.replace(":", "/"):
                    raise ValueError(f"Review external dependency in {name}")
                targets.add(url.rstrip("/").split("/")[-1].removesuffix(".git"))
        links[name] = {"pin": sha, "links": sorted(targets)}
    SNAPSHOT.write_text(json.dumps(links, indent=2) + "\n", encoding="utf-8")


def resolve(projects, links, edges, mode, target, allowed=None):
    names = {name.lower(): name for name in projects}
    selected = {name: mode for name, (domain, path, _) in projects.items()
                if mode == "all" or (mode == "domain" and domain == target)
                or (mode == "project" and target in (name.lower(), Path(path).name.lower()))}
    if not selected:
        raise ValueError(f"Unknown core {mode} '{target}'")
    if allowed is not None:
        selected = {name: why for name, why in selected.items() if name in allowed}
    pending = list(selected)
    outside = set()
    while pending:
        name = pending.pop()
        record = links.get(name, {})
        if record.get("pin") != projects[name][2]:
            raise ValueError(f"Stale lab-links.json for {name}. Run refresh.")
        deps = list(record["links"])
        deps.extend(e["to"] for e in edges if e["from"] == name
                    and e["kind"] in {"depends-on", "imports", "applies"}
                    and e.get("status") in {"declared", "active", "accepted"})
        for dep in deps:
            canonical = names.get(dep.lower())
            if not canonical:
                outside.add((name, dep))
            elif canonical not in selected and (allowed is None or canonical in allowed):
                selected[canonical] = name
                pending.append(canonical)
    return selected, sorted(outside)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("mode", choices=["project", "domain", "all", "refresh"])
    parser.add_argument("target", nargs="?", default="")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    if bool(args.target) != (args.mode in ("domain", "project")):
        parser.error("Only project and domain require a name")
    projects = catalog()
    if args.mode == "refresh":
        return refresh(projects)
    edges = tomllib.loads((ROOT / "relations.toml").read_text(encoding="utf-8"))["edge"]
    selected, outside = resolve(projects, json.loads(SNAPSHOT.read_bytes()), edges,
                                args.mode, args.target.lower())
    missing, conflicts = [], []
    for name, reason in selected.items():
        _, path, pin = projects[name]
        folder = ROOT / path
        state = "ready"
        if (folder / ".git").exists():
            if git("rev-parse", "HEAD", cwd=folder) != pin:
                conflicts.append(path)
                state = "different HEAD"
        elif folder.exists() and any(folder.iterdir()):
            conflicts.append(path)
            state = "occupied"
        else:
            missing.append(path)
            state = "fetch"
        print(f"{state:15} {path}  {pin[:10]}  ({reason})")
    for source, dep in outside:
        print(f"Outside core, skipped: {source} -> {dep}")
    print(f"{len(selected)} selected, {len(missing)} missing, {len(conflicts)} conflicts")
    if args.apply:
        if conflicts:
            raise ValueError("Existing worktrees preserved. Use a fresh non-recursive clone.")
        if missing:
            subprocess.run(["git", "-c", "submodule.recurse=false", "submodule",
                            "update", "--init", "--checkout", "--", *missing],
                           cwd=ROOT, check=True)
    else:
        print("Preview only. Add --apply to fetch missing checkouts.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(str(error)) from error
