"""Offline provenance for model and evidence records from trusted repositories."""

import json
import os
from pathlib import Path
import subprocess

from jsonschema import Draft202012Validator


def valid_shape(kind, record):
    if kind not in ("model", "evidence"):
        return False
    path = Path(__file__).resolve().parents[1] / "contracts" / (kind + ".schema.json")
    schema = json.loads(path.read_text(encoding="utf-8"))
    return Draft202012Validator(schema).is_valid(record)


def _git(repo, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="file", GIT_TERMINAL_PROMPT="0")
    return subprocess.run(["git", "--no-optional-locks", "--no-replace-objects",
                           "--literal-pathspecs", "-C", str(repo), *args],
                          capture_output=True, env=env)


def verify(kind, record, catalog, manifest=None):
    """Compare with independent complete records keyed by id. Never fetch missing data."""
    if not valid_shape(kind, record):
        return "malformed"
    source = record["source"]
    path = source.get("path")
    if path is not None and (any(c in path for c in ("\\", ":", "\0")) or
                             any(part in ("", ".", "..") for part in path.split("/"))):
        return "malformed"
    repo = catalog.get(source["repository"])
    if repo is None:
        return "unknown-provider"
    repo = Path(repo).resolve()
    if not (repo / ".git").exists():
        return "unavailable"
    revision = source["revision"]
    commit = _git(repo, "cat-file", "-t", revision)
    if commit.returncode or commit.stdout.strip() != b"commit":
        return "missing-commit"
    if path is not None:
        tree = _git(repo, "ls-tree", "-z", revision, "--", path)
        mode, sep, name = tree.stdout.partition(b"\t")
        if (tree.returncode or not sep or name != path.encode() + b"\0" or
                not mode.startswith((b"100644 blob ", b"100755 blob "))):
            return "missing-path"
        blob = _git(repo, "cat-file", "-e", mode.split()[-1].decode("ascii"))
        if blob.returncode:
            return "missing-blob"
    expected = manifest.get(record["id"]) if manifest else None
    if expected is None:
        return "unverified"
    if record != expected:
        return "mismatch"
    return "verified"


def evidence_roots(records):
    """Combine declared measurement identities across already verified readers."""
    return frozenset(root for record in records for root in record["independent_roots"])
