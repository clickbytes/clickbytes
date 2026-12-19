# MIDDLEGROUND — research execution graph

2026-12-19 · Proposed campaign. Machine-readable scheduling DAG: [MIDDLEGROUND_GRAPH.json](MIDDLEGROUND_GRAPH.json). Extends the laboratory [master plan](MASTER_GRAPH_PLAN.md) with a focused campaign; native records retain authority. The graph describes research dependencies. Each scientific implication requires its own evidence.

## Objective and current bottleneck

Determine whether one local relational dynamics can select extended geometry, physical scale, a shared causal structure and Lorentz symmetry, or whether independent mechanisms are required. The immediate blocker is geometric selection. The [relational organization checkpoint](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/f958ecc/docs/material-time/relational-organization-readout.md) reports zero passes across 120 held-out geometry test cells, 180 trajectories and 4,838,400 proposed rewrites. The [joint dynamics checkpoint](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/f958ecc/docs/material-time/joint-dynamics-readout.md) reports 579,840 graph-spin states, 5,722,112 spin configurations on fixed topologies and identical equilibrium with distinct dynamical gaps. [Graph symmetry](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/f958ecc/docs/material-time/graph-symmetry-readout.md) finds seven protected spatial multiplets among 38 isomorphism classes; dense compact graphs can dominate. These are source-reported COMPUTED/CONDITIONAL results pending this campaign's reproduction.

```mermaid
flowchart TD
  A[MG00 · Audit revisions, CI, inputs] --> B[MG01 · Reproduce graph/matter evidence]
  A --> C[MG02 · Clock and order no-go audit]
  A --> D[MG03 · Literature and alternatives]
  B --> E[MG04 · Freeze competing local rules]
  D --> E
  E --> F[MG05 · Exact coherent small systems]
  F --> G[MG06 · Extended geometry across sizes]
  G --> H[MG07 · Criticality and physical scale]
  G --> I[MG08 · Common multi-sector causal cone]
  H --> I
  I --> J[MG09 · Lorentz transformation and interactions]
  C --> K[MG10 · Independent clock/volume calibration]
  J --> L[MG11 · Matter, geometry and clock consistency]
  K --> L
  L --> M[MG12 · Identifiability and independent prediction]
  M --> N[MG13 · Review, knowledge graph, next campaign]
  F -. failed gate .-> X[Scoped negative / alternative review]
  G -. failed gate .-> X
  H -. failed gate .-> X
  I -. failed gate .-> X
  J -. failed gate .-> X
  L -. failed gate .-> X
  M -. failed gate .-> X
  X -. newly registered iteration .-> Y[New model and protocol ID]
```

## Work allocation

| Packet | Accountable owner | Deliverable | Gate |
|---|---|---|---|
| MG00 | Coordinator, clickbytes | Pinned sources, existing questions and CI, submodules, resource budget | Source identity verified |
| MG01 | Geometry agent, STO | Replay organization and joint dynamics, independently check exact small cases | All discrepancies classified; negative cases retained |
| MG02 | Mathematical/clock agent, time-matters | D1-074/082/127 audit, D1-077 open scope, conformal-density ambiguity, path and shell counterexamples | Independent derivation with explicit assumptions |
| MG03 | Literature agent, STO | Prior-art ledger, limitations, alternatives and discriminators | Primary sources read to required depth |
| MG04–05 | Geometry/dynamics agent, STO | Frozen competing rule definitions, exact small-N spectra, numerical and analytic controls | Hermiticity, valid evolution and observables, independently checked residuals |
| MG06 | Geometry agent, STO | Extended geometry test at three or more feasible held-out sizes | Joint predeclared geometric metrics, no target dimension |
| MG07 | Scale agent, STO | Spatial correlation, finite-size collapse, dimensionless hierarchy and mode-specific z | Stable physical scaling distinct from relaxation |
| MG08–09 | Causality agent, STO | Principal tensors, unequal bare speeds, perturbations, covariance, interactions and experimental limits | Independent modes and directions, boost and operator tests |
| MG10 | Clock agent, time-matters | Calibrated volume/phase design with independent speed, path and nuisance rank | Identifiable comparison against SR null |
| MG11 | Coordinator + theory agent, objectivity | Geometry/matter backreaction and clock consistency | Observable discrimination and applicable conservation laws |
| MG12 | Independent identifiability reviewer, PRISM | Covariance, rank, independent predictions and relevant SEED-family interfaces | Usable distinct prediction or scoped exclusion |
| MG13 | Coordinator, clickbytes | Reviewed conclusions, references, typed graph updates and next task | Native ownership and independent review |

STO denotes SPECIAL-THEORY-OF-OBJECTIVITY. First wave uses three parallel read-only agents, with coordinator as fourth slot. Later assignments use at most three active scientific packets, one write owner per repository and a separate reviewer. The owner preregisters each experiment before calculation. The coordinator handles shared dependencies and reviews and allocates compute based on measured resources. This workstation reports 16 logical CPUs and about 30 GiB RAM; `nvidia-smi` was unavailable. Begin CPU-first with bounded worker counts and memory measurement. No recursive submodule checkout. The JSON records the local revisions at plan creation. Remote CI and branch freshness remain MG00 work.

## First experiment nomination (MG04–06)

**Question:** Can coherent, bounded-support graph/internal-state dynamics discriminate extended geometry from compact or bottleneck geometries under matched controls?

- A: existing reversible graph-slide/spin-flip RK lift and equilibrium graph-spin measure as reference.
- B: Hermitian local off-diagonal graph/internal-state rewrites with independently specified kinetic terms, including non-RK perturbations. Positivity or stability as appropriate must be established before interpretation.
- C: alternative causal-history model with relabeling invariance, and tensor/entanglement-based organization if A/B cannot discriminate. A causal order introduced as input is counted among its assumptions.

Start by reproducing `replay_organization.py`, `joint_dynamics.py` (equilibrium, graph, joint, controls), `matter_topology.py`, `projected_cone.py`, `graph_symmetry.py`, `relational_clock.py`, `relational_controls.py`; compare archived JSON with single-thread BLAS. Run native regression controls and independently check a tractable small graph enumeration. Source: STO `docs/material-time/` and its protocols.

Before calculation freeze graph-state measure, permitted rewrite support, kinetic couplings, held-out size/seed schedule, estimator uncertainties, runtime budget and negative controls. First exact or matched-sampled graph-ensemble free-energy test compares extended families against matched compact components, chains of clusters, random regular expanders, compactified axes and cospectral pairs. Include labeled-graph entropy and connectivity conditioning. Compare intensive fixed couplings to explicit size-dependent tuning as a separate model. Fixed-family discrimination is a screening gate; actual emergence requires unbiased dynamical sampling and persistent size scaling.

Use prior heat-return plateau checks (two octaves, d_s ≥ 0.8, |d ln d_s / d ln t| ≤ 0.15, return ≥ 10/N) alongside Hausdorff/volume growth, distance/diameter scaling, localization, bottleneck and topology controls. Freeze statistical tolerances and minimum effect size after baseline verification and before any candidate run. Candidate sizes may include N=128,256,512 where feasible; exact coherent enumeration will require much smaller sizes. If a candidate wins only on a spectral gap or compact symmetry, close the specific test negative. Advance only after combined geometry gates, then measure spatial correlation and physical excitations, independent z, kinetic/gradient tensors of distinct field modes, and generic perturbations. Establish a separate clock/volume calibration. Common speed or z=1 is insufficient to identify Lorentz symmetry.

## Prior-art leads and discriminators

Initial literature triage is at mixed abstract/full-text depth. MG03 must record exact sections, assumptions and reading level before using a result.

| Literature | Experiment design consequence |
|---|---|
| [Quantum Graphity](https://arxiv.org/abs/0801.0861), [Konopka, graph statistical mechanics](https://arxiv.org/abs/0805.2283) | Graph entropy can favor disordered or chain-of-cluster phases; test intensive versus size-dependent coupling and matter terms with geometric inputs explicitly charged. |
| [Rideout–Sorkin growth](https://arxiv.org/abs/gr-qc/9904062), [Surya review](https://doi.org/10.1007/s41114-019-0023-1) | Label-invariant causal growth uses causal order. Compare sprinkled intervals, random layered orders, interval counts and chain/height scaling against proposed dynamics. |
| [Bombelli–Henson–Sorkin](https://arxiv.org/abs/gr-qc/0605006), [causal-set interference](https://arxiv.org/abs/2209.00327) | Respect equivariance limitations for Minkowski sprinklings; classical typicality and quantum interference are distinct mechanisms. |
| [CDT review](https://arxiv.org/abs/1203.3591), [spectral dimension](https://arxiv.org/abs/hep-th/0505113) | Diffusion and phase observables provide controls with stipulated triangulation/causal inputs. |
| [GFT condensates](https://arxiv.org/abs/1303.3576), [condensate cosmology](https://arxiv.org/abs/1602.08104) | Coherent/hydrodynamic alternative with group/geometric inputs; measure condensate fluctuations and approximation error. |
| [Henley RK mapping](https://arxiv.org/abs/cond-mat/0311345), [emergent Lorentz RG](https://arxiv.org/abs/1510.07650), [Anber–Donoghue](https://doi.org/10.1103/PhysRevD.83.105027) | Separate equilibrium, quantum dynamics and genuine velocity attraction; compare protected equality against perturbative flow from unequal speeds. |
| [Collins et al.](https://arxiv.org/abs/gr-qc/0403053), [SME data tables](https://arxiv.org/abs/0801.0287) | Quantify radiative stability, interaction operators and sector-specific bounds before phenomenology. |

The full literature inventory includes LQG, spin networks, tensor networks, relational QM, analogue gravity, dimensional transmutation, EFT and thermodynamic spacetime. Those reviews remain queued.

## Evidence and coordination

Use the existing master graph conventions: U = reviewed usable artifact; R = reviewed outcome. Failed physical gates activate a scoped alternative-review node in JSON. The next campaign gets a new ID, parent model IDs, actual mutation depth under existing D6 policy, frozen prediction and budget. A scheduling dependency is distinct from model ancestry and a physical implication. Count reviewed closures and blocked tasks separately. MG12 and SEED-G handoffs require genuine relevance and native scope authorization; the existing Material Time distribution restrictions govern its own work. GERG is excluded.

Each packet records question, owner, revisions, code/source hashes, assumptions, competing models, frozen gates, commands and seeds, uncertainties, actual environment, controls, result, reviewer and next action. Use ESTABLISHED, DERIVED, COMPUTED, REPRODUCED, CONDITIONAL, HYPOTHESIS, OPEN, REFUTED or UNDERDETERMINED in the originating evidence ledger. A rerun of an existing solver checks reproducibility; independent implementation or derivation is separately recorded. Source results remain at their native status until reviewed. The plan itself is a coordination artifact and reports no new physical finding.

## Execution record

[2026-12-19 iteration](MIDDLEGROUND_ITERATION_2026-12-19.md) records actual audits, experiments, negative gates and the revised next experiment.

### Next work selected from the 2026-12-19 results

MG06 remains the central gate. The evidence supports testing the restricted asynchronous graph grammar as a structural input with measurable consequences, while its traps, incomplete large-system localization information, and anomalous supplied harmonic scaling remain mandatory controls. Proposed next bounded experiment: freeze a degree-preserving local perturbation schedule after growth, matched changed-edge counts and untreated/compact/random/trap controls, then measure whether the spectral plateau survives alongside volume growth, conductance, mode-projector localization and independently calibrated multi-sector dynamics. Compare genuine topology feedback to the same fixed graph evolution. Do not select a perturbation because a resulting z is closer to one. Separate the physical clock/volume calibration work, which still has an empirical data gate. The Gaussian CSG class cannot meet both asymptotic pair and triple diamond fractions, so a new causal-order candidate must have a different coupling law or dynamics and a new preregistration. The full fixed-degree hyperfinite finite-temperature and high-entropy preparation bounds are hard limits for any candidate satisfying their assumptions.

First resolve the additional upstream time-matters calibration-transfer artifact discrepancy before its next release gate. Retain the native test and archived values until the source of the mismatch is independently established.

### Authorized documentation distribution

[Handoff register](MIDDLEGROUND_DOCUMENTATION_HANDOFF_2026-12-19.md) records the approved seven-project transfer, source content hashes, local branches and native readiness gates.
