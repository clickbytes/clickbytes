#!/usr/bin/env python3
"""Audit nested submodule references without fetching or initializing them."""

import configparser
import json
import posixpath
import subprocess
from collections import Counter
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parent.parent
MAX_DEPTH = 6
MAX_NODES = 500


def git(cwd, *args):
    result = subprocess.run(["git", "-C", str(cwd), *args], capture_output=True, text=True)
    if result.returncode:
        return None
    return result.stdout.strip()


def canonical_url(url, parent_url=None):
    if parent_url and not urlsplit(url).scheme and not url.startswith("git@"):
        url = urljoin(parent_url.rstrip("/") + "/", url)
    if url.startswith("git@github.com:"):
        url = "https://github.com/" + url.split(":", 1)[1]
    parsed = urlsplit(url)
    path = parsed.path.rstrip("/")
    if path.endswith(".git"):
        path = path[:-4]
    return urlunsplit((parsed.scheme.lower(), parsed.netloc.lower(), path, "", ""))


def read_root_registries():
    config = configparser.ConfigParser()
    config.read(ROOT / ".gitmodules", encoding="utf-8")
    modules = {config[section]["path"]: config[section]["url"] for section in config.sections()}
    domains = json.loads((ROOT / "domains.json").read_text(encoding="utf-8"))["domains"]
    physics = next(domain for domain in domains if domain["id"] == "physics")
    roots = {project["path"]: project["name"] for project in physics["repos"]}
    stages = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--stage"], check=True, capture_output=True, text=True)
    pins = {
        fields[3]: fields[1]
        for line in stages.stdout.splitlines()
        if line.startswith("160000 ")
        for fields in [line.replace("\t", " ").split()]
    }
    local_by_url = {canonical_url(modules[path]): ROOT / path for path in modules if path in pins}
    return modules, roots, pins, local_by_url


def tree_gitlinks(repo_path, revision):
    output = git(repo_path, "ls-tree", "-r", revision)
    if output is None:
        return {}
    links = {}
    for line in output.splitlines():
        header, separator, path = line.partition("\t")
        fields = header.split()
        if separator and len(fields) == 3 and fields[0] == "160000":
            links[path] = fields[2]
    return links


def module_urls(repo_path, revision, parent_url):
    content = git(repo_path, "show", f"{revision}:.gitmodules")
    if content is None:
        return {}
    config = configparser.ConfigParser()
    config.read_string(content)
    return {
        config[section]["path"]: canonical_url(config[section]["url"], parent_url)
        for section in config.sections()
        if config[section].get("path") and config[section].get("url")
    }


def audit():
    modules, root_names, pins, local_by_url = read_root_registries()
    nodes, edges, unresolved, cycles, truncated = {}, [], [], [], []
    visits = Counter()

    def visit(url, revision, local_path, depth, ancestry):
        key = f"{url}@{revision}"
        if key in ancestry:
            cycles.append(ancestry[ancestry.index(key):] + [key])
            return key
        visits[key] += 1
        if key in nodes:
            return key
        if len(nodes) >= MAX_NODES:
            truncated.append({"node": key, "reason": "node-limit", "limit": MAX_NODES})
            return key
        nodes[key] = {"id": key, "repository": url, "revision": revision, "depth": depth}
        if depth >= MAX_DEPTH:
            truncated.append({"node": key, "reason": "depth-limit", "limit": MAX_DEPTH})
            return key
        if not local_path or git(local_path, "cat-file", "-e", f"{revision}^{{commit}}") is None:
            unresolved.append({"node": key, "reason": "commit-not-present-in-local-clone"})
            return key

        urls = module_urls(local_path, revision, url)
        links = tree_gitlinks(local_path, revision)
        for path, child_revision in sorted(links.items()):
            child_url = urls.get(path)
            if not child_url:
                unresolved.append({"parent": key, "path": path, "revision": child_revision, "reason": "gitlink-has-no-url"})
                continue
            child_key = f"{child_url}@{child_revision}"
            edges.append({"from": key, "to": child_key, "path": path, "kind": "submodule-reference"})
            child_path = local_by_url.get(child_url)
            if child_path is None:
                candidate = local_path / path
                if git(candidate, "rev-parse", "--show-toplevel"):
                    child_path = candidate
            if child_key in ancestry + [key]:
                cycles.append((ancestry + [key])[ (ancestry + [key]).index(child_key): ] + [child_key])
                continue
            visit(child_url, child_revision, child_path, depth + 1, ancestry + [key])
        return key
    
    root_ids = []
    for path, name in sorted(root_names.items()):
        revision = pins.get(path)
        url = modules.get(path)
        if revision and url:
            root_ids.append({
                "project": name,
                "path": path,
                "id": visit(canonical_url(url), revision, ROOT / path, 0, []),
            })

    duplicates = [
        {"node": key, "references": count}
        for key, count in sorted(visits.items())
        if count > 1
    ]
    return {
        "schema_version": 1,
        "scope": "physics-domain roots and locally available nested submodule metadata",
        "policy": {"network_fetch": False, "max_depth": MAX_DEPTH, "max_nodes": MAX_NODES},
        "roots": root_ids,
        "nodes": list(nodes.values()),
        "edges": edges,
        "duplicate_references": duplicates,
        "cycles": cycles,
        "unresolved": unresolved,
        "truncated": truncated,
    }


def main():
    report = audit()
    output = ROOT / "audits" / "reproducibility" / "physics-recursive-submodules.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    summary = (
        "# Physics recursive submodule audit\n\n"
        "This bounded local scan reads pinned commits and `.gitmodules` metadata. It does not fetch or initialize submodules. A listed edge records a repository reference, not a mandatory runtime dependency.\n\n"
        f"- Root projects: {len(report['roots'])}\n"
        f"- Unique repository/commit nodes: {len(report['nodes'])}\n"
        f"- Submodule references: {len(report['edges'])}\n"
        f"- Repeated references: {len(report['duplicate_references'])}\n"
        f"- Cycles detected: {len(report['cycles'])}\n"
        f"- Unresolved references: {len(report['unresolved'])}\n"
        f"- Bounded scan stops: {len(report['truncated'])}\n\n"
        "Unresolved commits are not fetched. Review `physics-recursive-submodules.json` for paths and exact repository revisions.\n"
    )
    (output.parent / "physics-recursive-submodules.md").write_text(summary, encoding="utf-8")
    print(f"audited {len(report['roots'])} physics roots, {len(report['nodes'])} unique repository/commit nodes, {len(report['edges'])} references; {len(report['unresolved'])} unresolved")


if __name__ == "__main__":
    main()
