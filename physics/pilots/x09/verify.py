"""X09 one-record interoperability replay. Run with Python 3.11+, jsonschema and Node.js."""
import argparse
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
import tempfile

from jsonschema import Draft202012Validator

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
LAB = "f102215888f3ec8e2939b34ae440862398f358e3"
MATTER = "4c7fbd0b5ddc7f50d860aff07a456f9bc0b302e7"
LINKZ = "6bb4ebf0248f96c51084122420a3de337b0a9f01"
TOOLS = "6a4b5c47813bae2562486289996d2f348b4a77fe"
PROTOCOL = "55d821713c6ce243c827f3dad5e42ca62adea65fa63087be3863531e1863660a"
REPOS = {LAB: "", MATTER: "computation/MATTER", LINKZ: "lab/LINKZ",
         TOOLS: "lab/research-boilerplate"}
CLAIM = "claims/C-0003.md"
RESULT = "analysis/results/q0002.json"
MANIFEST = "analysis/q0002/manifest.json"


def read(revision, path):
    return subprocess.check_output(
        ["git", "-C", str(ROOT / REPOS[revision]), "show", f"{revision}:{path}"])


def baseline():
    """Direct reader limited to the exact pinned frontmatter syntax."""
    source = read(MATTER, CLAIM).decode().replace("\r\n", "\n")
    fields = dict(line.split(": ", 1) for line in source.split("---")[1].splitlines()
                  if ": " in line)
    assumptions = []
    for key in fields["assumes"][1:-1].split(", "):
        raw = read(MATTER, f"claims/{key}.md").decode()
        title = next(line for line in raw.splitlines() if line.startswith("title: "))
        assumptions.append([key, json.loads(title[7:])])
    return {
        "id": fields["id"], "status": fields["status"],
        "statement": source.split("## Statement\n")[1].split("\n## ")[0].strip(),
        "evidence_text": source.split("## Evidence\n")[1].split("\n## ")[0].strip(),
        "assumptions": assumptions,
        "source": {"repository": "clickbytes/MATTER", "path": CLAIM, "revision": MATTER},
        "evidence_source": {"repository": "clickbytes/MATTER", "path": RESULT, "revision": MATTER},
        "test": fields["evidence"][1:-1],
        "sha256": sha256(read(MATTER, RESULT)).hexdigest(),
        "nova": json.loads(read(MATTER, MANIFEST))["core"]["revision"],
    }


def export(parser):
    fields, body = parser["parse"](read(MATTER, CLAIM).decode())
    assumptions = []
    for key in fields["assumes"]:
        record, _ = parser["parse"](read(MATTER, f"claims/{key}.md").decode())
        assumptions.append(record["id"] + ": " + record["title"])
    test, = fields["evidence"]
    path, function = test.split("::")
    if "def " + function + "(" not in read(MATTER, path).decode():
        raise ValueError("Pinned test reference missing")
    origin = {"repository": "clickbytes/MATTER", "revision": MATTER}
    model = {
        "schema_version": 1, "id": "clickbytes/MATTER/" + fields["id"],
        "owner": "MATTER", "version": MATTER, "assumptions": assumptions,
        "scope": [parser["section"](body, "Statement")], "source": dict(origin, path=CLAIM),
    }
    evidence = {
        "schema_version": 1, "id": "clickbytes/MATTER/q0002", "type": "computation",
        "source": dict(origin, path=RESULT), "references": [test],
        "independent_roots": [], "notes": parser["section"](body, "Evidence"),
    }
    return {"model": model, "evidence": evidence, "status": fields["status"],
            "nova": json.loads(read(MATTER, MANIFEST))["core"]["revision"],
            "sha256": sha256(read(MATTER, RESULT)).hexdigest()}


def linkz(directory, payload):
    (directory / "engine.cjs").write_bytes(read(LINKZ, "prototype/engine.js"))
    js = """
    const engine = require('./engine.cjs');
    const payload = JSON.parse(require('fs').readFileSync(0,'utf8'));
    const {model:m,evidence:e}=payload;
    const graph = engine.graphProjection({supportNodes:[
      {id:e.id,kind:'evidence',revision:e.source.revision},
      {id:m.id,kind:'claim',revision:m.source.revision,support_sets:[[e.id]]}
    ]});
    const lineage=graph.nodes.map(n=>({id:n.id,parents:graph.edges
        .filter(edge=>edge.to===n.id).map(edge=>edge.from)}));
    const trace=engine.traceRoots(lineage,[m.id]);
    const missing=engine.traceRoots(lineage.filter(n=>n.id!==e.id),[m.id]);
    const duplicate=engine.assessLineage([...lineage,{id:'copy',parents:[e.id]}],[m.id,'copy']);
    console.log(JSON.stringify({payload,graph,trace,missing,duplicate}));
    """
    return json.loads(subprocess.check_output(
        ["node", "-e", js], cwd=directory, input=json.dumps(payload).encode()))


def receive(packet):
    model, evidence = packet["model"], packet["evidence"]
    return {
        "id": model["id"].split("/")[-1], "status": packet["status"],
        "statement": model["scope"][0], "evidence_text": evidence["notes"],
        "assumptions": [item.split(": ", 1) for item in model["assumptions"]],
        "source": model["source"], "evidence_source": evidence["source"],
        "test": evidence["references"][0], "sha256": packet["sha256"], "nova": packet["nova"],
    }


def run():
    if sha256((HERE / "PROTOCOL.md").read_text(encoding="utf-8").encode()).hexdigest() != PROTOCOL:
        raise ValueError("Protocol changed")
    expected = baseline()
    with tempfile.TemporaryDirectory() as temp:
        folder = Path(temp)
        tool = folder / "records.py"
        tool.write_bytes(read(TOOLS, "tools/records.py"))
        received = linkz(folder, export(runpy.run_path(str(tool))))
    packet = received["payload"]
    validators = {name: Draft202012Validator(json.loads(read(LAB, f"contracts/{name}.schema.json")))
                  for name in ("model", "evidence")}
    for name, validator in validators.items():
        validator.validate(packet[name])
    Draft202012Validator(json.loads(read(LINKZ, "spec/v2/knowledge-graph.schema.json"))).validate(
        received["graph"])
    missing, wrong = deepcopy(packet), deepcopy(packet)
    missing["model"]["assumptions"].pop()
    wrong["evidence"]["source"]["revision"] = "0" * 40
    validators["model"].validate(missing["model"])
    validators["evidence"].validate(wrong["evidence"])
    root = packet["evidence"]["id"]
    checks = {
        "readout": receive(packet) == expected,
        "trace": received["trace"]["complete"] and received["trace"]["roots"] == [root],
        "missing_assumption_detected": receive(missing) != expected,
        "changed_revision_detected": receive(wrong) != expected,
        "dangling_root_detected": not received["missing"]["complete"]
            and received["missing"]["missing"] == [root],
        "shared_root_detected": received["duplicate"]["independence"] == "shared"
            and received["duplicate"]["shared"] == [root],
    }
    return {"experiment": "X09", "scope": "local-adapter", "protocol_sha256": PROTOCOL,
            "revisions": {repo or "clickbytes": pin for pin, repo in REPOS.items()},
            "readout_fields": len(expected), "result_sha256": expected["sha256"],
            "checks": checks, "outcome": "pass" if all(checks.values()) else "fail"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--save", action="store_true", help="Write a new result without overwriting one")
    args = parser.parse_args()
    result = run()
    print(json.dumps(result, indent=2))
    path = HERE / "result.json"
    if args.save:
        with path.open("x", encoding="utf-8", newline="\n") as out:
            json.dump(result, out, indent=2)
            out.write("\n")
    elif path.exists() and json.loads(path.read_bytes()) != result:
        raise SystemExit("Results differ from the saved run")
    raise SystemExit(0 if result["outcome"] == "pass" else 1)
