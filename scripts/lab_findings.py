"""Compare cached research metadata with a coordinator revision."""
import re
from typing import NamedTuple


class Revision(NamedTuple):
    state: str
    observed: str | None
    expected: str | None


def _sha(value):
    if isinstance(value, str) and re.fullmatch("[0-9a-fA-F]{40}", value) and value != "0" * 40:
        return value.lower()
    return None


def compare_revision(meta, pin):
    expected = _sha(pin)
    if not isinstance(meta, dict) or not meta:
        return Revision("no-data", None, expected)
    if "read_sha" not in meta:
        return Revision("legacy", None, expected)
    observed = _sha(meta["read_sha"])
    if not observed:
        return Revision("unread", None, expected)
    if not expected:
        return Revision("unpinned", observed, None)
    return Revision("match" if observed == expected else "mismatch", observed, expected)
