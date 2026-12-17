"""Read-only Material Time checkpoint audit. Requires Python 3.9+ and gh."""
import base64
import json
import subprocess
import sys
from urllib.parse import quote

REGISTER = (
    "repos/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/"
    "contents/docs/material-time-register.json?ref=main"
)


def gh_json(endpoint):
    result = subprocess.run(
        ["gh", "api", "--method", "GET", endpoint],
        check=True, capture_output=True, text=True, timeout=60,
    )
    return json.loads(result.stdout)


def content_url(repo, path, ref):
    return f"repos/{repo}/contents/{quote(path, safe='/')}?ref={quote(ref, safe='')}"


def read_text(payload):
    if payload.get("encoding") != "base64":
        raise ValueError("Expected base64 GitHub file content")
    return base64.b64decode(payload["content"]).decode("utf-8")


def tree_signature(entries):
    if not isinstance(entries, list):
        raise ValueError("Expected a GitHub directory listing")
    return sorted((entry["name"], entry["type"], entry["sha"]) for entry in entries)


def audit(manifest, get_json=gh_json):
    """Return descriptive states, not scientific validation or write operations."""
    if manifest["schema_version"] != 1:
        raise ValueError("Unsupported register schema")
    marker = manifest["checkpoint"]
    source = manifest["source"]
    old = tree_signature(get_json(content_url(
        source["repo"], source["evidence_path"], source["revision"]
    )))
    current = tree_signature(get_json(content_url(
        source["repo"], source["evidence_path"], source["branch"]
    )))
    rows = []
    for receipt in manifest["receipts"]:
        repo = receipt["repo"]
        mode = receipt["mode"]
        try:
            if mode == "merged-document":
                body = read_text(get_json(content_url(
                    repo, receipt["path"], receipt["branch"]
                )))
                state = "marker-present" if marker in body else "missing-marker"
            elif mode == "issue-receipt":
                payload = get_json(f"repos/{repo}/issues/{receipt['issue']}")
                if marker not in (payload.get("body") or ""):
                    state = "missing-marker"
                else:
                    state = ("pending-formal-incorporation" if payload.get("state") == "open"
                             else "closed-issue-review-disposition")
            else:
                state = "unknown-receipt-mode"
        except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
            state = "unavailable:" + type(exc).__name__
        rows.append({"repo": repo, "mode": mode, "state": state})
    return {"checkpoint": marker, "source_changed": old != current, "receipts": rows}


def main():
    try:
        manifest = json.loads(read_text(gh_json(REGISTER)))
        result = audit(manifest)
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        print(f"Audit unavailable: {type(exc).__name__}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    clean = {"marker-present", "pending-formal-incorporation"}
    if result["source_changed"] or any(row["state"] not in clean for row in result["receipts"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
