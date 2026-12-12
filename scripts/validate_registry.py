#!/usr/bin/env python3
"""Validate programme, ownership, domain and submodule registries together."""

import configparser
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    domains = load_json(ROOT / "domains.json")["domains"]
    programmes = load_json(ROOT / "registry" / "programmes.json")["programmes"]
    responsibilities = load_json(ROOT / "registry" / "responsibilities.json")["responsibilities"]
    ownership = load_json(ROOT / "registry" / "ownership.json")["mechanisms"]
    integrations = load_json(ROOT / "registry" / "integrations.json")
    graphs = load_json(ROOT / "registry" / "graphs.json")["graphs"]
    lab = load_json(ROOT / "registry" / "lab.json")
    public_scope = load_json(ROOT / "registry" / "public-scope.json")
    roadmap = load_json(ROOT / "registry" / "roadmap.json")["stages"]

    projects = {}
    for domain in domains:
        for project in domain["repos"]:
            name, path = project["name"], project["path"]
            if name in projects:
                raise ValueError(f"duplicate project name: {name}")
            if not (ROOT / path).exists():
                raise ValueError(f"registered project path is missing: {name} -> {path}")
            projects[name] = path
    if lab.get("repository") != "clickbytes/clickbytes" or lab.get("path") != "." or not (ROOT / lab["path"]).is_dir():
        raise ValueError("central laboratory repository registration is invalid")

    assignments = [name for programme in programmes for name in programme["repositories"]]
    programme_for = {
        repository: programme["id"]
        for programme in programmes
        for repository in programme["repositories"]
    }
    if len(assignments) != len(set(assignments)):
        raise ValueError("a project appears in more than one primary programme")
    if set(assignments) != set(projects) | {"clickbytes"}:
        missing = sorted((set(projects) | {"clickbytes"}) - set(assignments))
        unknown = sorted(set(assignments) - set(projects) - {"clickbytes"})
        raise ValueError(f"programme coverage mismatch: missing={missing}, unknown={unknown}")
    responsibility_names = [entry["repository"] for entry in responsibilities]
    if len(responsibility_names) != len(set(responsibility_names)) or set(responsibility_names) != set(assignments):
        raise ValueError("each programme assignment must have exactly one primary responsibility")
    core_names = set(public_scope["core_repositories"])
    extension_names = {entry["repository"] for entry in public_scope["extensions"]}
    if (public_scope["core_repository_count"] != len(core_names)
            or public_scope["registered_repository_count"] != len(assignments)
            or public_scope["registered_submodule_count"] != len(projects)
            or core_names | extension_names != set(assignments)
            or core_names & extension_names):
        raise ValueError("public scope counts and repository sets do not match the registries")
    programme_ids = {programme["id"] for programme in programmes}
    for responsibility in responsibilities:
        if (responsibility["programme"] not in programme_ids
                or responsibility["programme"] != programme_for[responsibility["repository"]]
                or not responsibility["responsibility"].strip()):
            raise ValueError(f"invalid responsibility record: {responsibility['repository']}")

    config = configparser.ConfigParser()
    config.read(ROOT / ".gitmodules", encoding="utf-8")
    module_paths = {config[section].get("path") for section in config.sections()}
    names_by_path = {path: name for name, path in projects.items()}
    if len(module_paths) != len(config.sections()) or len(names_by_path) != len(projects):
        raise ValueError("duplicate registered submodule path")
    if module_paths != set(projects.values()):
        raise ValueError("domain paths and .gitmodules paths do not match")
    for section in config.sections():
        path = config[section]["path"]
        url = config[section].get("url", "")
        if url.removesuffix(".git").casefold() != ("https://github.com/clickbytes/" + names_by_path[path]).casefold():
            raise ValueError(f"unexpected submodule source for {config[section]['path']}")
    index = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--stage"], check=True, capture_output=True, text=True)
    gitlinks = {line.split("\t", 1)[1] for line in index.stdout.splitlines() if line.startswith("160000 ")}
    if gitlinks != module_paths:
        raise ValueError(f"gitlink coverage mismatch: missing={sorted(module_paths - gitlinks)}, extra={sorted(gitlinks - module_paths)}")
    for path in projects.values():
        head = subprocess.run(["git", "-C", str(ROOT / path), "rev-parse", "--verify", "HEAD"], capture_output=True, text=True)
        if head.returncode or not re.fullmatch(r"[0-9a-f]{40,64}", head.stdout.strip()):
            raise ValueError(f"project has no valid checked-out revision: {path}")
    status = subprocess.run(["git", "-C", str(ROOT), "submodule", "status"], check=True, capture_output=True, text=True)
    markers = [line[0] for line in status.stdout.splitlines()]
    if len(markers) != len(module_paths) or any(marker in {"-", "U"} for marker in markers):
        raise ValueError("a registered submodule is uninitialized or conflicted")
    advanced_checkouts = markers.count("+")
    if advanced_checkouts:
        raise ValueError(f"{advanced_checkouts} project revisions differ from the parent pin")
    if len({item["mechanism"].casefold() for item in ownership}) != len(ownership):
        raise ValueError("duplicate mechanism assignment")

    for mechanism in ownership:
        if mechanism["owner"] not in projects:
            raise ValueError(f"unknown mechanism owner: {mechanism['owner']}")
        unknown_consumers = set(mechanism["consumers"]) - set(projects) - {"all programmes"}
        if unknown_consumers:
            raise ValueError(f"unknown consumers for {mechanism['mechanism']}: {sorted(unknown_consumers)}")

    experiment_ids = [experiment["id"] for experiment in integrations["experiments"]]
    if experiment_ids != [f"X{i:02d}" for i in range(1, 13)]:
        raise ValueError("integration experiments must cover X01 through X12 in order")
    known_projects = set(projects) | {"clickbytes"}
    for experiment in integrations["experiments"]:
        unknown = set(experiment["repositories"]) - known_projects
        if unknown:
            raise ValueError(f"unknown projects in {experiment['id']}: {sorted(unknown)}")

    for path in (ROOT / "contracts").glob("*.schema.json"):
        json.loads(path.read_text(encoding="utf-8"))
        if not re.fullmatch(r"[a-z]+\.schema\.json", path.name):
            raise ValueError(f"unexpected contract filename: {path.name}")

    graph_ids = [graph["id"] for graph in graphs]
    if set(graph_ids) != {"project", "research", "scientific", "evidence", "model-genealogy"} or len(graph_ids) != 5:
        raise ValueError("the five graph responsibilities must remain distinct")
    stage_ids = [stage["id"] for stage in roadmap]
    allowed_statuses = {"not_started", "in_progress", "complete"}
    if stage_ids != [f"U{i:02d}" for i in range(12)] or any(stage["status"] not in allowed_statuses for stage in roadmap):
        raise ValueError("roadmap must track U00 through U11 with valid statuses")

    print(f"valid: {len(projects)} initialized submodules ({advanced_checkouts} checked-out revisions differ from the parent pin), {len(assignments)} programme assignments, {len(ownership)} owners, {len(experiment_ids)} integration experiments, {len(graph_ids)} graphs, {len(stage_ids)} roadmap stages, {len(list((ROOT / 'contracts').glob('*.schema.json')))} contracts")


if __name__ == "__main__":
    main()
