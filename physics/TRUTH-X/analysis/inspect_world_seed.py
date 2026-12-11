"""Summarize frozen TRUTH world-seed identities by host without modifying source data."""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path

PC_TO_LY = 3.2615637771674333


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("seed", type=Path, help="Path to frozen world-catalogue seed.json")
    args = parser.parse_args()
    records = json.loads(args.seed.read_text(encoding="utf-8"))
    hosts: dict[str, list[dict]] = defaultdict(list)
    for record in records:
        hosts[record["host"]].append(record)

    host_records = []
    for host, members in sorted(hosts.items()):
        distances = sorted({item["distancePc"] for item in members if item["distancePc"] is not None})
        host_records.append({
            "host": host,
            "member_count": len(members),
            "member_ids": [item["id"] for item in members],
            "distance_pc_values": distances,
            "kinds": sorted({item["kind"] for item in members}),
        })

    exoplanet_hosts = []
    for group in host_records:
        if "exoplanet" not in group["kinds"] or not group["distance_pc_values"]:
            continue
        if len(group["distance_pc_values"]) != 1:
            raise ValueError(f"Host has inconsistent system distances: {group['host']}")
        distance_pc = group["distance_pc_values"][0]
        exoplanet_hosts.append({**group, "distance_ly_approx": distance_pc * PC_TO_LY})

    bins = ((0.0, 10.0), (10.0, 25.0), (25.0, 50.0))
    selected = []
    for low, high in bins:
        eligible = [host for host in exoplanet_hosts
                    if low <= host["distance_ly_approx"] < high]
        eligible.sort(key=lambda host: (host["distance_ly_approx"], host["host"]))
        if eligible:
            indices = sorted({0, len(eligible) // 2, len(eligible) - 1})
            for index in indices:
                selected.append({"bin_ly": [low, high], **eligible[index]})

    planet_records = [item for item in records if item["kind"] == "exoplanet"]
    output = {
        "source_file": str(args.seed.resolve()),
        "source_sha256": sha256(args.seed),
        "record_count": len(records),
        "unique_host_count": len(hosts),
        "exoplanet_record_count": len(planet_records),
        "multi_planet_host_count": sum(len(v) > 1 for v in hosts.values()),
        "unique_exoplanet_host_count": len(exoplanet_hosts),
        "exoplanet_host_distance_range_ly": [
            min(item["distance_ly_approx"] for item in exoplanet_hosts),
            max(item["distance_ly_approx"] for item in exoplanet_hosts),
        ],
        "development_host_selection_rule": "within <10, 10-25, and 25-50 ly bins, select nearest, median-index, and farthest unique host; deduplicate index collisions",
        "selected_geometry_smoke_hosts": selected,
        "host_records": host_records,
        "limitations": [
            "Seed records are planets grouped by host, not a stellar catalog.",
            "Seed system distances have no uncertainty field in this schema.",
            "The seed is nearest-ranked and is not representative of the 10-1000 ly population.",
            "No sky coordinates, stellar photometry, spectra, radii, or observation epochs are supplied here.",
        ],
    }
    print(json.dumps(output, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
