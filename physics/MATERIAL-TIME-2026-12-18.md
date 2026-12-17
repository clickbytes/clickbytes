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
