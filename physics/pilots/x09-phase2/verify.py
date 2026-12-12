"""Reproduce the two LINKZ arms in disposable directories."""
import argparse
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile

from jsonschema import Draft202012Validator

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FROZEN = {
    "fixture.json": "2cda6404a25f8ae232eadeb007218d4858d55b06a866ca10c649fd3a248a6217",
    "PROTOCOL.md": "74094d5eda4efd54f552160dc8c98c0f476325ebfbcde09a6d2a725ac00606dc",
}


def blob(repo, pin, path):
    return subprocess.check_output(["git", "-C", str(ROOT / repo), "show", f"{pin}:{path}"])


def process(folder, cmd, data):
    return json.loads(subprocess.check_output(cmd, cwd=folder, input=json.dumps(data).encode()))


def sender(folder, fixture):
    pin = fixture["matter"]
    parser = folder / "records.py"
    parser.write_bytes(blob("lab/research-boilerplate", fixture["boilerplate"], "tools/records.py"))
    parse = runpy.run_path(str(parser))["parse"]
    digest = sha256(blob("computation/MATTER", pin, fixture["result"])).hexdigest()
    if digest != fixture["sha256"]:
        raise ValueError("Result has changed")
    rows = []
    for key, title, test in fixture["records"]:
        item, _ = parse(blob("computation/MATTER", pin, f"claims/{key}.md").decode())
        if (item["id"], item["title"], item["assumes"], item["evidence"], item["status"]) != (
                key, title, fixture["assumptions"], [test], "checked"):
            raise ValueError(f"{key} input does not match the frozen fixture")
        filename, function = test.split("::")
        if "def " + function + "(" not in blob("computation/MATTER", pin, filename).decode():
            raise ValueError(f"{test} missing")
        rows.append(dict(item, digest=digest, commit=pin))
    (folder / "engine.cjs").write_bytes(blob("lab/LINKZ", fixture["linkz"], "prototype/engine.js"))
    shutil.copyfile(HERE / "deliver.cjs", folder / "deliver.cjs")
    return process(folder, ["node", "deliver.cjs"], rows)


def mutations(frame):
    one, two, three = (deepcopy(frame) for _ in range(3))
    one["tube"]["scope"]["assumptions"].pop()
    two["tube"]["origin"]["revision"] = "0" * 40
    three["tube"]["lineage"]["known_roots"] = ["sha256:" + "0" * 64]
    return [one, two, three]


def run():
    for name, digest in FROZEN.items():
        if sha256((HERE / name).read_text(encoding="utf-8").encode()).hexdigest() != digest:
            raise ValueError(f"Changed input {name}")
    fixture = json.loads((HERE / "fixture.json").read_bytes())
    address = "sha256:" + fixture["sha256"]
    expected = [dict(id="MATTER/" + key, record=key, revision=fixture["matter"],
                     cell="MATTER", title=title, assumes=fixture["assumptions"],
                     test=[test], roots=[address], evidence=[address], status="checked")
                for key, title, test in fixture["records"]]
    validator = Draft202012Validator(json.loads(blob(
        "lab/LINKZ", fixture["linkz"], "spec/v2/tube.schema.json")))
    with tempfile.TemporaryDirectory() as tmp:
        arms = sender(Path(tmp), fixture)
    report = {"frozen": FROZEN, "records": len(expected), "arms": {}}
    for name, results in arms.items():
        frames = [r["frame"] for r in results]
        controls = [m for f in frames for m in mutations(f)] if name == "mapped" else []
        for frame in frames + controls:
            validator.validate(frame["tube"])
        targets = {f["record"]: sorted(r["targets"]) for f, r in zip(expected, results, strict=True)}
        ids = {frame["tube"]["id"] for frame in frames}
        roots = {v for f in frames for v in f["tube"]["lineage"]["known_roots"]}
        passed = (len(ids) == len(expected) and roots == {address}
                  and all({"LAMB", "MOSAIC"}.issubset(ts) for ts in targets.values()))
        receivers = {}
        for filename, executable in [("receiver.py", sys.executable), ("receiver.cjs", "node")]:
            with tempfile.TemporaryDirectory() as tmp:
                shutil.copyfile(HERE / filename, Path(tmp) / filename)
                data = process(tmp, [executable, filename], frames + controls)
            mismatch = {d["record"]: [k for k in d if received.get(k) != d[k]]
                        for d, received in zip(expected, data[:len(frames)], strict=True)}
            rejected = [item != expected[i // 3] for i, item in enumerate(data[len(frames):])]
            passed &= not any(mismatch.values()) and len(rejected) == len(controls) and all(rejected)
            receivers[filename] = {"mismatch": mismatch, "controls_detected": sum(rejected),
                                   "controls_total": len(controls)}
        report["arms"][name] = {"receipts": targets, "unique_ids": len(ids),
                                "distinct_roots": len(roots), "receivers": receivers,
                                "outcome": "pass" if passed else "fail"}
    return report


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--save", action="store_true", help="Write the first, immutable observation")
    output = HERE / "result.json"
    args = cli.parse_args()
    result = run()
    print(json.dumps(result, indent=2))
    if args.save:
        with output.open("x", encoding="utf-8", newline="\n") as dest:
            json.dump(result, dest, indent=2)
            dest.write("\n")
    elif result != json.loads(output.read_bytes()):
        raise SystemExit("Replay differs from archived result")
