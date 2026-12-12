"""Pure access checks shared by selection and public report generators."""
import re


def _names(values):
    if not isinstance(values, (list, tuple, set, frozenset, dict)):
        raise ValueError("Expected repository names")
    seen = set()
    for name in values:
        if (not isinstance(name, str) or not re.fullmatch(r"[a-zA-Z0-9._-]+", name)
                or name in (".", "..") or name.casefold() in seen):
            raise ValueError("Invalid or duplicate repository name")
        seen.add(name.casefold())
    return seen


def restricted(scope):
    """Return canonical exclusion keys. Reject a missing or ambiguous policy."""
    if not isinstance(scope, dict) or not isinstance(scope.get("historical_when_unlisted"), list):
        raise ValueError("Expected historical_when_unlisted in public scope")
    blocked = _names(scope["historical_when_unlisted"])
    if not blocked:
        raise ValueError("Empty public exclusion policy")
    return blocked


def allowed(names, scope, public_only):
    """Keep the caller's spelling and universe, including non-catalog public projects."""
    if type(public_only) is not bool:
        raise ValueError("Expected boolean public_only")
    _names(names)
    blocked = restricted(scope)
    return {n for n in names if not public_only or n.casefold() not in blocked}
