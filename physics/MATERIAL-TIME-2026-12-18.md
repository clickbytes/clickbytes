# MT-2026-12-18 — Material Time lab-wide handoff

The scientific records live in [SPECIAL-THEORY-OF-OBJECTIVITY, Material Time](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/main/docs/material-time.md). The [maintenance register](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/main/docs/material-time-maintenance.md) and [machine-readable receipt list](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/main/docs/material-time-register.json) identify every scoped downstream acknowledgement and its exact revision. [STO PR #21](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/21) was merged and read back.

## What is new

- Source screening: candidate NA62 charged-kaon lifetime fit, historical correction context, particle-data procurement via LHCb and DELPHI, nuclear and optical clocks, molecular OH− internal rotational lifetimes at different beam energies, macroscopic clock apparatus.
- Exploratory statistics: differential covariance and gain identifiability (40/40 synthetic checks); same-parent branching and mixed-state selection; truncated flight lengths in a toy collider sample (80 million generated events); deterministic kaon acceptance degeneracy. All four scripts regenerated identical JSON locally in the same environment. Remote CI did not run its test steps.
- Evidence disposition: no independently replicated deviation from SR, biological exception, new empirical universality bound or claim promotion. Raw collider data not acquired. Do not treat synthetic recovery or a selected thesis fit as a measurement of new physics.
- Distribution: 21 default-branch project documents updated via merged PR and exact file readback; eight downstream compendia have issue receipts verified open, pending canonical incorporation when relevant. The source STO and this lab index are separate owners. No changes to GERG or unrelated projects.

## Run the synchronization audit

The register stays in STO rather than being copied here. From this checkout, using Python and an already-authorized GitHub CLI:

```sh
python scripts/audit_material_time.py
python -m unittest discover -s scripts -p test_audit_material_time.py
```

The first command reads the current immutable evidence revision and compares file/tree SHAs in the evidence directory with the live branch, then checks each downstream document or issue for the checkpoint marker. It prints JSON. Exit 0: evidence directory unchanged and markers present (issue entries may remain pending); 1: change, missing marker, unavailable receipt or closed issue requiring review; 2: register/source audit unavailable. It does not check the scientific correctness of a local document, claim acceptance, build success, or issue incorporation merely from a marker. A changed evidence directory is a review signal; changes to unrelated files do not alone invalidate the checkpoint.

The second command tests mocked directory and receipt responses (five local unit tests passed before committing). Live CLI execution from this environment has not been validated; previous repository/issue readbacks used the GitHub connector. No scheduled workflow, token or automated writes are enabled. LINKZ and PULSE have scoped handoff design notes, not a deployed sync service.

## Maintaining the lab

When a new scientific result, correction, missing-data gate or independent reproduction changes the material-time evidence, the next maintainer must:
1. Update canonical source in its owning project, with versioned evidence, status, limitations and reproducibility details.
2. Run the audit, assess local implications for each scoped receiving project, update documents or canonical records via their own review/build paths, preserve negative history, and verify merged readback.
3. Publish a new checkpoint and receipt register, retaining prior history. Record an explicit no-impact or pending disposition if a project does not adopt the result; do not silently promote a finding.
4. Link this programme from the lab index and expose the review state in the proposed LINKZ/PULSE interface. Never copy private evidence into public repositories or change submodule pins without review.


## MT-2026-12-18-R2 / R3 — continued data audit and research decisions

The R1 statement about lack of event-level data describes its historical state; in R2/R3 real educational data and publication figure data were acquired and audited (not precision physics-selection samples). See [R2 audit](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time/hour-data-audit/readout.md), [bridge clocks](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/5f8afc7c515d2ef3d7b2aedd6cac7a596c4cea51/docs/material-time/hour-data-audit/bridge-clock-readout.md) and [R3 R13–R21](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/545dab93765a710af8dbdcfac20875a67e86f2d2/docs/material-time/hour-data-audit/geometry-extended-readout.md). [STO R3 register PR #27](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/27) merged and verified.

- Xe-124 reanalysis does not separate no dilation from SR at the reported precision. Th-229 stationary nuclear-clock data were reproduced in part (fluorescence estimator remains non-identical); neither is a biological test.
- LHCb 400: 175 educational files / 5,250 events; reconstructed geometry and momentum. Plain joint mass/time model ~619 fs, hypothetical logistic selection ~428 fs, reference ~410 fs. Selection effect is not a calibrated correction and velocity is not independent.
- R19 512 synthetic histograms: omitted logistic acceptance produces 100% nominal false rejection in the specified setting; correctly specified fit reduces it to ~5.5%, illustrating the need for nuisance and holdout checks. No new experimental anomaly established.
- Dual independent time-of-flight at modest boost, measured nuclear state and separately calibrated competing losses are the strongest next route. Evidence is descriptive and prospective, not claim promotion.
- R2 and R3 each have 21 verified merged receiving documents and 8 independently checked issue receipts. Canonical incorporation remains pending in the eight issue-tracked projects; GERG untouched. Remote CI/build is not asserted passed. No automatic routing service is deployed.

### Next acquisition gate (draft, not an experiment already performed)

P0 — **same-state heavy-ion lifetime versus directly measured speed.** Request or acquire two moderate-beta settings for the same isotope and internal state, ground-state controls at both settings, independently measured path length and dual-TOF timestamps, timing offset/drift covariance, event-origin and cause-of-exit flags, full efficiency/selection and censoring description. Obtain clock calibration before unblinding lifetime results. Fit SR k=1, no dilation k=0 and a freely fitted k in the rate model with a common rest lifetime; profile loss and acceptance nuisance parameters. Use the R21 sample-size design as idealized planning only. Require independent replication before claiming deviation.

P1 — **CERN geometry audit on analysis-grade data.** Request original event identifiers; PV/SV and covariance; all track momenta/mass hypotheses and calibration; PV association/feed-down flags; trigger and selection logic; acceptance versus decay time and momentum; sideband/control samples and exposure. Do not use reconstructed p/E as an independent velocity measurement. Freeze held-out split and nuisance variants before fitting. Publish raw-data provenance, not private records.

P2 — **cross-mechanism scale bridge.** Plan nuclear/electronic/molecular clock differential tests at matched speeds and environment. Predefine dimensionless ratios and thermal, pressure, field and acceleration controls; test stationary repeatability first. Biochemical ageing is a later endpoint with controlled environment and independently measured motion, not equivalent to a nuclear-clock readout. No proof of a biological exception.

P3 — **theory and simulation.** Maintain SR as tested baseline, use a covariant explicit alternative-rate model with null coupling; expose predicted directional/boost signature, dimensions, conservation assumptions and known constraints. Challenge it with synthetic negative controls before independent data. HARMONY/PRISM carry test cases; LINKZ/PULSE carry checkpoint receipts. Keep astrophysical observations, environmental material ageing and inference selection separate.

The register is the source of current receipt truth; this HQ note is a human-readable coordination summary. The next maintainer should run the read-only audit and reassess the scope when evidence changes.
