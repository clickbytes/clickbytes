# Reproduction index

Run commands from the workspace root with Python, NumPy, and SciPy available. The crop and mode records below are CPU analyses. Where a command reruns a simulation, it replaces that run's generated JSON. Preserve prior evidence separately if comparing a new model revision.

| Study | Command | Primary artifact |
|---|---|---|
| Analytical curvature and flux | `rtk proxy python analysis/record_c02_run.py` | [C02 record](../results/crop/C02-analytical-run-001.json) |
| Pupil/image camera baseline | `rtk proxy python analysis/record_c03_run.py` | [Point and disk record](../results/crop/C03-point-source-run-001.json) |
| ROI sampling and parity | `rtk proxy python analysis/crop_center_parity.py` | [Parity record](../results/crop/C04-pixel-parity-run-001.json) |
| Fit-based coverage | `rtk proxy python analysis/crop_fitted_coverage.py` | [Coverage record](../results/crop/C04-fitted-coverage-001.json) |
| Matched-lattice crop and defocus | `rtk proxy python analysis/crop_paired_nested_recovery.py` | [Paired recovery record](../results/crop/C04-paired-nested-recovery-001.json) |
| Hidden pupil mismatch | `rtk proxy python analysis/crop_obstruction_mismatch.py` | [Obstruction record](../results/crop/C04-obstruction-mismatch-coverage-001.json) |
| Clear-calibrated mismatch diagnostic | `rtk proxy python analysis/crop_obstruction_deviance.py` | [Deviance record](../results/crop/C04-obstruction-deviance-001.json) |
| Same-count calibrated annular refit | `rtk proxy python analysis/crop_obstruction_paired_estimator.py` | [Paired pupil record](../results/crop/C04-obstruction-paired-estimator-001.json) |
| Point-source diversity sweep | `rtk proxy python analysis/crop_diversity_scan.py` | [Diversity record](../results/crop/C04-diversity-scan-001.json) |
| Resolved-band diversity sweep | `rtk proxy python analysis/crop_disk_diversity_optimization.py` | [Resolved-band diversity record](../results/crop/C04-disk-diversity-optimization-001.json) |
| Broadband wide reference | `rtk proxy python analysis/crop_band_phase_diversity.py` | [Band record](../results/crop/C04-band-phase-diversity-run-001.json) |
| Independent direct broadband reference | `rtk proxy python analysis/crop_roi_spectral_reference.py` | [Direct reference](../results/crop/C04-direct-roi-spectral-reference-001.json) |
| Read cadence and independent read noise | `rtk proxy python analysis/crop_read_noise_bound.py` | [Read-noise control](../results/crop/C04-read-noise-bound-001.json) |
| Fine readout and ideal pre-read binning | `rtk proxy python analysis/crop_binning_control.py` | [Binning control](../results/crop/C04-binning-control-001.json) |
| Mode pointing and brightness nuisance | `rtk proxy python analysis/crop_c03_two_mode_nuisance.py` | [Mode nuisance record](../results/crop/C03-two-mode-nuisance-001.json) |
| Equal-budget hybrid | `rtk proxy python analysis/crop_c03_hybrid_identifiability.py` | [Hybrid record](../results/crop/C03-hybrid-identifiability-001.json) |
| Telemetry gate with balanced camera | `rtk proxy python analysis/crop_c03_telemetry_gated_hybrid.py` | [Telemetry record](../results/crop/C03-telemetry-hybrid-001.json) |
| Relative astrometry rank | `rtk proxy python analysis/crop_astrometry_reference.py` | [Astrometry record](../results/crop/astrometry-rank-control-001.json) |

Use `rtk proxy python analysis/crop_audit_artifacts.py` to match script hashes and the dependency hashes declared by recognized records. Older recorder formats have their separate input manifests. Read the model field and the [findings](../FINDING.MD) before quoting metrics. Evidence from a single ideal simulation may support a numerical check without establishing practical coverage, robustness, or instrument feasibility.
