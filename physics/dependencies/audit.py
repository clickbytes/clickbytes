"""Audit pinned Git trees without following links or fetching upstream data."""
import argparse
from collections import Counter
import configparser
import json
import os
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OBJECTIVITY = "SPECIAL-THEORY-OF-OBJECTIVITY"
# Evidence belongs to these consumer revisions only. New revisions need review.
REVIEWED = {
    "ASAP": "6d6c13436f10b9c886d2e9b2012d045adb5c9be1",
    "AVED": "d17643a4955079bcaeb43b0497193840912726e8",
    "FRACTALS": "f59bb59a7b71c535f92929d85f6b4ef9fb8d7293",
    "LINKZ": "6bb4ebf0248f96c51084122420a3de337b0a9f01",
    "MATTER": "4c7fbd0b5ddc7f50d860aff07a456f9bc0b302e7",
    "PRISM": "0e1f9429df6359a77e59238c7598cd3512f067af",
    "SEED-G": "9abe0a040759998020603ea1e21ef4f871fb4132",
    OBJECTIVITY: "c9946cb371c8ea8a7d79e251bcbbe72737149b00",
    "dessert": "531ad8e064572b3763bff2b9efa262b9f31e762a",
    "model-context-language": "ae08369681fa5c73a3a38e933371fa1dd8eba28e",
    "time-matters": "d5a13735bbb0a6959e480645c4eba931214e0908",
}
WAVES = {"A": ["PRISM"], "B": ["ASAP", "FRACTALS"], "C": [OBJECTIVITY, "time-matters"],
         "D": ["AVED", "dessert", "SEED-G"], "E": ["LINKZ", "MATTER", "model-context-language"]}
# Kind, precise scenario, evidence path, first relevant line.
RULES = {
    "ASAP": ("reference", "manifest only", "tools/check-submodules.mjs", 8),
    "FRACTALS": ("reference", "graph scheduling only", "docs/SUBMODULES.md", 3),
    OBJECTIVITY: ("reference", "sibling research", "README.md", 212),
    "time-matters": ("reference", "sibling research", "WORKFLOW.md", 309),
    "SEED-G": ("reference", "source provenance", "docs/SUBMODULES.md", 5),
    "LINKZ": ("proposed", "optional integration", "docs/DEPENDENCIES.md", 7),
    "MATTER": ("compute", "Q-0002", "analysis/q0002/run.py", 83),
    "model-context-language": ("code+data", "archived examples", "experiments/build_archived_examples.py", 51),
    "dessert": ("validation", "SEED checkout check", "tools/dessert.py", 234),
    "PRISM": ("context", "graph and report", "docs/SUBMODULES.md", 3),
    ("PRISM", "research-boilerplate"): ("report", "workflow/run.py check", "workflow/run.py", 19),
    ("AVED", "dessert"): ("compute", "engine tests", ".github/workflows/ci.yml", 39),
    ("AVED", OBJECTIVITY): ("reference", "read-only upstream", "AGENTS.md", 141),
}


def git(folder, *args):
    p = subprocess.run(["git", *args], cwd=folder, capture_output=True,
                       env=dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0"))
    if p.returncode:
        raise ValueError(f"{folder.name}: {p.stderr.decode(errors='replace')}")
    return p.stdout.decode("utf-8")


def check_path(path):
    if not path or "\\" in path or ":" in path or any(
        p in {"", ".", "..", ".git"} for p in path.lower().split("/")
    ):
        raise ValueError(f"Bad path {path!r}")


def module_config(text, gitlinks):
    parser = configparser.ConfigParser(interpolation=None)
    parser.read_string(text)
    entries = {}
    seen = set()
    for section in parser.sections():
        path, url = parser[section]["path"], parser[section]["url"]
        check_path(path)
        if path.casefold() in seen:
            raise ValueError(f"Duplicate path {path}")
        seen.add(path.casefold())
        if not re.fullmatch(r"https://github\.com/clickbytes/[A-Za-z0-9._-]+", url, re.I):
            raise ValueError(f"Unreviewed source at {path}")
        entries[path] = url
    if set(entries) != set(gitlinks):
        raise ValueError(f"Gitlinks and .gitmodules differ: {set(entries) ^ set(gitlinks)}")
    return entries


def provider(url):
    return url.rsplit("/", 1)[-1].removesuffix(".git")


def links(text):
    result = {}
    for row in text.split("\0"):
        if not row.startswith("160000 "):
            continue
        meta, path = row.split("\t", 1)
        _, kind, sha = meta.split()
        if kind == "commit":
            result[path] = sha
        elif sha == "0":
            result[path] = kind
        else:
            raise ValueError(f"Unmerged path {path}")
    return result


def catalog():
    pins = links(git(ROOT, "ls-files", "-s", "-z"))
    urls = module_config(git(ROOT, "show", ":.gitmodules"), pins)
    domains = json.loads(git(ROOT, "show", ":domains.json"))["domains"]
    core = set(json.loads(git(ROOT, "show", ":registry/public-scope.json"))["core_repositories"])
    projects = {}
    for domain in domains:
        for r in domain["repos"]:
            name, path = r["name"], r["path"]
            if name not in core:
                continue
            check_path(path)
            if provider(urls[path]).lower() != name.lower():
                raise ValueError(f"Wrong origin for {path}")
            projects[name] = (path, pins[path])
    return projects


def manifest(name, read):
    formats = {
        "ASAP": ("research/submodules.json", "modules", "path", "commit"),
        "SEED-G": ("integrations/manifest.json", "submodules", "path", "commit"),
        "PRISM": ("submodules.lock.json", "dependencies", "path", "sha"),
        "LINKZ": ("integrations/registry.json", "projects", "submodule_path", "observed_main_commit"),
    }
    if name == "MATTER":
        file = "analysis/q0002/manifest.json"
        core = json.loads(read(file))["core"]
        return file, {"vendor/NOVA": (core["revision"], core["repository"])}
    if name not in formats:
        return None, {}
    file, section, path, sha = formats[name]
    index = {}
    for item in json.loads(read(file))[section]:
        if not item.get(path):
            continue
        if item[path] in index:
            raise ValueError(f"Duplicate manifest entry in {name}")
        index[item[path]] = item[sha], item.get("url") or item["repository"]
    return file, index


def in_cycles(edges):
    graph = {}
    for a, b in edges:
        graph.setdefault(a, set()).add(b)
    def reaches(src, dst):
        seen, pending = set(), [src]
        while pending:
            key = pending.pop()
            if key == dst:
                return True
            if key not in seen:
                pending.extend(graph.get(key, ()))
                seen.add(key)
        return False
    return [(a, b) for a, b in sorted(edges) if reaches(b, a)]


def history():
    """Follow actual commits in available local object stores, without checkout."""
    projects = catalog()
    aliases = {n.lower(): n for n in projects}
    pending = [(name, pin) for name, (_, pin) in projects.items()]
    seen, unavailable, edges = set(), set(), []
    while pending:
        name, pin = node = pending.pop()
        if node in seen:
            continue
        seen.add(node)
        if name not in projects:
            unavailable.add(node)
            continue
        folder = ROOT / projects[name][0]
        if not (folder / ".git").exists():
            unavailable.add(node)
            continue
        try:
            children = links(git(folder, "ls-tree", "-r", "-z", pin))
        except ValueError as exc:
            print(exc)
            unavailable.add(node)
            continue
        if children:
            urls = module_config(git(folder, "show", pin + ":.gitmodules"), children)
            for path, sha in children.items():
                target = provider(urls[path])
                child = (aliases.get(target.lower(), target), sha)
                pending.append(child)
                edges.append((node, child))
    return {"visited": len(seen), "edges": len(edges), "unavailable": sorted(unavailable),
            "cyclic_edges_by_commit": in_cycles(edges)}


def consumer_rows(folder, name, pin, projects, record):
    """Read one committed tree without relying on its current checkout revision."""
    rows = []
    aliases = {n.lower(): n for n in projects}
    directory = folder.name
    if not (folder / ".git").exists() or folder.resolve() != folder.absolute():
        raise ValueError(f"Missing or redirected checkout {directory}")
    tree = git(folder, "ls-tree", "-r", "-z", pin)
    nested = links(tree)
    files = {line.split("\t", 1)[1] for line in tree.split("\0") if line.startswith("100")}
    def read(path):
        return git(folder, "show", pin + ":" + path)
    urls = module_config(read(".gitmodules") if ".gitmodules" in files else "", nested)
    targets = {provider(url).lower() for url in urls.values()}
    if record["pin"] != pin or {n.lower() for n in record["links"]} != targets:
        raise ValueError(f"Refresh lab-links.json for {name}")
    if not nested:
        return []
    reviewed = REVIEWED.get(name) == pin
    file, declared = manifest(name, read) if reviewed else (None, {})
    if file and set(declared) != set(nested):
        raise ValueError(f"Mismatch between {name}/{file} and gitlinks")
    for path, sha in sorted(nested.items()):
        url = urls[path]
        target = aliases.get(provider(url).lower(), provider(url))
        if file:
            expected, source = declared[path]
            if expected != sha or source.removesuffix(".git").lower() != url.removesuffix(".git").lower():
                raise ValueError(f"Mismatch in {name}/{file} at {path}")
        parent = projects.get(target, (None, None))[1]
        rule = RULES.get((name, target), RULES.get(name)) if reviewed else None
        kind, scenario, src, line = rule or ("unknown", "review new revision", ".gitmodules", 1)
        if src not in files:
            raise ValueError(f"Missing evidence {name}/{src}")
        rows.append(dict(consumer=name, consumer_pin=pin, path=path, provider=target,
                         url=url, provider_pin=sha, parent_pin=parent,
                         version="external" if not parent else "same" if parent == sha else "different",
                         kind=kind, scenario=scenario, manifest=file, source=src, line=line,
                         wave=next((k for k, members in WAVES.items() if name in members), "?")))
    return rows


def scan(excluded=frozenset()):
    projects = catalog()
    snapshot = json.loads((ROOT / "registry/lab-links.json").read_bytes())
    if set(snapshot) != set(projects):
        raise ValueError("Core differs from lab-links.json")
    rows = []
    for name, (directory, pin) in sorted(projects.items()):
        if name in excluded:
            if snapshot[name]["pin"] != pin or snapshot[name]["links"]:
                raise ValueError(f"Excluded consumer {name} has a stale pin or dependency edges requiring review")
            continue
        check_path(directory)
        rows.extend(consumer_rows(ROOT / directory, name, pin, projects, snapshot[name]))
    edges = [(e["consumer"], e["provider"]) for e in rows]
    return {"schema": 1, "checked_projects": len(set(projects) - excluded), "edges": rows,
            "counts": {key: dict(Counter(e[key] for e in rows)) for key in ("version", "kind", "wave")},
            "cyclic_edges_by_name": in_cycles(edges)}


def report(data):
    counts = data["counts"]
    lines = ["# Audyt submodułów z przypiętych wersji", "",
             f"Sprawdzono {data['checked_projects']} projektów i {len(data['edges'])} ścieżek. "
             f"Według wersji rodzica: {counts['version']}. Według fal: {counts['wave']}.", "",
             "Cykliczne odwołania między nazwami projektów: " +
             ", ".join(f"{a} → {b}" for a, b in data["cyclic_edges_by_name"]), "",
             "To graf nazw. Nie dowodzi cyklu wykonawczego ani pętli na konkretnych commitach. "
             "Klasyfikacja pochodzi z kodu i dokumentacji na przypiętych wersjach. "
             "Zakres prób wykonawczych oraz decyzje opisuje [README](README.md).", "",
             "| Fala | Konsument | Ścieżka | Dostawca | Gitlink | Wersja rodzica | Stan | Rola i źródło |",
             "|---|---|---|---|---|---|---|---|"]
    for row in sorted(data["edges"], key=lambda r: (r["wave"], r["consumer"], r["path"])):
        base = f"https://github.com/clickbytes/{row['consumer']}/blob/{row['consumer_pin']}"
        link = f"{base}/{row['source']}#L{row['line']}"
        ref = (row["parent_pin"] or "—")[:10]
        lines.append(f"| {row['wave']} | {row['consumer']} | `{row['path']}` | {row['provider']} | "
                     f"`{row['provider_pin'][:10]}` | `{ref}` | {row['version']} | [{row['kind']}]({link}) |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare checked-in outputs without writing")
    parser.add_argument("--public-only", action="store_true", help="Check public trees only, retaining the full report")
    parser.add_argument("--history", action="store_true", help="Inspect reachable commit graph offline")
    args = parser.parse_args()
    if args.public_only and (not args.check or args.history):
        parser.error("--public-only requires --check without --history")
    if args.history:
        print(json.dumps(history(), indent=2))
        if not args.check:
            return
    excluded = set()
    if args.public_only:
        scope = json.loads(git(ROOT, "show", ":registry/public-scope.json"))
        excluded = set(scope["historical_when_unlisted"]).intersection(catalog())
        print("Public audit excludes core:", ", ".join(sorted(excluded)) or "none")
    data = scan(excluded)
    print("Verified checkout trees:", data["checked_projects"])
    # The committed report covers all core projects. Only leaf projects can be
    # excluded above, so all recorded edges and their counts must still match.
    expected = data
    if excluded:
        expected = json.loads((HERE / "inventory.json").read_bytes())
        projected = dict(expected, checked_projects=expected["checked_projects"] - len(excluded))
        if projected != json.loads(json.dumps(data)):
            raise SystemExit("Stale public projection of inventory.json")
    for name, content in [("inventory.json", json.dumps(expected, ensure_ascii=False, indent=2) + "\n"),
                          ("REPORT.md", report(expected))]:
        path = HERE / name
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Stale report: {name}")
        else:
            path.write_text(content, encoding="utf-8", newline="\n")
    print(len(data["edges"]), data["counts"], data["cyclic_edges_by_name"])
    if data["counts"]["kind"].get("unknown"):
        raise SystemExit("Unreviewed consumer revisions")


if __name__ == "__main__":
    main()
