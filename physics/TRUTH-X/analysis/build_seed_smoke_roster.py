"""Build separated host-level development rosters from the frozen TRUTH seed.

This creates identity/reference fixtures only. It does not create observations,
photometry, coordinates, a representative population, or a blind benchmark.
"""

from __future__ import annotations

import hashlib
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SEED = Path(r"D:\Git\physics\TRUTH\sources\world-catalogue\seed.json")
SEED_MANIFEST = Path(r"D:\Git\physics\TRUTH\sources\world-catalogue\seed-manifest.json")
SOURCE_PROTOCOL = Path(r"D:\Git\physics\TRUTH\protocols\P-0022-world-seed.md")
OUTPUT_DIR = ROOT / "sources" / "crop"
PC_TO_LY = 3.2615637771674333
DISTANCE_BINS_LY = ((0.0, 10.0), (10.0, 25.0), (25.0, 50.0))


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    records = json.loads(SEED.read_text(encoding="utf-8"))
    groups: dict[str, list[dict]] = defaultdict(list)
    for record in records:
        if record.get("kind") == "exoplanet":
            groups[record["host"]].append(record)

    hosts = []
    for host, members in groups.items():
        distances = {float(member["distancePc"]) for member in members
                     if member.get("distancePc") is not None}
        if len(distances) != 1:
            raise ValueError(f"Expected one consistent system distance for host {host}")
        distance_pc = distances.pop()
        hosts.append({
            "host": host,
            "member_ids": sorted(member["id"] for member in members),
            "distance_pc": distance_pc,
            "distance_ly_approx": distance_pc * PC_TO_LY,
        })

    selected = []
    for lower, upper in DISTANCE_BINS_LY:
        candidates = sorted(
            (host for host in hosts if lower <= host["distance_ly_approx"] < upper),
            key=lambda host: (host["distance_ly_approx"], host["host"]),
        )
        if not candidates:
            continue
        for index in sorted({0, len(candidates) // 2, len(candidates) - 1}):
            selected.append({"bin_ly": [lower, upper], **candidates[index]})

    seed_hash = sha256(SEED)
    reference_targets = []
    observation_targets = []
    for entry in selected:
        token = hashlib.sha256((seed_hash + "\0" + entry["host"]).encode("utf-8")).hexdigest()[:16]
        target_id = f"crop-dev-{token}"
        reference_targets.append({
            "target_id": target_id,
            "host_name": entry["host"],
            "member_planet_ids": entry["member_ids"],
            "catalog_distance_pc": entry["distance_pc"],
            "catalog_distance_ly_approx": entry["distance_ly_approx"],
            "reference_kind": "catalog_estimate_without_uncertainty_in_seed_schema",
            "evidence_class": "catalog_reference",
        })
        observation_targets.append({
            "target_id": target_id,
            "scene_role": "geometry_smoke_test_only",
            "observation_data_available": False,
            "synthetic_scene_available": False,
        })

    manifest = {
        "manifest_id": "CROP-C01-seed-smoke-roster-001",
        "status": "derived_identity_fixture_not_blind_or_population_sample",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "source_seed_path": str(SEED),
        "source_seed_sha256": seed_hash,
        "generator_path": str(Path(__file__).resolve()),
        "generator_sha256": sha256(Path(__file__).resolve()),
        "source_seed_manifest_sha256": sha256(SEED_MANIFEST),
        "source_selection_protocol_path": str(SOURCE_PROTOCOL),
        "source_selection_protocol_sha256": sha256(SOURCE_PROTOCOL),
        "source_record_count": len(records),
        "unique_exoplanet_hosts": len(hosts),
        "selected_unique_hosts": len(selected),
        "selection_rule": "within <10, 10-25, and 25-50 ly bins, select nearest, median-index, and farthest unique host; deduplicate index collisions",
        "distance_conversion": f"catalog distance pc multiplied by {PC_TO_LY} ly/pc for approximate selection only",
        "limitations": [
            "Frozen seed has planet identities and host-level system distances, not a stellar observation catalog.",
            "The seed is nearest-ranked and reaches only about 49 ly; it cannot represent the 100-1000 ly range.",
            "Distances have no uncertainty field in the seed schema and remain catalog estimates, not instrument truth.",
            "No sky coordinates, photometry, spectra, stellar radii, epoch, or observation geometry are included.",
            "Opaque IDs are interface fixtures only; because the reference map is present in this workspace, this is not a blind benchmark.",
            "No real or synthetic observation data are produced by this builder.",
        ],
    }

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    observation_path = OUTPUT_DIR / "dev_observation_roster.json"
    reference_path = OUTPUT_DIR / "protected_dev_catalog_reference.json"
    manifest_path = OUTPUT_DIR / "dev_seed_roster_manifest.json"
    observation_path.write_text(
        json.dumps({
            "schema": "CROP-ObservationRoster-v0",
            "manifest_id": manifest["manifest_id"],
            "targets": observation_targets,
            "note": "Contains no source names, distances, or observations; not a blind benchmark by itself.",
        }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    reference_path.write_text(
        json.dumps({
            "schema": "CROP-ProtectedCatalogReference-v0",
            "manifest_id": manifest["manifest_id"],
            "targets": reference_targets,
            "access": "evaluation/reference only; never provide to blind estimator",
        }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    manifest["output_sha256"] = {
        "dev_observation_roster.json": sha256(observation_path),
        "protected_dev_catalog_reference.json": sha256(reference_path),
    }
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "manifest_id": manifest["manifest_id"],
        "source_seed_sha256": seed_hash,
        "unique_exoplanet_hosts": len(hosts),
        "selected_unique_hosts": len(selected),
        "outputs": [
            str(observation_path),
            str(reference_path),
            str(manifest_path),
        ],
        "limitations": manifest["limitations"],
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
