#!/usr/bin/env python3
"""Find candidate overlap among registered research questions and project scopes."""

import json
import math
import re
import argparse
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

from lab_scope import restricted

ROOT = Path(__file__).resolve().parent.parent
STOP_WORDS = set("""
a an and are as at be been being by can could did do does for from had has have how i in into is it its
may might of on or our should than that the their them then there these this those to under was were what
when where which while who will with would you your a an ale albo czy dla do i jak jest na od oraz po sie
to w we z za ze nad pod przez oraz
""".split())
GENERIC_WORDS = {"question", "research", "study", "project", "model", "data", "result", "system"}


def tokenize(text):
    words = re.findall(r"[a-z]{3,}", text.lower())
    return [word for word in words if word not in STOP_WORDS and word not in GENERIC_WORDS]


def load_records(project_filter=None):
    blocked = restricted(json.loads((ROOT / "registry/public-scope.json").read_bytes()))
    responsibilities = json.loads((ROOT / "registry" / "responsibilities.json").read_text(encoding="utf-8"))["responsibilities"]
    if project_filter is not None:
        responsibilities = [item for item in responsibilities if item["repository"] in project_filter]
    records = []
    coverage = set()
    for path in sorted((ROOT / "findings").glob("*.json")):
        repository = path.stem
        if repository.casefold() in blocked or (project_filter is not None and repository not in project_filter):
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        coverage.add(repository)
        for question in data.get("open_questions") or []:
            title = question.get("title", "").strip()
            normalized = " ".join(tokenize(title))
            if title and normalized != "hypothesis stated observation refute":
                records.append({"repository": repository, "id": question.get("id", ""), "kind": "open-question", "text": title})
    for item in responsibilities:
        if item["repository"] not in coverage:
            records.append({"repository": item["repository"], "id": "scope", "kind": "responsibility", "text": item["responsibility"]})
    return records


def similarities(records, threshold):
    token_lists = [Counter(tokenize(record["text"])) for record in records]
    document_frequency = Counter()
    for tokens in token_lists:
        document_frequency.update(tokens.keys())
    vectors = []
    for tokens in token_lists:
        weighted = {word: count * (math.log((1 + len(records)) / (1 + document_frequency[word])) + 1) for word, count in tokens.items()}
        magnitude = math.sqrt(sum(weight * weight for weight in weighted.values()))
        vectors.append({word: weight / magnitude for word, weight in weighted.items()} if magnitude else {})

    by_word = defaultdict(list)
    for index, vector in enumerate(vectors):
        for word in vector:
            by_word[word].append(index)
    candidate_pairs = set()
    for indices in by_word.values():
        candidate_pairs.update(combinations(indices, 2))

    matches = []
    for left, right in candidate_pairs:
        if records[left]["repository"] == records[right]["repository"]:
            continue
        small, large = (vectors[left], vectors[right]) if len(vectors[left]) < len(vectors[right]) else (vectors[right], vectors[left])
        score = sum(weight * large.get(word, 0) for word, weight in small.items())
        if score >= threshold:
            matches.append({"similarity": round(score, 4), "left": records[left], "right": records[right]})
    return sorted(matches, key=lambda match: (-match["similarity"], match["left"]["repository"], match["right"]["repository"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--domain", help="limit the scan to a registered domain, such as physics")
    args = parser.parse_args()
    project_filter = None
    if args.domain:
        domains = json.loads((ROOT / "domains.json").read_text(encoding="utf-8"))["domains"]
        selected = next((domain for domain in domains if domain["id"] == args.domain), None)
        if selected is None:
            parser.error(f"unknown domain: {args.domain}")
        project_filter = {repository["name"] for repository in selected["repos"]}
    records = load_records(project_filter)
    matches = similarities(records, threshold=0.42)
    report = {
        "method": "TF-IDF cosine similarity over normalized English question and responsibility text; generic template questions are excluded",
        "threshold": 0.42,
        "records_compared": len(records),
        "interpretation": "Candidates for human review. Similarity does not establish duplicate research or shared evidence.",
        "candidates": matches,
    }
    suffix = f"-{args.domain}" if args.domain else ""
    output = ROOT / "audits" / "redundancy" / f"overlap-report{suffix}.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# Candidate research overlap", "", report["interpretation"], "", f"Compared {len(records)} question or responsibility records. Threshold {report['threshold']:.2f}.", ""]
    if matches:
        lines += ["| Similarity | First record | Second record |", "| ---: | --- | --- |"]
        for match in matches:
            left, right = match["left"], match["right"]
            lines.append(f"| {match['similarity']:.3f} | {left['repository']} ({left['id']}): {left['text']} | {right['repository']} ({right['id']}): {right['text']} |")
    else:
        lines.append("No candidates exceed the threshold.")
    lines.append("")
    (output.parent / f"overlap-report{suffix}.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"compared {len(records)} records and found {len(matches)} candidate overlaps")


if __name__ == "__main__":
    main()
