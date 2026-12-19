# MIDDLEGROUND — 30-minute research iteration, 2026-12-19

Local coordination record. [Execution plan](MIDDLEGROUND_GRAPH_PLAN.md) · [Machine-readable DAG](MIDDLEGROUND_GRAPH.json). Campaign began 10:49:29 UTC. Findings live in originating repositories; the links below are local workspace paths. No upstream claim/release status changes.

## MG00 source audit

The 13 cloned repository branch heads were compared with the authorized GitHub API and all matched the remote branch at audit time. Revisions are recorded in the JSON plan. STO `f958ecc3`, time-matters `8042e316`, coordinator `c96ad181` are primary work inputs. The central catalog pins are older (STO `c9946cb3`, time-matters `d5a13735`), hence source checkpoints take precedence for this campaign. Submodules are uninitialized, including cyclic references; no dependency pin was updated. Equipment observed: 16 logical CPUs, ~30 GiB RAM, `nvidia-smi` unavailable. Most compute used one BLAS thread per worker.

Remote Actions reports at exact heads: clickbytes 3 failed, STO 2 failed, time-matters 2 failed, HARMONY 1 failed, SEED-G 3 failed, AVED 2 failed, mass-confusion 3 failed, time-matters-paradox-studies 3 failed. The API found no runs at the checked head for objectivity, SIRA, SEED, PRISM and dessert. STO proof job and Time Matters pytest job had empty step lists, so a failed workflow conclusion does not identify a scientific test failure. [STO proofs run](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/actions/runs/50323129297) · [time-matters tests run](https://github.com/clickbytes/time-matters/actions/runs/50193167534). Local complete STO suite passed 212 tests, 2 skipped for missing external data; focused time-matters suite passed 39. The latter is not the full native release gate. No CI conclusions altered.

## Evidence and gate decisions

| Node / packet | Outcome | Scope and next action |
|---|---|---|
| MG01 | REPRODUCED | 14 archived results, 0/120 geometry gates unchanged. Two sparse low-eigenvalue multiplets were incomplete; dense independent checks recover correct gaps. Use complete projector checks before interpreting mode weights. |
| MG02 | REPRODUCED / CONDITIONAL | Clock/order no-go, conformal density and path ambiguity, analytic strip and multiband constraints under declared assumptions. D1-077 remains OPEN. |
| MG03 | Partial literature review | Primary source review covers graphity, regular graph counting, RK, causal growth/interference, velocity RG and hyperfinite graphs. Other literature topics remain queued. |
| MG04–05 | COMPUTED | Exact graph/qubit non-RK and RK control on n=4,6,8; 144 spectral solves; graph-only extension n=8–14 through 509 classes at largest size. Different occupation, no established extended geometry. |
| MG06 entropy | DERIVED / CONDITIONAL | Finite-temperature concentration on hyperfinite geometry suppressed in full fixed-degree ensemble even with coherent terms. High-entropy unitary preparation has an entropy budget constraint; finite reservoirs/conditional filtering quantified. Both independently reviewed. |
| MG06 alternatives | COMPUTED | Fixed-family fermion screen failed 84/120; low-temperature family reversal near β≈6.51. Signed and driven rules fail convincing extendedness, sign-sector counterexample preserved. Real-time initial-coherence controls distinguish same-diagonal states without providing a continuum law. |
| MG06 causal growth | DERIVED / COMPUTED | All four tested CSG families fail combined held-out geometry. For fixed Gaussian couplings, invariant chain-fraction limit q^{r(r−1)/2} excludes simultaneous 1+1 pair/triple limits for every γ>0. Independent proof audit passed. |
| MG06 grammar | DERIVED / COMPUTED | Restricted bounded-degree local growth avoids full-state-space assumption; synchronous scaling fails under uniform asynchronous updates. Exact schedule bounds independently reviewed. Preliminary persistent asynchronous spectral plateau requires held-out transport/trap/mode checks. |
| MG10 calibration | DERIVED / COMPUTED | Finite conformal-field identifiability needs segmented path traces and absolute calibration. Exact rank and nonlinear invariance controls passed; physical acquisition gate remains blocked. |
| MG07–09 | BLOCKED | No reviewed emergent extended geometry or calibrated physical clock to support physical scale, common cones or Lorentz derivation. |

## Source records

- STO canonical index: `SPECIAL-THEORY-OF-OBJECTIVITY/docs/material-time.md` relative to the workspace root; actual source evidence is contained in `docs/material-time/` of STO.
- Reproduction `mg-reproduction-2026-12-19.md`, literature `mg-literature-2026-12-19.md`.
- Exact methods `coherent-selection-readout.md`, `coherent-size-readout.md`, `coherent-evolution-readout.md`, `decomposition-profile-readout.md`, `signed-coherent-readout.md`, `driven-geometry-readout.md`.
- Mathematical `hyperfinite-entropy-bound.md`, `relational-state-entropy-bound.md`, `causal-csg-logarithmic-limit.md`, `relational-growth-grammar-bounds.md`.
- Matter and alternatives `fermion-geometry-readout.md`, `fermion-thermodynamic-readout.md`, `causal-csg-readout.md`, `relational-growth-grammar-readout.md`, `clock-volume-tomography-readout.md`.
- Time Matters `reviews/middleground-mg02-2026-12-19.md` and the deferred multiband review.

**Decision:** retain graph entropy and information budget as independent necessary controls. Restricted graph growth is the active candidate for further geometry discrimination. To advance MG06, jointly test spectral and Hausdorff/volume scaling, diameter, mode localization and conductance across larger independent sizes and matched trap controls, then investigate actual multiple field sectors. No universal mechanism has been found.

## Larger held-out restricted growth

The new stochastic trace screen reaches 37,326 vertices. Two validated asynchronous D histories exhibit 9.125-octave spectral plateaux (median d_s≈1.37–1.40); two T trap histories exhibit 7.25 octaves (median d_s≈1.49). See the source report for gated branches (18 measured rows and 6 gated rows overall). Numerical truncation and bridges remain limitations. The independent conditional transport packet uses an explicitly supplied normalized Laplacian harmonic wave operator. Path z proxy≈1.023 (exact-distance fit 1.00052), sync D≈1.065, async D≈1.521±.044 SE, sync T≈1.771, async T≈2.107±.055 SE across three trajectories. These finite-size fits distinguish geometry and transport assumptions, not physical Lorentz violation. The spectral gate and common-cone gate remain OPEN. Further work should compare generalized dimension, continuum localization and actual multi-sector dynamics using held-out sizes, with a physically motivated graph grammar and initial-state preparation.

Final higher-order 256/512 and 512/1024 same-history quadrature checks preserve earlier windows and extend D to 11.125 and 12.5 octaves, T to 10.375 each; no independent history count inflation. The source diagnostic figure is saved locally as `SPECIAL-THEORY-OF-OBJECTIVITY/docs/material-time/mg-iteration-diagnostics.png` pending any later publication. The larger transport screen is conditional on a supplied operator; it remains a negative control for the proposed common mechanism.

Final STO native suite after new local documents: 212 passed, 2 skipped. An intermediate link check failed when a worker's report was still being written; after that report arrived the full rerun passed. Time Matters full additional exploratory test attempt reproduced an existing calibration-transfer artifact mismatch (`test_transfer_and_discovery_control`, seed 30 size 70 versus saved 68, plus three dependent numeric fields). An isolated rerun reproduced the mismatch. Aggregate held-out outcomes still agree (100 eligible, 67 wins, zero ties, win interval .568827–.760801), but the native artifact assertion fails. The broader suite was interrupted after approximately 106 seconds, beyond 44% of collected tests, within the campaign time budget. No native inputs or tests were changed. Focused 39 previously passed tests remain their scoped result; the full run is incomplete and not passed.

[Approved documentation handoff](MIDDLEGROUND_DOCUMENTATION_HANDOFF_2026-12-19.md) records receiving repositories and scoped updates.
