#!/usr/bin/env python3
"""Check registered submodule sources and declared mandatory dependency cycles."""

import configparser
import json
import subprocess
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def command(*args):
    result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or "command failed: " + " ".join(args))
    return result.stdout.strip()


def dependency_cycles(edges, projects):
    adjacency = {project: [] for project in projects}
    for edge in edges:
        if edge["kind"] == "depends-on" and edge.get("status") in {"declared", "active", "accepted"}:
            adjacency[edge["from"]].append(edge["to"])

    complete = set()
    active = set()
    cycles = []

    def visit(project, trail):
        if project in active:
            start = trail.index(project)
            cycles.append(trail[start:])
            return
        if project in complete:
            return
        active.add(project)
        for dependency in adjacency[project]:
            visit(dependency, trail + [dependency])
        active.remove(project)
        complete.add(project)

    for project in adjacency:
        visit(project, [project])
    return cycles


def main():
    domains = json.loads((ROOT / "domains.json").read_text(encoding="utf-8"))["domains"]
    projects = {repo["name"]: repo["path"] for domain in domains for repo in domain["repos"]}
    projects["clickbytes"] = "."
    relation_data = tomllib.loads((ROOT / "relations.toml").read_text(encoding="utf-8"))
    known = set(projects)
    invalid_edges = [
        edge for edge in relation_data["edge"]
        if edge["from"] not in known or edge["to"] not in known
    ]
    if invalid_edges:
        raise ValueError(f"relations reference unknown projects: {invalid_edges}")

    config = configparser.ConfigParser()
    config.read(ROOT / ".gitmodules", encoding="utf-8")
    module_paths = {config[section].get("path") for section in config.sections()}
    if module_paths != {repo["path"] for domain in domains for repo in domain["repos"]}:
        raise ValueError(".gitmodules and domains.json have different project paths")

    gitlinks = {
        line.split("\t", 1)[1]
        for line in command("git", "ls-files", "--stage").splitlines()
        if line.startswith("160000 ")
    }
    if gitlinks != module_paths:
        raise ValueError(f"indexed gitlinks differ from registered submodules: {sorted(module_paths ^ gitlinks)}")

    cycles = dependency_cycles(relation_data["edge"], known)
    if cycles:
        rendered = [" -> ".join(cycle) for cycle in cycles]
        raise ValueError("mandatory dependency cycles: " + "; ".join(rendered))

    declared = [edge for edge in relation_data["edge"] if edge["kind"] == "depends-on"]
    print(f"valid: {len(module_paths)} submodules, {len(relation_data['edge'])} registered project relations, {len(declared)} declared dependency edges, no mandatory dependency cycles")


if __name__ == "__main__":
    main()
