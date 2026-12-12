"""Read the findings/1 envelope without importing project tools."""

SCHEMA = "clickbytes-findings/1"
KEYS = ("schema", "title", "repository", "version", "state", "released",
        "hypothesis", "counts", "claims", "overturned", "last_iteration", "open_questions")


def require(ok):
    if not ok:
        raise ValueError("invalid findings/1 export")


def identifier(value):
    require(isinstance(value, str) and value.strip())


def validate_export(doc):
    """Return the original document, preserving extensions. Errors omit payload data."""
    require(isinstance(doc, dict) and doc.keys() >= set(KEYS) and doc["schema"] == SCHEMA)
    for key in ("title", "repository"):
        require(isinstance(doc[key], str))
    for key in ("version", "hypothesis", "state"):
        require(doc[key] is None or isinstance(doc[key], str))
    release = doc["released"]
    if release is not None:
        require(isinstance(release, dict))
        for key in ("version", "date"):
            require(isinstance(release.get(key), str))
    iteration = doc["last_iteration"]
    if iteration is not None:
        require(isinstance(iteration, dict))
        identifier(iteration.get("id"))
    counts = doc["counts"]
    require(isinstance(counts, dict))
    for key in ("claims", "changes"):
        if key in counts:
            require(isinstance(counts[key], dict))
            for n in counts[key].values():
                require(type(n) is int and n >= 0)
    for key in ("questions_open", "questions", "decisions_in_force", "iterations_closed", "sources"):
        if key in counts:
            require(type(counts[key]) is int and counts[key] >= 0)
    for key in ("claims", "open_questions", "overturned"):
        require(isinstance(doc[key], list))
    for item in doc["overturned"]:
        identifier(item)
    for key in ("claims", "open_questions"):
        for record in doc[key]:
            require(isinstance(record, dict))
            identifier(record.get("id"))
            for name in ("title", "path", "status", "statement", "novelty", "type",
                         "statement_check", "introduced") if key == "claims" else ("title",):
                if name in record:
                    require(isinstance(record[name], str))
            if key == "open_questions" and "needs" in record:
                require(isinstance(record["needs"], list))
                for item in record["needs"]:
                    identifier(item)
    return doc
