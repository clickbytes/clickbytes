"""Manage a pinned clickbytes lab checkout with Git and Python 3.11+."""
import argparse
from collections import Counter
import json
import subprocess
import sys
import tomllib

import check_dependencies
import detect_overlap
import lab_fetch as fetch
import lab_profiles
import lab_review
import lab_scope
from lab_findings import compare_revision
from lab_snapshot import audit_trees, validate_snapshot
from lab_update_guard import nested_conflicts

ROOT = fetch.ROOT


def identical_files(chosen):
    sys.path.insert(0, str(ROOT))
    from physics import audit_shared
    skipped = []
    revisions, blobs = audit_shared.inventory(set(chosen), skipped)
    if skipped:
        print("Unavailable pins:", ", ".join(skipped), file=sys.stderr)
    count = 0
    for oid, copies in sorted(blobs.items(), key=lambda item: -len(item[1])):
        if len({c[1] for c in copies}) < 2:
            continue
        count += 1
        print(oid[:12], f"{copies[0][3]} bytes", " | ".join(
            f"{name}/{path}" for _, name, path, _ in copies))
    print(f"{count} identical file groups across {len(revisions)}/{len(chosen)} available pins.")


def public_projects(projects):
    scope = json.loads((ROOT / "registry/public-scope.json").read_bytes())
    return lab_scope.allowed(projects, scope, public_only=True)


def select(projects, target, public_only=False):
    key = target.lower()
    domains = {d for d, _, _ in projects.values()}
    mode = "all" if key == "all" else "domain" if key in domains else "project"
    links = json.loads(fetch.SNAPSHOT.read_bytes())
    edges = tomllib.loads((ROOT / "relations.toml").read_text(encoding="utf-8"))["edge"]
    allowed = public_projects(projects) if public_only else None
    chosen, outside = fetch.resolve(projects, links, edges, mode, key, allowed=allowed)
    if not chosen:
        raise ValueError("No matching projects in the public checkout scope")
    if public_only and mode == "all" and set(projects) - allowed:
        print("Public checkout excludes core:", ", ".join(sorted(set(projects) - allowed)))
    for source, dep in outside:
        print(f"Outside core, skipped: {source} -> {dep}", file=sys.stderr)
    return chosen, links, edges


def inspect(folder, pin):
    if (folder.resolve() != folder.absolute() or folder.is_symlink()
            or (folder / ".git").resolve() != folder.absolute() / ".git"):
        return "redirected", "-"
    if folder.exists() and not folder.is_dir():
        return "occupied", "-"
    if not (folder / ".git").exists():
        return ("occupied" if folder.exists() and any(folder.iterdir()) else "missing"), "-"
    head = fetch.git("rev-parse", "HEAD", cwd=folder)
    if fetch.git("-c", "core.fsmonitor=false", "status", "--porcelain",
                 "--ignore-submodules=none", "--untracked-files=normal", cwd=folder):
        return "dirty", head
    if head == pin:
        return "ready", head
    branch = fetch.git("rev-parse", "--abbrev-ref", "HEAD", cwd=folder)
    return ("detached" if branch == "HEAD" else "on-branch"), head


def sync_one(folder, head, pin):
    def run(*args):
        return subprocess.run(["git", *args], cwd=folder, check=False)

    if run("cat-file", "-e", pin + "^{commit}").returncode:
        run("fetch", "--no-recurse-submodules", "origin", pin).check_returncode()
    check = run("merge-base", "--is-ancestor", head, pin)
    if check.returncode == 1:
        return "diverged"
    check.check_returncode()
    conflicts = nested_conflicts(folder, head, pin, inspect)
    if conflicts:
        print("Preserving nested work:", "; ".join(conflicts), file=sys.stderr)
        return "conflict"
    if inspect(folder, pin) != ("detached", head):
        return "changed"
    run("checkout", "--no-recurse-submodules", "--no-overwrite-ignore",
        "--detach", pin).check_returncode()
    if (inspect(folder, pin) != ("ready", pin)
            or fetch.git("rev-parse", "--abbrev-ref", "HEAD", cwd=folder) != "HEAD"):
        print(f"{folder}: HEAD or worktree changed during update", file=sys.stderr)
        return "changed"
    return "updated"


def workspace(projects, chosen, action, dry):
    counts = Counter()
    missing = []
    for name, why in chosen.items():
        _, path, pin = projects[name]
        folder = ROOT / path
        state, head = inspect(folder, pin)
        if action == "get" and state == "missing":
            missing.append(path)
        if action == "update" and state == "detached" and not dry:
            state = sync_one(folder, head, pin)
            if state == "updated":
                head = pin
        counts[state] += 1
        print(f"{state:11} {path}  HEAD={head[:10]} pin={pin[:10]}  ({why})")
    print(f"{len(chosen)} selected |", dict(counts))
    if dry:
        print("Preview only. Detached revisions require a fast-forward check before update.")
        return 0
    if missing:
        subprocess.run(["git", "-c", "submodule.recurse=false", "submodule",
                        "update", "--init", "--checkout", "--", *missing],
                       cwd=ROOT, check=True)
        print(f"Initialized {len(missing)} submodules.")
    if action != "status" and set(counts) - {"ready", "missing", "updated"}:
        print("Some checkouts were preserved. Review lab status.", file=sys.stderr)
        return 2
    return 0


def graph(projects, chosen, links, edges):
    ids = {n.lower(): f"p{i}" for i, n in enumerate(sorted(chosen))}
    print("flowchart LR")
    for domain in sorted({projects[n][0] for n in chosen}):
        print(f"  subgraph {domain}")
        for n in sorted(chosen):
            if projects[n][0] == domain:
                print(f'    {ids[n.lower()]}["{n}"]')
        print("  end")
    for n in sorted(chosen):
        for dep in links[n]["links"]:
            if dep.lower() in ids:
                print(f"  {ids[n.lower()]} -->|submodule| {ids[dep.lower()]}")
    for e in edges:
        if (e.get("status") in {"declared", "active", "accepted"}
                and e["from"] in chosen and e["to"] in chosen):
            print(f'  {ids[e["from"].lower()]} -.->|{e["kind"]}| {ids[e["to"].lower()]}')


def experiment_rows():
    rows = json.loads((ROOT / "registry/integrations.json").read_bytes())["experiments"]
    progress = json.loads((ROOT / "registry/experiment-readiness.json").read_bytes())
    states = progress["experiments"]
    if progress["version"] != 1 or set(states) != {e["id"] for e in rows} or len(rows) != len(states):
        raise ValueError("Check integration IDs and readiness registry")
    for row in rows:
        state = states[row["id"]]
        if state["state"] not in {"planned", "preflight", "pilot", "verified"} or not state["next"]:
            raise ValueError(f"Invalid readiness entry for {row['id']}")
        if state["state"] != "planned" and not (ROOT / lab_profiles.safe_path(state["evidence"])).is_file():
            raise ValueError(f"Missing evidence for {row['id']}")
        yield row, state


def research(projects, domain):
    names = {name for name, (d, _, _) in projects.items() if d == domain}
    if not names:
        raise ValueError(f"Unknown domain {domain}")
    allowed = public_projects(projects)
    names &= allowed
    print(f"# {domain} | cached findings")
    queue = ROOT / domain / "QUEUE.md"
    if queue.exists():
        print(f"Priority queue: {queue}")
    for name in sorted(names):
        path = ROOT / "findings" / (name + ".json")
        if not path.exists():
            print(f"{name}: no findings snapshot | no-data | catalog={projects[name][2] or '-'}")
            continue
        data = json.loads(path.read_bytes())
        revision = compare_revision(data.get("_index"), projects[name][2])
        questions = data.get("open_questions") or []
        print(f"{name} ({data.get('version') or 'unversioned'}) | {len(questions)} open")
        print(f"  {revision.state} | observed={revision.observed or '-'} | catalog={revision.expected or '-'}")
        for q in questions:
            print(f"  {q.get('id', '?')} {q.get('title', '')}")
    print("Cross-project experiments:")
    for experiment, state in experiment_rows():
        if names.intersection(experiment["repositories"]) and set(experiment["repositories"]) <= allowed:
            print(experiment["id"], state["state"], ", ".join(experiment["repositories"]), experiment["question"])
            print("  Next:", state["next"])
            if "evidence" in state:
                print("  Evidence:", state["evidence"])


def profile_spec(projects, target, scope):
    profiles = lab_profiles.load(projects)
    spec = profiles.get((target.lower(), scope))
    if not spec:
        raise ValueError(f"No {scope} profile for {target}. See lab profiles.")
    return spec


def profile_status(projects, spec):
    folder = ROOT / projects[spec["project"]][1]
    rows = lab_profiles.inspect_profile(folder, spec, inspect)
    print(f"{spec['project']} / {spec['name']} | {folder}")
    for path, pin, state, head in rows:
        print(f"  {path}: {state} | required={pin} HEAD={head}")
    ready = all(state == "ready" for _, _, state, _ in rows)
    print("Git inputs:", "ready" if ready else "not ready")
    print("Scenario check not run:", spec["check"])
    return 0 if ready else 2


def profile_graph(projects, spec):
    name = spec["project"]
    print("flowchart LR")
    print("  %% Solid edges require Git inputs. Citations and research relations are omitted.")
    print(f'  p0["{name} · {projects[name][1]} @ {spec["revision"][:12]}"]')
    for index, dep in enumerate(spec["modules"], 1):
        print(f'  p{index}["{dep["provider"]} · {dep["path"]} @ {dep["revision"][:12]}"]')
        print(f'  p0 -->|requires| p{index}')
    for index, sha in enumerate(spec.get("history", []), 1):
        print(f'  p0 -->|requires history| h{index}["{name} @ {sha[:12]}"]')


def get_profile(projects, target, scope, dry):
    spec = profile_spec(projects, target, scope)
    name = spec["project"]
    _, path, pin = projects[name]
    project = ROOT / path
    print(f"{scope}: {path} @ {pin[:12]} ({spec['evidence']})")
    for dep in spec["modules"]:
        print(f"  {dep['path']} -> {dep['provider']} @ {dep['revision'][:12]}")
    for commit in spec.get("history", []):
        print(f"  requires history: {commit}")
    if dry:
        state, _ = inspect(project, pin)
        print(f"Preview only. {path}: {state}")
        if state == "ready":
            lab_profiles.verify_tree(project, spec)
            for dep in spec["modules"]:
                print(dep["path"], inspect(project / dep["path"], dep["revision"])[0])
    else:
        if workspace(projects, {name: scope}, "get", False):
            return 2
        if inspect(project, pin)[0] != "ready":
            raise ValueError(f"{path}: existing checkout preserved.")
        lab_profiles.materialize(project, spec, inspect)
    print(f"Check from {path}: {spec['check']}")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog="lab", description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for name, help_text in [
        ("get", "Initialize missing core projects and their dependencies"),
        ("status", "Compare local checkouts with parent pins"),
        ("update", "Advance only clean detached checkouts to newer parent pins"),
        ("graph", "Print the dependency graph in Mermaid format"),
        ("overlaps", "Compare cached research questions and identical files at local pins"),
    ]:
        sub = commands.add_parser(name, help=help_text)
        if name == "get":
            sub.add_argument("target")
            sub.add_argument("--public-only", action="store_true",
                             help="Exclude core entries marked historical_when_unlisted (context only)")
        else:
            sub.add_argument("target", nargs="?", default="all")
        if name in {"get", "status", "graph"}:
            sub.add_argument("--profile", default="context",
                             help="Full context (default) or scenario from lab profiles")
        if name in {"get", "update"}:
            sub.add_argument("--dry-run", action="store_true")
    commands.add_parser("profiles", help="List declared scenarios and their checks")
    audit = commands.add_parser("audit", help="Check registry, gitlinks, pins and mandatory cycles")
    audit.add_argument("--public-only", action="store_true", help="Skip restricted checkout trees")
    commands.add_parser("research", help="Show domain questions and experiments").add_argument("domain")
    review = commands.add_parser("review", help="Review shared research proposals and their sources")
    review.add_argument("candidate", nargs="?", help="Show one decision card, e.g. PROVENANCE")
    review.add_argument("--verify-sources", action="store_true", help="Check all sources at the recorded Git revisions")
    args = parser.parse_args(argv)
    projects = fetch.catalog()
    if args.action == "review":
        return lab_review.report(projects, experiment_rows(), args.candidate, args.verify_sources)
    if args.action == "profiles":
        for spec in lab_profiles.load(projects).values():
            print(f"lab get {spec['project']} --profile {spec['name']}  |  {spec['check']}")
        return
    if args.action == "get" and args.profile != "context":
        if args.public_only:
            parser.error("--public-only requires the context profile")
        return get_profile(projects, args.target, args.profile, args.dry_run)
    if args.action in {"status", "graph"} and args.profile != "context":
        spec = profile_spec(projects, args.target, args.profile)
        if args.action == "status":
            return profile_status(projects, spec)
        return profile_graph(projects, spec)
    if args.action == "research":
        return research(projects, args.domain.lower())
    chosen, links, edges = select(projects, getattr(args, "target", "all"),
                                  getattr(args, "public_only", False))
    if args.action == "audit":
        inventory = json.loads((ROOT / "physics/dependencies/inventory.json").read_bytes())
        grouped = validate_snapshot(projects, links, inventory)
        counts = audit_trees(ROOT, projects, links, grouped, chosen)
        profiles = lab_profiles.load(projects)
        verified = 0
        for spec in profiles.values():
            if spec["project"] not in chosen:
                continue
            project = ROOT / projects[spec["project"]][1]
            if (project / ".git").exists():
                lab_profiles.verify_tree(project, spec)
                verified += 1
        states = Counter(state["state"] for _, state in experiment_rows())
        check_dependencies.main()
        print("Experiments:", dict(states))
        print(f"Verified snapshot metadata: {len(projects)} core pins, {len(inventory['edges'])} gitlinks.")
        print(f"Git trees: {counts['checked']} checked, {counts['absent']} absent (pending), "
              f"{counts['excluded']} excluded.")
        print(f"{len(profiles)} profile declarations, {verified} locally verified against Git trees.")
    elif args.action == "graph":
        graph(projects, chosen, links, edges)
    elif args.action == "overlaps":
        records = detect_overlap.load_records(set(chosen))
        matches = detect_overlap.similarities(records, threshold=0.42)
        print(f"{len(records)} records, {len(matches)} candidates at 0.42. Review before merging.")
        for m in matches:
            print(f"{m['similarity']:.3f}", *[f"{r['repository']} {r['id']} {r['text']}"
                  for r in (m["left"], m["right"])], sep=" | ")
        identical_files(chosen)
    else:
        return workspace(projects, chosen, args.action, getattr(args, "dry_run", False))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, RuntimeError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
