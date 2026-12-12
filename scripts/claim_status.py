"""Convert only identical local and knowledge/1 labels. Keep decisions local."""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Conversion:
    original: str
    exported: Optional[str]
    reason: str


_EQUIVALENT = ("derived", "refuted", "withdrawn")
_REFUSED = {
    "assumed": "An assumption does not establish evidence.",
    "reported": "A report alone does not establish support.",
    "checked": "A local check does not establish support.",
    "reproduced": "Reproduction alone does not establish support.",
    "computed": "A calculation alone does not establish support.",
    "open": "An open claim need not be a proposal.",
}


def convert(status):
    if status in _EQUIVALENT:
        return Conversion(status, status, "Same label in knowledge/1.")
    if isinstance(status, str) and status in _REFUSED:
        return Conversion(status, None, _REFUSED[status])
    raise ValueError("unknown local claim status")


def restore(exported):
    if exported not in _EQUIVALENT:
        raise ValueError("no unambiguous local status")
    return exported
