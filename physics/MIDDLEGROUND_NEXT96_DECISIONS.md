# Which changes in a growing graph can we predict?

20 December 2026 · Research decisions after NEXT-96 · [Previous handoff](MIDDLEGROUND_NEXT96_HANDOFF.md) · [Agent assignments and dependencies](MIDDLEGROUND_NEXT96_DECISIONS.json)

**Start with a prediction for each history.** A larger gap means faster decay of the slowest nonconstant heat mode. A long link can speed that mode up on average while slowing it down in a particular graph. The highest-value experiment is to predict such cases before seeing the outcome. The separate universality test asks whether different rules agree on dimensions and entire curves.

The published A4r2 study found a geometric mean far/short gap ratio of 1.59423 at g6. Its slowest relaxation time is about 37.3% shorter. The strict sequence short < middle < far occurred in 95/128 paired histories at each size. Matching identities gives 90 ordered at both sizes, five losing order, five gaining it and 28 unordered at both. The switch fraction was 7.81% (pointwise exact 95% interval 3.81–13.90%). Only five g6 histories had far below short. A classifier that always predicts a favorable sign misses all five. [Original contrasts](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/runs/NEXT-96/hour1/A/A4r2/RESULTS.md) · [Paired size reanalysis and replay](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/deduction/size-transfer/README.md)

| Per-history g6 forecast | Log RMSE | Pointwise 95% interval |
|---|---:|---:|
| Assume both ratios equal one | 0.32868 | 0.30325–0.35495 |
| Use the same two pilot means for everyone | 0.23146 | 0.20848–0.25577 |
| Carry each history's g3 ratios forward | 0.20582 | 0.18362–0.22886 |
| Carry each history's g5 ratios forward | 0.06274 | 0.05568–0.06982 |

The score averages squared errors over both adjacent log ratios and 128 histories, then takes a square root. Later prefixes contain more information. All four scores are retrospective, with 20,000 paired resamples. The original two-mean forecast remains a different target. Treat all these histories as development data for the proposed individual prediction.

## Decisions for the next work cycle

| Owner | First deliverable | Second priority | Later work |
|---|---|---|---|
| A · Geometry | G · Match the ten changes, define untreated cut sets and two prediction times | T · Control coupling and age in the evolving mechanism | U · Train and test the grammar matrix |
| B · Memory and statistics | M · Separate archive precision from variation among new starts | R · Check E1 coverage, joint success rule and power | P · Verify E4 ranking, then discriminate criticality |
| C · Dynamics and numerical checks | N · Reproduce the omitted zero and near-pole failures | D · Compare local and late probes | S · Validate scale candidates |
| Q · Coordinator | Verify latest receipts, resources and existing supervisors | Schedule cross-checks, approve only complete releases and retain adverse results | X · Test the measurement design and publish the decision matrix |

These are new planning labels. The [NEXT-96 status map](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/runs/NEXT-96/hour1/Q/status.json) still holds Q1. Its redesigned branches have their own receipts. Each row gives a suggested order. Move R or P forward when its inputs become complete. Q assigns at most one active task to each agent, including reviews. Cross-checks are on separate copies. Reviewers return a separate receipt. No new release, seed or change of gate is conferred by this plan.

```mermaid
flowchart TD
    Q[Q checks evidence and resources] --> A[A prepares geometry and coupling tests]
    Q --> B[B audits conditional predictions and power]
    Q --> C[C calibrates numerical and physical probes]
    Q --> W[Existing MG4 and MG5 supervisors]
    A --> E[Independent design and feasibility review]
    B --> E
    C --> E
    E --> L[Separate exploratory decisions on G and M]
    W --> K[Verify pilot coverage and freeze E4 points]
    K --> F[Lock power, code and training outputs required by the release]
    C --> F
    E --> F
    F --> Y[Family 51 confirmation]
    Y --> Z[Seal predictions then open family 52]
    Z --> H[Score H1 to H7 separately]
    H --> I[U1 from H1 and H2 with G1]
    H --> J[U2 from H4 and transfer]
    J --> V[U3 also needs H7]
    V --> R[U4 also needs H5 and critical transfer]
    H --> S[H3 and H6 stand alone]
```

Exploratory studies can proceed individually after their own reviews. A finite claim can fail while independent branches proceed. Every accepted, negative or unresolved receipt is publishable on its own.

## Coverage and cost

These counts refer to the merged snapshots below. Refresh them from a drained audit before dispatch. Current work can extend beyond this record.

| Work | Audited | Outstanding | Action |
|---|---:|---:|---|
| MG4 historical depth | 1,701 / 1,984 | 283 | Include the original 324 once. Preserve all unsuccessful controls. |
| MG5 unique pilot jobs | 7,469 / 17,680 | 10,211 | Keep the 51/52 pools sealed. |
| E1 | 735 / 832 | 97 | 80 growth plus 655/752 depth. Finish all arms before sizing. |
| E2 and E3 | 512 / 512 and 144 / 144 | 0 | Analyze uncertainty on eight blocks. |
| E4 | 6,270 / 8,000 | 1,730 | Verify required cells before any edge selection. |
| E5-only remaining growth | — | 704 | Schedule after mixed work. |
| E5/E6/E7 shared probes | 0 / 7,680 | 7,680 | One job can serve three experiments. Audit each output separately. |

Outstanding MG5 work partitions into 97 + 1,730 + 704 + 7,680 = 10,211. The shared probes account for 75.2% of pending IDs. Time shares require a separate benchmark. Experiment labels overlap in the stored coverage table. [MG4 snapshot](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/window-evidence/history-1797798434918000476.json) · [MG5 snapshot](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/window-evidence/pilot-1797798998803157709.json) · [Operating limits](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/WINDOWS-839.md)

Q checks the user services `mgrel839-history` and `mgrel839-pilot` before assigning compute. Existing windows allow two historical and up to four mixed workers, then one standard growth or probe worker. One BLAS thread and 3 GiB VM per worker. Allow 900 seconds plus drain and audit. Wait below 7 GiB available memory or four logical CPUs of headroom. Stop admissions on failed audit, two stalled windows or disk below 15 GiB. Never compete with a live writer. Keep the approved sparse FP64 path until a versioned correction passes verification.

## Ten decision trees

Each named output is a proposed path under a new, owner-specific revision. The indented branches describe decisions after the indicated test. A technical or release block is recorded before scoring.

### G · Why do some long links slow the graph?

**A leads, B reviews.** Return `geometry/forecasts.csv` and a receipt. Start from published A4r2 and cut8pilot, development only.

The fixed-cut pilot changed conductance by a factor of 2.3965. The g6 gap ratio was 1.0739 [0.9386, 1.2582] from 16 histories, seven positive and nine negative. At h10 D the arm with seven crossings had a smaller gap than the one with three (ratio 0.86344) despite identical insertion lengths and bridge partitions. In a separate h12 D example one partition gained crossings from 3 to 17 while a competing partition lost crossings from 6 to 2. A selected partition can stop limiting transport.

**Two different forecasts.** For edit choice, build a small library of candidate partitions from the untreated g3 graph using low-mode sweeps and bridge sides. Fix ranks, tie rules, number of cuts and support before seeing treated gaps. Compare the weakest retained conductance after a proposed edit to single-cut and distance-only scores. Sweep partitions are proxies. A sweep on the treated outcome would leak the answer. Preserve degree, deleted slots, insertion length multiset, control births and both roots, and report unmatched histories. For the separate size test, predict each history's two g6 adjacent log ratios from g5 information. Hold model complexity fixed and compare with copying g5. Estimate the paired difference in mean squared log error with simultaneous uncertainty. Freeze a minimum useful gain and the number of adverse cases needed for a directional claim. Confirm the worst cases with a second solver and a fresh sample. A forecast win alone leaves causality open.

- **Prepare** — Reconstruct the switches. Score several low-conductance cuts derived from the untreated graph. Separate edit selection from prefix prediction.
  - **Before scoring** — A separately reviewed matched pilot, new streams, powered fixed sample and readout. Independent gap checks.
    - **Decide on** — Paired difference in squared log-ratio loss on new histories. Audit F below S cases and false alarms separately.
      - **Support** — Advance a replicated predictive gain to a controlled intervention.
      - **Contradiction** — Keep the simpler predictor when it dominates. Retain all missed reversals.
      - **Insufficient evidence** — If support, precision or rare-event counts fail, report the covered strata and redesign prospectively.

[Size transfer](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/deduction/size-transfer/README.md) · [A4r2](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/runs/NEXT-96/hour1/A/A4r2/RESULTS.md) · [Controlled crossing pilot](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/runs/NEXT-96/hour1/A/cut8pilot/RESULTS.md) · [Cross-cut audit](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/runs/NEXT-96/hour1/Q/cheeger/README.md) · [A4r2 protocol](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/runs/NEXT-96/hour1/A/A4r2/PROTOCOL.md)

### M · Which structural memory survives growth?

**B leads, Q reviews.** Return `memory/moments.json` and a receipt. Start from the conditional g9 archive, proof and complexity table.

Two forms of memory can coexist. Under the uniform passive rule a signed bridge fraction can shrink as M^(-4/5) while the magnitude of the expected difference in separating bridges grows as M^(1/5), given the appropriate nonzero starting contrasts. U counts separating bridges between two degree-weighted random vertices. At g9 the observed long-minus-short U was −22.3836. The conditional repeat interval is [−22.6697, −22.0974] and the paired-history interval is [−25.9585, −19.3450]. The second spread makes **new g3 starts** more informative for transfer than many more repeats on the same starts.

Keep one low-cost check of the fixed-archive expectations −32.1365, −45.9864, −65.8051 at g10–12 with predeclared simultaneous precision and a separate numerical stream. Recompute expectations from each new start's own bridge count and weighted cuts. Retain zero-effect and exact small-graph controls. The g9 sampler samples within-root signed contrasts, with independent roots. It cannot certify common-root covariance, cross-size trajectories, full gaps or active growth. Active feedback requires testing the common-birth cancellation assumption before reusing the law.

- **Prepare** — Audit the sampler on tiny exact cases. Write separate forecasts for new g3 starts and for the fixed 32 starts.
  - **Before scoring** — A new precision and dependence design. Specify joint sampling for any paired time or root claims.
    - **Decide on** — Simultaneous errors of signed bridge fraction and separating-bridge count, split by root and conditioning set.
      - **Support** — Test transfer beyond the original starts and then active growth with a new derivation.
      - **Contradiction** — Trace discrepancies through allocation, coupling, or violated birth assumptions.
      - **Insufficient evidence** — Keep analytic forecasts and mark insufficient precision or missing joint sampler.

[g9](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/runs/NEXT-96/hour1/B/canonical/README.md) · [g10–12 forecasts](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/runs/NEXT-96/hour1/B/complexity/README.md) · [Variance law](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/runs/NEXT-96/hour1/B/variance/README.md) · [Derivations](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/deduction/README.md)

### N · Which computed observables are trustworthy?

**C leads, A reviews.** Return `numerics/admissibility.csv` and a receipt. Start from B0, near-pole failure fixtures and known spectra.

Some frozen scratch solves returned the third eigenvalue as the gap even with a small residual. Two original reduction checks also miscounted near a pole. The five g8 searches share an elimination identity. Agreement there leaves the eigenvalue index open. Check connectivity, degree-weighted null direction, first positive index, residuals, repeated starts and shifts, and projector overlaps across degeneracies. Use independent incidence or full sparse reference checks and exact small controls. Record instability near poles as withheld. Rewired graphs require their own admissibility tests.

Prioritize safe reuse of immutable adjacency, distances and source orders. The one-fixture g7 non-E6 speed ratio was 4.11, with higher memory. Repeat on equal workloads across initial graphs, schedules and perturbations, reporting time, peak RSS, disk, restarts and failures. Require verified output parity before any numbered change. Keep the approved worker running. An E6 problem blocks the affected relaxation estimate. Evaluate independent E5 and E7 fields on their own checks.

- **Prepare** — Reproduce missed zero modes and near-pole errors. Stress-test return masks, residuals, source selection and event energy.
  - **Before scoring** — Independent operator construction and gap-index reference, reviewed corrections and resource parity for each domain.
    - **Decide on** — Full observable-by-fixture matrix with numeric discrepancy, failure, time and memory.
      - **Support** — Recommend a versioned method only for passed domains.
      - **Contradiction** — Quarantine the affected metric and retain the failing case.
      - **Insufficient evidence** — Keep g8 or any unsupported graph class on hold. Publish reliable metrics separately.

[Gap index audit](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/e5-trace-scratch-d839/REVIEW.md) · [Benchmark](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/OPERATIONAL-ADDENDUM-07.md) · [Near-pole checks](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/runs/NEXT-96/hour1/C/reduction-audit/README.md) · [g8 capacity](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/runs/NEXT-96/hour1/C/capacity-g8/README.md) · [Static reduction](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/runs/NEXT-96/hour1/Q/ancestral-transport/README.md)

### R · Does order reduce trapping at fixed composition?

**B leads, A reviews.** Return `replication/arms.csv` and a receipt. Start from E1 pilot, eight paired histories.

The eight pilot blocks give disturbed g7 F64 improvements of 0.12497 [0.12082, 0.12912] and 0.13230 [0.12418, 0.14043]. F64 counts the fraction of vertices on small sides of bridge cuts up to 64 vertices, using the union. Mean composition near 50% is partly forced by the symmetric rule. Record active and cumulative differences, with an explicit sign convention. Require whole simultaneous intervals inside ±0.10, minority at least 0.05, and mean shuffle minus candidate at least 0.10 with positive lower bound for each root. Keep pure, matched-shuffle, balanced and identity controls, g6/g7 baseline and 10% perturbation, and all failed attempts.

Verify G1 including plateaux, random control, two-start projectors and trap shares. Missing is charged against success with its reason retained. The old 4/6 is diagnostic. Each required branch/root needs a one-sided success lower bound above 2/3. Freeze joint decision handling separately from displayed marginal bounds. The power planner covers 12 components. The final pilot is input to sizing, even if all eight histories succeed. Confirm and then validate independently.

- **Prepare** — Reconcile 80 growth and 752 depth tasks. Review G1 counted successes and both root contrasts.
  - **Before scoring** — Complete E1 pilot, power and analysis freeze, authorized family 51 then separate 52.
    - **Decide on** — Joint H1 composition, H2 F64 improvement and eight G1 success bounds.
      - **Support** — Record U1 in the tested range after both releases agree.
      - **Contradiction** — Keep H1 and H2 separate and document the failing arm and endpoint.
      - **Insufficient evidence** — Flag unresolved, insufficient power or missing coverage by arm.

[E1 pilot](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/E1-GROWTH-READOUT.md) · [G1 bounds](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/E1-G1-STATUS-INDEPENDENT-REVIEW.md) · [Power plan](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/E1-PRIMARY-POWER-PLAN.md) · [Protocol](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/PROTOCOL.md)

### T · Does neighbor copying add an effect?

**A leads, B reviews.** Return `topology/drift.csv` and a receipt. Start from E2 and E3 source audit.

All 528 observed identity slots matched their expected-law calculation and 240 frozen drift checks passed. On growing graphs all 20 primary H3 intervals include zero. Eight histories limit the minimum attainable two-sided sign-flip p to 0.0078125, above the first Holm threshold for 20 tests. Retain the 9 undefined cancellation ratios. Compare the identity drift to the additional copy contribution, including asymmetric innovation, one-way absorption and no-innovation cases.

Apply K+, K− and K0 on the same frozen states and follow independent evolution with ordinary and age-stratified block shuffle. Separate interface mass from signed imbalance. Compare active growth with replay and common neighbor rank with a common conditional quantile. Require agreement of the registered sign test and the resolved effect size before attributing additional influence. A changed birth at equal probabilities can reflect the coupling. H3 concerns the copy contribution. The conditional bridge law in M has different assumptions.

- **Prepare** — Validate drift decomposition and distinguish low interface mass from cancellation. Compare rank and quantile couplings.
  - **Before scoring** — Powered E2/E3 paired continuations in the authorized pools with age, composition and symmetry controls.
    - **Decide on** — Registered sign reversal, integrated interfaces and active-share difference at 0.01 resolution.
      - **Support** — Isolate the incremental topology term using active and passive controls.
      - **Contradiction** — Prefer the simpler explanation within the resolved margin or record a reversed sign.
      - **Insufficient evidence** — Leave evolving feedback unresolved when intervals overlap decision boundaries.

[E2/E3 audit](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/e2-e3-readout/COMPLETE-PILOT-656-REVIEW.md) · [Coupling sensitivity](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/deduction/feedback/README.md) · [Derivations](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/deduction/README.md)

### P · Transition, crossover or memory decay?

**B leads, C reviews.** Return `phase/edges-and-models.csv` and a receipt. Start from E4 complete-grid metadata and synthetic fixtures.

Require the entire registered grid, eight histories, both roots and four branches, preserving boundary and historical cells. E4-R01 ranks 220 adjacent edges by paired scores. Seal the entire ranking before the two selected edges, endpoints, midpoints, in-range axis offsets of 0.05 and seven controls enter the proposal. Missing arms block ranking. Keep flat cells, censored extrema and undefined Binder ratios visible.

Track root memory, variance, centered correlations versus distance, Binder crossings, peak drift and correlation length divided by diameter. Include field asymmetry and common ancestry. Compare continuous scaling, analytic decay, smooth crossover and pure memory on held-out g7/g8. Require consistent shifts, exponents and out-of-sample curves. A single peak earns no transition decision. Record H5 independently even if U3 fails.

- **Prepare** — Check coverage, ranking code, coincident crossings, degenerate cells and ancestral null.
  - **Before scoring** — All required grid arms verified before ranking. Freeze two edges, controls and sizes. Authorize new pools and large-size outputs.
    - **Decide on** — Held-size prediction errors for transition, crossover, memory and analytic decay, with Binder and correlation diagnostics.
      - **Support** — Retain a candidate transition for independent transfer.
      - **Contradiction** — Report the winning simpler model and failure of the tested transition.
      - **Insufficient evidence** — Report drifting or censored peaks and ambiguous crossings.

[Grid selection freeze](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/E4-R01-FREEZE.md) · [Phase checks](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/E4-PHASE-DIAGNOSTICS-ADDENDUM.md) · [Model registry](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/models.json)

### U · Do different microscopic rules share a geometry?

**A leads, C reviews.** Return `universality/matrix.csv` and a receipt. Start from training A/B and known-geometry fixtures.

Fix A=(T,D), B=(T,C), C=(C,D) as declared, where the symbol C also names a motif. Reserve grammar C for blind scoring. Keep both schedules, single-edge, path-2 and triangle starts, both roots, four kernels and perturbations. Pure synchronous T and D already have different relaxation exponents. Marked terminal distances also differ in pure asynchronous controls. Neither comparison directly measures the mixed-class dimensions.

Validate on cycles, square tori and branching controls. The 32 × 32 walk fixture recovered the torus spectral dimension to 5% in only 5/8 trials. A finite-size null showed bias. Resolve mask stability, precision, coverage and common range first. The narrow candidate-base trace proposal has 160 rows in one schedule/start cell, 960 in six. Keep the frozen probes separate. Estimate ball growth, return and mean squared displacement independently. Report ds − 2 dH/dw with propagated uncertainty. Require four usable points and the fixed pre-saturation windows. Compare shared and separate power fits with corrections, log and small-world alternatives, then omit the smallest size. Fit g4–g6 to predict g7 and then predict g8. Carry training normalizations to C. Require all simultaneous intervals inside 5% relative exponent and 10% curve NRMSE limits. A robust violation defeats the original conjunction. Preserve it when proposing narrower classes.

- **Prepare** — Audit the pre-saturation windows and finite-size bias independently on known controls.
  - **Before scoring** — Calibrated H4 estimators, complete training cells, verified larger-size measurements and blind grammar C release.
    - **Decide on** — All required dH, ds, dw and normalized curve intervals across schedules and starts.
      - **Support** — Record U2 only on complete successful transfer.
      - **Contradiction** — Retain the first robust out-of-margin contrast against the full class, with an independent estimator.
      - **Insufficient evidence** — Flag missing common domain, biased estimator or boundary overlap by cell.

[Protocol](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/PROTOCOL.md) · [Walk resolution](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/E5-STOCHASTIC-RESOLUTION.md) · [Trace coverage](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/E5-TRACE-FAMILY50-METADATA-PROJECTION.md) · [Finite-size calibration](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/E5-FSS-MARGIN-CALIBRATION-REVIEW.md) · [Derivations](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/deduction/README.md)

### D · Do different probes share the same dynamics?

**C leads, B reviews.** Return `dynamics/fronts.csv` and a receipt. Start from ARC-C3 and A4r2 return studies, distinct samples.

The 32-start ARC continuation has R8/R1 = 0.4336 [0.3646, 0.5203] for heat rates. The new 128-history A4r2 return experiment used 32 training and 96 scoring histories. All six short-return fits selected unity, yet the held-out slow heat factor was 1.62009. One history dominated the uniform squared residuals. Use truly randomized, central and peripheral sources and stratify by distance to edits. Keep equal and unequal clock controls. Score unity, a common factor and process-specific factors at early, intermediate and late times. Freeze time grids on training. A wave frequency derived from the same eigenvalue is dependent evidence.

For walks, heat and waves measure threshold arrivals at 10^−3, 10^−4 and 10^−5, 50/90/99% radii, directional spread, attenuation and tails. Compare linear, square-root and free laws with shortest-path and ancestry distances. Check exact small systems, mass, synchronized energy, step halving and κ variation. Preserve censoring. For later event dynamics record growth index, probe time and integrator step, zero initialization of new states, topology work and integration error separately. A sampled snapshot cannot fill the event-level gap. H7 requires independent exponent and curve transfer within 5% and 10%.

- **Prepare** — Reproduce local versus slow behavior and design source-distance strata with independent random sampling.
  - **Before scoring** — Verified propagation numerics and sources. Separate event release for growing graphs and independent grammar transfer for H7.
    - **Decide on** — Held-out front slopes and curves, arrival intervals, energy or mass quantiles and tail sensitivity.
      - **Support** — Evaluate H7 for the stated probes. U3 additionally requires U2.
      - **Contradiction** — Localize failure by process, source, growth rule and duration.
      - **Insufficient evidence** — Withhold poorly resolved fronts, unstable numerics or absent event replay.

[Eight modes](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/runs/NEXT-96/hour1/C/modes/README.md) · [Return forecasts](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/runs/NEXT-96/hour1/Q/replication-clock/README.md) · [Source checks](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/E7-SYNTHETIC-DIAGNOSTIC-ADDENDUM.md) · [Event-level controls](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/E7-EVENT-GROWTH-SYNTHETIC-REVIEW.md)

### S · Is there a characteristic graph scale?

**C leads, A reviews.** Return `scale/transfer.csv` and a receipt. Start from E6 synthetic boundary cases and two grouping rules.

Use correlation length, a segmented diffusion crossover and independently checked inverse gap. Fit constant scale, scale proportional to diameter and absence of a resolvable crossover. Keep four points per segment and record window censoring. Validate history and root keys, nulls and zero denominators before aggregation. Keep ancestry transfer on rewired graphs withheld when unverifiable.

Vary motif, parameters, boundaries and measurement windows. Compare deterministic matching contractions and ancestral gadget grouping with fixed normalization. Select on training data and score once on independent sizes. Assess relative stability within 10% and predict a second observable with a distinct error source. A graph-unit result has no conversion to metres or seconds until independently calibrated. A characteristic scale can be studied even after a failure of common exponents.

- **Prepare** — Test censoring, repeated history keys, zero denominators and missing ancestry.
  - **Before scoring** — Verified measurements for the chosen scale, two grouping checks and an independent observable. Verify all relaxation gaps separately.
    - **Decide on** — Out-of-sample comparison of constant, diameter-linked and unresolved scale, with 10% relative margin.
      - **Support** — Predict another observable from the frozen scale before dimensional calibration.
      - **Contradiction** — Classify size dependence or sensitivity to the measurement window.
      - **Insufficient evidence** — Record censored ranges and missing independent measurements.

[Scale audit](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/E6-SCALE-CANDIDATE-INDEPENDENT-REVIEW.md) · [Gap index audit](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/e5-trace-scratch-d839/REVIEW.md) · [Protocol](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/PROTOCOL.md)

### X · What could link the graph to physical data?

**Q leads, B reviews.** Return `transfer/measurement-design.md` and a receipt. Start from existing cross-project intake and native open questions.

Time Matters needs independently prepared, calibrated clock pairs at matched speeds. PRISM can check whether distinct combinations of gains and time factors remain observationally equivalent. FRACTALS can evaluate an FP64 reference and identical-workload parity. Objectivity can test whether predictions survive relabeling while responding to true structural changes. Each native project owns any subsequent decision. SEED and SEED-G remain coordinator-only proposals for encoding premises and dimensionless observables. A corpus test or native claim requires its own scope.

A quantum graph simulation is optional. Before opening it define a self-adjoint operator, preparation and measurement, norm checks, and a classical comparator on the same graphs. A distinct observable prediction and independent measurement are needed to say anything empirical. Neither a propagation front nor an arbitrarily chosen unit determines a physical speed, Lorentz symmetry or a new constant. Hold empirical interpretation when only the graph model is testable.

- **Prepare** — Specify a measured quantity, units, nuisance controls, a null prediction and a possible falsifier.
  - **Before scoring** — Independent dimensional anchor plus unseen second observable, native scope and protocol. A quantum graph study needs a separate operator and release.
    - **Decide on** — Predeclared independent residual against the simpler calibrated control.
      - **Support** — Seek native replication of a successful forecast.
      - **Contradiction** — Bound or reject the tested mapping under its assumptions.
      - **Insufficient evidence** — Keep dimensionless results and state which measurement is absent.

[Prior dispatch](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/flow-next/README.md) · [Final review](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/runs/NEXT-96/hour1/FINAL.md) · [Hypotheses](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/hypotheses.csv)

## Release order and failure handling

The first cycle ends with three reviewable artifacts. A submits a table of pre-edit features and prefix baselines. B submits two uncertainty budgets and an exact small-graph test. C submits the numerical failure matrix. Q can then release each independently reviewed pilot on its own inputs. A failure of the large-size solver leaves smaller certified predictions available. An unresolved G1 result leaves H4 assessable. A poor return-clock fit does not veto the geometry study.

For the next cycle, benchmark verification cost for one representative cell per size, schedule, initial graph and perturbation, and cap total work from those measurements. The most expensive scientific test should be the first to receive a feasibility check. Prioritize a verified A/B comparison with reliable return estimates before spending the reserved C data. Every rule in the original class stays in the final denominator.

## Decision and publication rules

1. **Intake.** Pin the source revision, audited task list, release and data hashes. Keep unplanned, pending, corrupt, blocked, failed, censored and unresolved cases distinct. Keep both origins, sizes and perturbations together in one independent history. A forecast on a fixed archive estimates conditional precision. Resampling new starts addresses transfer.
2. **Before new outcomes.** Choose the population, controls, training and validation boundaries, missingness rule, numerical forecasts, practical gain, loss function, rejection criterion, sample size and code hashes. Register a numbered amendment and fresh test pool for any outcome-informed change. Use whole-history power simulation targeting 90% joint power at 5% family error. Require at least 32 new confirmation and 32 separate blind histories per main comparison. A shortfall leaves precision unresolved. The 128 A4r2 histories and their separate reserved blind namespace are distinct from MG5 families 50/51/52.
3. **Release readiness.** The current family 51/52 planner returns proposals in memory. Sizes above 99 need an extended namespace and schema. The proposed g8/g9 growth rows require a versioned implementation and cost review. Growth-only rows cannot stand in for measurement outputs. Before scoring, independently check release manifests, executed jobs, measurement coverage, estimator calibration and the blind prediction commit. Separate generation, measurement and scoring. [Holdout planner and limits](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/CONFIRM-HOLDOUT-PLAN-DRAFT.md) · [Registered plan](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/aa0be4ccf9a2e67019d4bded891362b905517b30/docs/material-time/mg-rel-05/PROTOCOL.md)
4. **Scoring.** Use at least 10,000 paired block resamples, simultaneous intervals, raw and Holm-adjusted tests, and exact binomial success bounds. Keep fixed margins. An interval crossing a decision boundary is inconclusive. Require full containment for equivalence. An interval entirely beyond the tolerance contradicts the corresponding claim after numerical checks. Independently re-estimate counterexamples and test their scope with new histories. Preserve the verdict for the original class if a narrower one is later proposed.
5. **Handoff.** Each receipt records scope, owner, reviewer, dependencies, input and output hashes, invocation, versions, seeds, resources, denominators, missing IDs, tests, intervals, decision and next permitted action. Q updates the source findings, evidence manifest and summary after each stage and every 30 minutes during execution, checks links, clean replay and validators, and publishes accepted checkpoints.

| Decision | Current scope | Required evidence |
|---|---|---|
| U0 | Historical reconstruction retained | Keep discrepancies and audited counts separate from the focused baseline. |
| U1 | Open | H1 and H2 with G1 on fresh TD blocks, independent of U2. |
| U2 | Open | Full H4 matrix and successful blind transfer. |
| U3 | Pending | U2 plus the required H7 transfer. A failure leaves U2 assessable. |
| U4 | Pending | U3 plus coherent H5 transition and critical transfer. |
| H3 and H6 | Separate, unresolved | Record copying and scale independently. |

Use the registered labels `SUPPORTED_IN_TESTED_RANGE`, `CONTRADICTED_IN_TESTED_RANGE`, `INCONCLUSIVE`, `BLOCKED` and `NOT_RUN` only for the corresponding scientific decision. A completed file and a passing claim are separate fields. See the [earlier routing and native project records](MIDDLEGROUND_NEXT96_HANDOFF.md).
