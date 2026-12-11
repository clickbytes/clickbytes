# TRUTH-X · Focus Center research workspace

This workspace develops a small precision readout inside a wider acquisition and reference field. It contains CPU simulations and analytical requirements, not a validated instrument.

- [Findings](FINDING.MD) summarizes which crop and readout claims are supported and where their assumptions fail.
- [Adaptive work graph](MASTER-PLAN-HOUR-02.md) tracks the experiments and the decisions they feed.
- [Review handoff](iterations/CROP-REVIEW-HANDOFF.md) links the numerical evidence and records publication status.
- [Draft bench protocol](protocols/CROP-BENCH-PILOT-DRAFT.md) proposes matched comparisons between phase diversity, fixed-mode readout, and a hybrid branch.
- [Geometric range comparator](decisions/CROP-RANGE-COMPARATOR.md) keeps angular parallax distinct from the filled-aperture curvature model.

Run `rtk proxy python analysis/crop_audit_artifacts.py` from this directory to check recorded source hashes. A current hash establishes artifact identity, not acceptance of model assumptions or independent reproduction. Active runs may temporarily have stale outputs. The reviewed telemetry result uses the corrected balanced-camera comparison and is a negative result for the tested mode-only switch.

The pilot does not close any of the 16 program gates. It does not assert an instrument range. Use the main workplan for the broader project, including what remains outside this workspace.
