"""Blind Python readout from a JSON stream."""
import json
import sys


def decode(frame):
    tube = frame["tube"]
    return {
        "id": tube["id"],
        "cell": tube["origin"]["cell"],
        "record": tube["origin"]["record"],
        "revision": tube["origin"]["revision"],
        "title": tube["payload"]["statement"],
        "assumes": tube["scope"]["assumptions"],
        "test": tube["payload"]["artifact_refs"],
        "evidence": tube["evidence"],
        "roots": tube["lineage"]["known_roots"] if tube["lineage"]["complete"] else None,
        "status": frame["epistemic"],
    }


print(json.dumps([decode(frame) for frame in json.load(sys.stdin)]))
