# MASTER GRAPH PLAN — coordinated research across clickbytes

**2026-12-11 | Status: proposed coordination plan, not completed research.**  
This document extends the [cross-programme audit](RESEARCH-AUDIT-2026-12-11.md) and its candidate [universal-clock no-go](UNIVERSAL-CLOCK-NO-GO.md). It is an executable *research management specification*, not a new physical theory. The [existing physics queue](QUEUE.md), [alignment record](ALIGNMENT.md), [consistency ledger](../CONSISTENCY.md) and each project's own AGENTS, decisions and records retain authority. Names A1–A6 here refer to **AUDIT-A1…A6**, not the earlier ALIGNMENT A1…A8.

## Mission and scope

Answer the smallest well-posed physical questions first, then combine only compatible verified results. The lab has multiple related programmes, not one proof by accumulation. A common mathematical form is not a common physical mechanism. Our main objective is to identify invariant relations, precise impossibility results and independently falsifiable mechanisms across matter, geometry, time and observation. Multiple mechanisms, equivalence without new predictions, and negative outcomes are admissible.

The audit returned 66 accessible repositories, not 66 physics projects; this plan covers the relevant scientific programmes and support interfaces, including a separate optional origins-of-life lane. It is not a mandatory roadmap for every software, hardware or tooling repository. Newly created PRISM and FRACTALS have bootstrap specifications; their engineering and research roadmaps must remain distinct. No private workspace is assumed accessible and no upstream record is rewritten.

## Three parallel scientific fronts

1. **Formal physics:** time-matters (AUDIT-A1–A3), Objectivity, MATTER and conditional time-will-tell. First prioritize exact analytic restrictions, then remaining escape classes, then composite energy and clocks.
2. **Particle physics and cosmology:** SEED → DESSERT → AVED, with Mass Confusion and PRISM tests. Reconcile definitions, matching and independent constraints before wider models.
3. **Observability and multiscale physics:** GERG, ASAP and TRUTH as observation-led work; PRISM, SEED-G and MATTER for provenance/identifiability; NICEIL, BABE and FRACTALS for regime bridges.

The origins lane has its own falsifiers and evidence hierarchy; computing/hardware support is demand-driven. Neither becomes evidence for fundamental physics merely by sharing a mathematical pattern.

```mermaid
flowchart TD
 L["L00 · freeze evidence, versions and ownership"] --> T["Time Matters · proofs and remaining no-go classes"]
 L --> H["SEED / DESSERT · definitions and matching"]
 L --> G["GERG / TRUTH / ASAP · observation baselines"]
 L --> I["PRISM / SEED-G / MATTER · information contracts"]
 L --> B["BABE / NICEIL / FRACTALS · domain controls"]
 L --> A["Origins · independent evidence lane"]
 T --> O["Objectivity · invariants and composite clocks"]
 H --> V["AVED · V2/V3 predictions"]
 I --> P["PRISM · conditional cross-domain information"]
 B --> F["FRACTALS · validated scale bridges"]
 O --> X["X01–X04 · falsifiable cross-programme tests"]
 V --> X
 G --> X
 P --> X
 F --> X
 A --> XA["X05 · scoped organization verdict"]
 T --> Z1["Z01 · mathematical review"]
 V --> Z2["Z02 · prediction review"]
 G --> Z3["Z03 · observation review"]
 X --> Z4["Z04 · consolidation"]
 XA --> Z4
```

Arrows summarize scheduling/evidence dependencies, not physical implications. The [full task graph](MASTER_GRAPH_VIEW.md) shows every task and edge. Exact dependencies and acceptance tests are in [MASTER_GRAPH.json](MASTER_GRAPH.json). No global barrier: if a front stalls, independent fronts continue. A completed manuscript may be reviewed before unrelated branches finish.

## Operational rules

### Three separate graphs

- **Research scheduling DAG:** tasks, source reviews, software work, evidence handoffs and prerequisites. Waves W0–W6 are suggested planning stages, not physical mutation depth.
- **Model genealogy:** each actually changed physical model has a canonical model ID, parents and depth d(child)=1+max d(parent), with d(root)=0 and maximum depth 6. Crossovers and physical repairs consume depth; literature, reproduction, exact reparameterization, numerical bug fixes and review do not. Keep historical ancestry, never reset depth by changing repository, branch or campaign. A new campaign requires a genuinely new registered question/evidence and budget, not evasion of D6.
- **Scientific graph:** SEED-G may encode implication, analogy, approximation, equivalence, shared input and correlation. A dependency between tasks proves none of these relations.

For the scheduling DAG, a dependency marked **U** requires a reviewed usable artifact. It may be a negative result if it supplies the required exclusion or control; a missing artifact is not usable. **R** requires a reviewed outcome, including a documented blocked/inconclusive one; the dependent task must adapt and cannot invent the missing result. A hard scientific prerequisite always takes precedence over a scheduling arrow. The plan's W6 review can record blocked work without changing it into a completed scientific result.

### What constitutes an iteration

One bounded question, one accountable owner, one frozen prediction/protocol before the result, and one decision. Read the upstream repository's AGENTS, open unresolved tasks/questions before work, reserve identifiers using its native conventions and keep original claim statements immutable. Never overwrite another contributor's branch. Use the existing release procedures, including owner authorization for changed formulations and releases; local DESSERT work receives patches rather than unsolicited overwrites. Do not change upstream pins or seals from the lab index. Follow non-recursive submodule checkout and provenance rules.

Each handoff includes:
```text
task_id / owner_repo / upstream_question_id / upstream_claim_ids
commit_sha / submodule_pins / source_DOI_or_path / reading_level
model_id / parent_ids / actual_mutation_depth / assumptions / units / scheme
observable / domain_of_validity / input_hashes / covariance_source_ids
protocol_hash / frozen_prediction / controls / command / environment / seed
outputs / uncertainty / residuals / failure_modes / runtime / memory
verdict / reviewer / next_question / blocked_reason / usable_artifacts
```
The owner of a number is its source record; central coordination cites it instead of copying and independently editing it. Only independently collected data or implementations count as independent checks. Reruns of the same solver are reproducibility, not independent replication. Publicly available outcomes are not genuine blind holdouts for LLMs.

### Priority and resource management

First reserve a small wave for the exact no-go review (T01/T03), the SEED/DESSERT/AVED matching chain (H01/H02/V01) and one real GERG baseline (G01/G02). In parallel initialize the minimal PRISM R00/R01 and typed exchange contract, then proceed only as justified. A1 is a candidate theorem, not an accepted upstream claim. The other A2/A3 proofs can be audited separately without interfering with A1.

Prioritize scientific questions by expected discrimination per cost, not by probability of a positive result. For candidates with calibrated probabilistic models, use expected information gain about the stated competing models conditional on existing data, divided by total cost (with sensitivity to priors). Otherwise use an explicit qualitative order: hard blocker → cheap falsifier → independent prediction → expensive speculation. Do not invent bit estimates. Review blocked tasks, preserve diversity and use matched negative controls. Run no GPU work until CPU reference, correctness and profiling justify it. Initial coordination proposal: at most three active scientific workstreams at once, one write owner per repository, at most five bounded agent packets per wave, independent reviewers, and no new simulator where an existing solver suffices. Actual compute caps belong in each preregistration. The 16-core/128-GB/RTX 3070 Ti target is a capacity target, not a measured benchmark.

### Exit and stopping rules

A result may be closed positive, closed negative or closed inconclusive within its explicitly scoped question. Park a task if no admissible discriminating observation exists, the physical inputs are unavailable, it repeats a known result without purpose, exceeds budget or depth, or an author decision is required. A negative scientific closure requires actual evidence; missing data are BLOCKED, never a measured zero. A new model must meet applicable mathematical consistency, reference recovery, empirical limits, uncertainty/complexity controls and independent review. Do not stop all work when a hypothesis fails; carry the exclusion forward. Do stop a descendant that requires a missing positive artifact.

### Fixed campaign accounting

All tasks in the initial graph are planned, not started by this documentation pass. Count reviewed task closures (positive, negative or inconclusive with evidence; setup tasks require their actual deliverables) against the frozen baseline; report BLOCKED, PARKED, failed gate, and superseded separately. Track dynamic graph additions as a second denominator and do not inflate initial progress. PRISM keeps R00–R11 and FRACTALS keeps P00–P12 separately; neither advances because a master task is written. Report an actual test run only when executed. Track publications independently of graph progress.

## Immediate execution queue

| Order | Work packet | Deliverable |
|---|---|---|
| 0 | L00 | Check source pins, current open tasks, author decisions, previously closed studies. |
| 1A | T01 → T03 | Independent candidate no-go review; accept, narrow or reject. |
| 1B | H01 → H02; V01 in parallel | Matched threshold/criticality ledger and independent AVED baseline. |
| 1C | G01 → G02 | M31 component-ambiguity audit against fixed alternatives. |
| 2 | P01 → P02; I01 → I02/M02 | PRISM toy QCD reproduction and real-data readiness; typed provenance controls. |
| 3 | B01 → B02/B03; F01 → F02/F03 | First verified matter transition and CPU coarse-graining. |
| 4 | T05/O02/T06, H03/H05, P03/P04, G03/C04 | Extend only after required gates; choose one question per iteration. |
| 5 | X01–X05 | Cross-programme discriminators and scoped tests, not speculative unification. |
| 6 | Z01–Z04 | Independent review, bounded publication proposals, new queue only from evidence. |

The initial proof task does not need new experiments or CUDA. The observational and criticality fronts do not wait for a general solution to time or gravity. The optional origins lane and computation support are not prerequisites for a physics manuscript. Historical timing work in time-matters-paradox-studies is maintained on its existing queue: reopen its LVD reference calibration only when missing evidence or a new bounded test warrants it. Do not invent a research iteration for a dormant, software-only or tooling repository simply to advance the master count.

## Full task ledger

U = usable artifact; R = reviewed outcome. Each task is a proposal to the named repository, not a replacement for its native question identifiers. A task may split into several independently preregistered upstream iterations; its physical mutations still obey D6.

### W0 — Freeze evidence and work ownership

| ID | Owner | Prerequisites | Work and acceptance | Stop / limitation |
|---|---|---|---|---|
| L00 | [clickbytes](https://github.com/clickbytes/clickbytes) | — | **Freeze the campaign manifest.** Read the lab audit, ALIGNMENT, QUEUE, CONSISTENCY and current upstream records. Pin revisions and identify shared evidence, existing tasks, author decisions and local-only work. **Deliverable:** Versioned inventory of questions, source hashes, evidence owners, duplicate keys and blocked items; reconcile branch state before opening tasks. | No silent promotion of old findings; missing or inaccessible sources remain explicitly blocked. |

### W1 — Parallel baseline and proof reproduction

| ID | Owner | Prerequisites | Work and acceptance | Stop / limitation |
|---|---|---|---|---|
| T01 | [time-matters](https://github.com/clickbytes/time-matters) | L00 (U) | **Reproduce the existing no-go.** AUDIT-A1: inspect D1-074/082/127 and D1-077; independently derive half-trace and analytic premises, replay the existing exact tests. **Deliverable:** Reproduction report with assumptions and minimal proof; classify any discrepancy. | Do not generalize if the source proof or model conventions cannot be reproduced. |
| T02 | [time-matters](https://github.com/clickbytes/time-matters) | L00 (U) | **Reproduce the two other proof candidates.** AUDIT-A2/A3: reproduce D5-009 Pauli support counting and D1-002 Jacobi integral; distinguish restricted readings and path-based clocks. **Deliverable:** Two separate proof audits, positive and negative controls. | Do not treat clock period counting as the Jacobi-time estimator or the selected readings as all tensor factorizations. |
| H01 | [SEED](https://github.com/clickbytes/SEED) | L00 (U) | **Freeze the four criticality formulations.** Reconcile F1-end, F2-end, tangency and AVED V2/V3; classify each sealed row by assumptions and input scheme. Read ALIGNMENT section 8 before repeating old work. **Deliverable:** Definition and prediction ledger with top-mass scheme, matching, α_s, loop order and precise thresholds. | No silent changes to sealed rows or adoption of O4. Keep owner's choices separate. |
| O01 | [SPECIAL-THEORY-OF-OBJECTIVITY](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY) | L00 (U) | **Audit exact equivalences and physical postulates.** Extract D3/O6, E6 family, O4 and O5; separate transformations of all fields from new physical couplings; distinguish local/global closure and causal structure. **Deliverable:** Invariant/observable table and unresolved assumptions. Author decision packet for O4/O5 if still open. | A common scale is not evidence for evolving mass ratios; no arbitrary curvature removal. |
| I01 | [MATTER](https://github.com/clickbytes/MATTER) | L00 (U) | **Freeze provenance and representation contract.** Reuse MATTER's existing ledger and C-0033; coordinate with SEED-G and PRISM on state identity, source IDs, equivalence, loss and covariance; avoid a new core. **Deliverable:** Minimal interchange schema and two verified round-trip fixtures. | Do not count duplicate measurements, imported proofs or different names for identical models as new evidence. |
| P01 | [PRISM](https://github.com/clickbytes/PRISM) | L00 (U) | **Finish PRISM R00.** Read AGENTS, ROADMAP, protocol and pinned modules; integrate validated research-boilerplate or record a compatible migration; verify environment and licences. **Deliverable:** Reproducible CPU environment, record validation, source ledger, frozen R01 fixture and data split. | Do not claim solver or data validation from documentation. Use actual source covariance or mark unavailable. |
| G01 | [GERG](https://github.com/clickbytes/GERG) | L00 (U) | **Freeze M31 reconstruction audit.** Read C-0024, C-0062/64/67/69 and source records; freeze footprint, selection, gas/dust model, line-component rules and external validation split. **Deliverable:** Dataset manifest and baseline reproducing the declared 45-cell comparison. | No post hoc component selection presented as blinded evidence. |
| R01 | [TRUTH](https://github.com/clickbytes/TRUTH) | L00 (U) | **Establish acquisition and calibration baselines.** Reproduce archival extraction and synthetic line recovery; separate source, instrument response, noise and processing; match photons, time and aperture. **Deliverable:** Forward observation contract, independent injected fixtures, uncertainty budget and matched-resource benchmark. | No FTL claim, no performance gain from a changed resource budget. |
| B01 | [BABE](https://github.com/clickbytes/BABE) | L00 (U) | **Align typed matter regimes.** Read BABE 8D+F, NICEIL seven domains and FRACTALS state contract; distinguish particle/state/population and actual scale; define missing/inapplicable values. **Deliverable:** Typed transition and conservation contract for one small nuclear/atomic case. | No additional spacetime dimension from the number of descriptors; no exact microscopic recovery from a coarse state. |
| C01 | [ASAP](https://github.com/clickbytes/ASAP) | L00 (U) | **Freeze the inverse-time question.** Read INVERSE-TIME, RADIAL-TOMOGRAPHY and I-0003/I-0004; identify age, formation, cosmology, transport and selection variables. **Deliverable:** Baseline and explicit equivalent histories; identify independent observables needed. | Age-only or redshift-only recovery cannot be assumed. |
| F01 | [FRACTALS](https://github.com/clickbytes/FRACTALS) | L00 (U) | **Freeze R00 and engineering P00.** Read MASTER_SPEC, STATE_8D, SCALE_BRIDGES, ENGINE, BENCHMARKS and existing graph; verify CPU build and planned interfaces before CUDA. **Deliverable:** One CPU-only reference work package, unit/conservation tests, explicit error metric and resource cap. | No performance or research result before implementation; do not force fractal morphology. |
| A01 | [recurrent-abiogenesis](https://github.com/clickbytes/recurrent-abiogenesis) | L00 (U) | **Map the independent origins evidence.** Coordinate fate-of-carbon, half-life-3, lifeform-wannabies and supplement; identify the measured unit, source independence, what is missing and which steps could falsify the hypothesis. **Deliverable:** Pinned evidence table separating a vessel measurement, material provenance, organization and independently arising lineage. | No natural independent origin inferred from age, morphology or laboratory analogy alone. |

### W2 — First independent verifications

| ID | Owner | Prerequisites | Work and acceptance | Stop / limitation |
|---|---|---|---|---|
| T03 | [time-matters](https://github.com/clickbytes/time-matters) | T01 (U) | **Review the proposed analytic generalization.** Read lab UNIVERSAL-CLOCK-NO-GO.md; independent adversary checks entire continuation, identity theorem, complex simple root, normalization and witness. Literature search across walks and periodic dispersions. **Deliverable:** Accept, narrow or reject the exact candidate; reproduce D1-127 as special case and continuum/degenerate escape controls; reserve upstream ID only through normal workflow. | No claim of priority from a failed search; D1-077 stays open unless its entire stated class is settled. |
| T04 | [time-matters](https://github.com/clickbytes/time-matters) | T02 (U) | **Assess publishable scope of D5-009 and D1-002.** Compare subsystem-locality literature and duality counterexamples; derive numerical path-clock sensitivity with endpoint/turning-point controls; separate two manuscript questions. **Deliverable:** Independent verification and literature ledger for each candidate; classify known, reformulation or potentially new. | Reject claims extending to all quantum subsystem choices or all physical clocks. |
| H02 | [dessert](https://github.com/clickbytes/dessert) | H01 (U) | **Resolve remaining matching and threshold dependencies.** Check ALIGNMENT §8: matching discrepancy explained in kind, four-loop treatment and local patches may remain. Reproduce published benchmark at identical scheme/inputs; inspect owner's local branch only with access. **Deliverable:** Validated transfer/matching artifact with numeric tolerance, loop order and discrepancy budget; or explicitly scoped failure report. Deliver patch to owner rather than overwrite local work. | Do not repeat closed P18/P17 searches without new evidence. No unlanded patch silently used as released result. |
| V01 | [AVED](https://github.com/clickbytes/AVED) | H01 (U) | **Freeze and reproduce V2 prediction baseline.** Read H-001 v1, C-0059, seals and addenda, lab PLAN and relevant tasks. Independently reproduce a small set of central-input slow-roll points; verify what is shared between solvers. **Deliverable:** Pinned baseline, uncertainty/assumption ledger, independent reference or documented discrepancy; read full relevant sources. | A grid is not a global uncertainty envelope. Keep predictions and subsequent addenda immutable. |
| P02 | [PRISM](https://github.com/clickbytes/PRISM) | P01 (U) | **Execute R01 QCD nullspace pilot.** Use research/R01-qcd/PROTOCOL.md: analytic and finite-difference Jacobians, SVD, kaon contrast, nonlinear residual, duplicate row, uncertainty controls. Keep toy and physical inputs separate. **Deliverable:** Reproducible matrices, scripts, rank checks, null vector, source uncertainty and verdict; baseline 4→5 rank only as toy result until real inputs. | No fake zeros, no empirical identification from measured kaon mass alone, no proof of a new mechanism. |
| I02 | [SEED-G](https://github.com/clickbytes/SEED-G) | I01 (U) | **Validate typed relation graph Q-0002/3.** Freeze bounded corpus and oracle; reproduce provenance of historical candidate/decoder, reject analogy treated as derivation and shared-source duplication. **Deliverable:** Validated relation classifications, known failure cases and decoder input ledger. | Do not infer a single root from graph connectivity or a shorter formula. |
| M02 | [MATTER](https://github.com/clickbytes/MATTER) | I01 (U) | **Test indistinguishable states and loss.** Reproduce C-0033 and selected lab cases; use declared observations, independent oracle and loss ledger; compare ordinary relational database/graph baseline. **Deliverable:** At least two scoped cross-domain benchmark cases and explicit lower-bound/ambiguity result. | Do not label external solver results as operations of MATTER's core. |
| G02 | [GERG](https://github.com/clickbytes/GERG) | G01 (U) | **Test the gas-depth ambiguity.** Freeze alternative component assignment and kinematic models before testing; independent tracer/region where available; compare uncertainty and out-of-sample residuals. **Deliverable:** Per-region identifiable/ambiguous map, quantified sensitivity to component rules, external test or BLOCKED. | No unique M31 depth where alternative components remain indistinguishable. |
| B02 | [NICEIL](https://github.com/clickbytes/NICEIL) | B01 (U) | **Resolve fit provenance and nuclear response.** Use Q-0006/I-0003 and FRDM2012/HFB-24 sources; audit exact fit membership before predictive tests; select an independent benchmark or retain descriptive result. **Deliverable:** Nuclear sensitivity interface, explicit source/fit membership and validity; conditional error model. | Do not relabel descriptive coverage as independent prediction; no invented mass-table membership. |
| F02 | [FRACTALS](https://github.com/clickbytes/FRACTALS) | F01 (U) | **Implement the smallest CPU control.** Run a local conservation-aware reference with refinement, restriction/prolongation and time-step convergence; record the actual P00/P01 gates. **Deliverable:** CPU FP64 tests, conservation ledger, error vs refinement and benchmark artifacts. | No GPU speedup claim or cross-scale extrapolation without parity and error controls. |
| C02 | [ASAP](https://github.com/clickbytes/ASAP) | C01 (U) | **Reproduce age-only counterexamples.** Reproduce source histories and known nulls, distinguish cosmological redshift and peculiar/gravitational shifts; test conditional age recovery with geometry. **Deliverable:** Explicit synthetic counterexamples and model-dependent identifiable observables. | No universal center, extent or age estimator from tracer ages alone. |
| A02 | [FORMULA-OF-LIFE](https://github.com/clickbytes/FORMULA-OF-LIFE) | A01 (U) | **Test the reproduction threshold.** Use R=r q τ, birth-death controls, founder influx, saturation and closed-setting definitions; coordinate origins-of-organization. Predeclare a measurable unit and drive-cut conditions. **Deliverable:** Independent simulation/reproduction and feasible measurement design; retain near-threshold ambiguity. | No assertion of self-maintenance from external supply; no transfer of this threshold to fundamental physics. |

### W3 — Bounded domain extensions and interfaces

| ID | Owner | Prerequisites | Work and acceptance | Stop / limitation |
|---|---|---|---|---|
| T05 | [time-matters](https://github.com/clickbytes/time-matters) | T03 (R), T01 (U) | **Map the remaining D1-077 escape classes.** Take the reviewed outcome, including negative result; catalogue non-entire mass, multiband, nonconical, discrete masses and approximate laws. Choose one class with justified physics and preregister it. **Deliverable:** One proof/counterexample or bounded failed search; exact versus approximate common-rate test. | Do not re-run the excluded class, do not claim all finite-range walks excluded. |
| O02 | [SPECIAL-THEORY-OF-OBJECTIVITY](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY) | O01 (U), T03 (R) | **Reconcile clock, energy and causal structure.** Use reviewed clock results only in their scope; compare D3 and O6 with equivalence-principle constraints and photon/vacuum curvature counterexamples. **Deliverable:** Commuting observation diagram, one explicit distinguishable alternative or proof of equivalence within scope. | No emergence of causal structure from common scale alone; no adoption of postulates without owner decision. |
| H03 | [AVED](https://github.com/clickbytes/AVED) | H02 (U), V01 (U) | **Test the two-field valley and prescriptions.** Independent two-field effective potential/matching check, V2 conditions, field-dependent scales, higher-order effects, trans-Planckian running sensitivity; read appropriate published references. **Deliverable:** Updated gate report and conditional prediction covariance, without altering seal; state which conclusions fail under matched alternatives. | If matching/gates fail, stop the dependent prediction chain, publish discrepancy. |
| H04 | [SEED](https://github.com/clickbytes/SEED) | H01 (U), H02 (R) | **Re-evaluate independent parameter reduction.** Use matching report if applicable; distinguish independent constraints from redundant endpoint conditions; compare multiple-root/known models; count hidden decoder parameters. **Deliverable:** Scoped parameter count, rank/uncertainty analysis and explicit still-undecided predictions. | No independent prediction from two equations that constrain the same combination; no global SEED claim. |
| P03 | [PRISM](https://github.com/clickbytes/PRISM) | P02 (U), B02 (R) | **Execute R02–R05 by domain.** Fermion RG sensitivities, nuclear binding, clock ratios and composition/EEP response. Use physical inputs only when fit membership, scheme and uncertainties are documented; otherwise stay toy or blocked. **Deliverable:** Separate domain Jacobians, nuisance and covariance manifests, known-rank controls and physically valid scope. | Do not assemble a global Fisher matrix from inconsistent schemes or unknown shared covariance. |
| G03 | [TRUTH](https://github.com/clickbytes/TRUTH) | G02 (R), R01 (U) | **Design a discriminating observation.** GERG identifies ambiguous cells; TRUTH compares independent tracer, resolution, signal/noise and calibration at matched cost. Distinguish proposed instrument from existing archived data. **Deliverable:** A feasible experiment/observation design with predicted contrasts, uncertainties and failure condition; if no independent data, label planned. | No new instrument claim from simulations; causal null unchanged. |
| B03 | [BABE](https://github.com/clickbytes/BABE) | B01 (U), B02 (R) | **Test one regime transition.** Use a sourced small case, e.g. carbon decay population or binding benchmark; track energy/charge/baryon bookkeeping and convergence with NICEIL. Use baseline where predictive nuclear inputs are unavailable. **Deliverable:** One independently checked cross-regime interface and loss/validity ledger. | Do not infer early galaxy formation from a local Newtonian parcel model. |
| F03 | [FRACTALS](https://github.com/clickbytes/FRACTALS) | F02 (U), M02 (U), B01 (U) | **Test information-preserving coarse graining.** Compare fine and coarse states with fixed observables, conditional ensemble refinement, conservation and error. Import a verified BABE/NICEIL fixture only if available. **Deliverable:** Scale-bridge benchmark with error vs resolution and ordinary non-fractal controls. | A hierarchy or tree data structure is not evidence of physical self-similarity. |
| I03 | [MATTER](https://github.com/clickbytes/MATTER) | I02 (U), M02 (U) | **Unify provenance interfaces, not theories.** Bridge SEED-G typed derivations and MATTER observations; test equivariance, source deduplication and exact equivalence vs finite-data blindness; no unnecessary shared core changes. **Deliverable:** Working bounded exchange adapter and negative cases, compared to straightforward baseline. | Do not force all projects into one representation when loss or assumptions differ. |
| A03 | [origins-of-organization](https://github.com/clickbytes/origins-of-organization) | A02 (R) | **Choose a controlled organization measurement.** Use candidate threshold and evidence gaps to design a transport/chemistry test with independent carbon or lineage provenance, not a search for a preferred answer. **Deliverable:** Preregistered simulation or feasible experimental packet with independent comparator. | No claim of origin without observing the required lineage-level event. |
| Q03 | [quasars](https://github.com/clickbytes/quasars) | C02 (R), B02 (R) | **Constrain early black-hole scenario assumptions.** Compare BABE C-0017 and quasar fuel/lifetime results; specify Eddington, seed mass, duty cycle and selection priors; reproduce known growth controls. **Deliverable:** Scope of excluded and allowed histories; identify data required to distinguish alternatives. | No inference of bounce, white hole or information recovery from a luminous phase. |

### W4 — Cross-scale and physical consistency

| ID | Owner | Prerequisites | Work and acceptance | Stop / limitation |
|---|---|---|---|---|
| T06 | [time-matters](https://github.com/clickbytes/time-matters) | T05 (R), O02 (U), B03 (R) | **Test composite energy and universal clock rates.** Use D1-073/100-series and D5-012 scope; compare rest/inertial/gravitational internal-energy operators, bound energy and stress with photon countercontrol. Do not equate classical trace with all gravity. **Deliverable:** One scoped composite model, exact calculation or counterexample, independently checked. | If the rate is assumed in the model, mark it as input rather than derived universality. |
| H05 | [AVED](https://github.com/clickbytes/AVED) | H03 (U), H04 (R) | **Test V3 generalization and predictive robustness.** Compare smooth residents with same tangency but different potentials, quantify c0/μ* and extra dependence; propagate matching and model uncertainties to joint n_s,r,running. **Deliverable:** Independent prediction envelope or counterexample, comparison with sealed assumptions and future measurement. | A failure narrows or refutes only the tested V2/V3 claim; do not postdict the data. |
| P04 | [PRISM](https://github.com/clickbytes/PRISM) | P03 (U), I03 (U) | **Execute R06–R09 on aligned observables.** Propagate joint covariance, separate physical gauge directions, compare scale-dependent identifiability at fixed metric/budget, design measurements via conditional information gain and null simulations. **Deliverable:** Joint information analysis and held-out selection benchmark; report rank, absolute information, prior sensitivity and cost separately. | Fisher entropy rank is not a monotone total-information measure or physical spacetime dimension. |
| O04 | [mass-confusion](https://github.com/clickbytes/mass-confusion) | O02 (U), P03 (R), H04 (R), C02 (U) | **Test one relative-scale anomaly.** Select one bounded model (neutron lifetime, recombination or another registered question); compare known alternative explanations, clock/EEP/BBN/CMB and applicable nuisance constraints. **Deliverable:** One falsifiable model with calibrated likelihood or known/out-of-reach verdict; independent data needed explicitly. | No simultaneous solution to multiple paradoxes inferred from a freely varying mass function. |
| C04 | [ASAP](https://github.com/clickbytes/ASAP) | C02 (U), G03 (R) | **Test conditional reconstruction and spectroscopy.** Combine formation/selection prior and independent tracers; involve ASAP-SPACE-FINGERPRINTS as a synthetic instrument benchmark only after its forward model is validated. Compare redshift-only, environment-only and joint model. **Deliverable:** Held-out reconstruction/calibration result, distinguish archival real data from mock atlas. | No claim of oxygen as life detection or unobserved present-state certainty. |
| F04 | [FRACTALS](https://github.com/clickbytes/FRACTALS) | F03 (U), P03 (R) | **Test actual multiscale laws.** Compare ordinary RG/crossovers, finite-size effects, QCD energy correlators and matched observations; use real covariance where available; test log-periodic alternatives with null/search controls. **Deliverable:** Scale-flow baseline, statistically calibrated comparison and explicit regime limits. | No fractality of geometry inferred from jet correlation exponents or a visual pattern. |
| N04 | [NOVA-X](https://github.com/clickbytes/NOVA-X) | F03 (R), P03 (R) | **Benchmark only an identified bottleneck.** Optional NOVA/NOVA-X, SENSILICA or other systems support: profile actual CPU baseline, compare task-specific backend at matched fidelity, including adapters, overhead, memory and reproducibility. **Deliverable:** Measured resource/fidelity table; no new backend unless it improves a specified metric. | Do not change physical assumptions or divert research for architecture novelty. Skip if no bottleneck. |
| T07 | [time-will-tell](https://github.com/clickbytes/time-will-tell) | T04 (R), O02 (U) | **Scope the quantum-randomness question.** Conditional on owner adoption: distinguish hidden phase models, contextuality, measurement, Bell constraints and selection of single outcomes; use Time Matters results as limited controls. **Deliverable:** Explicit testable model or documented reason to park; no new postulate assumed. | Do not claim Bell violation explained or definite outcomes selected by subsystem locality. |

### W5 — Cross-programme discriminators

| ID | Owner | Prerequisites | Work and acceptance | Stop / limitation |
|---|---|---|---|---|
| X01 | [PRISM](https://github.com/clickbytes/PRISM) | T06 (R), O04 (R), P04 (U) | **Cross-domain clock and scale identifiability.** Compare admissible energy-coupling and relative-scale models with clock, mass ratio and EEP constraints. Use exact quotient only when proved, and separate nuisance blind directions. **Deliverable:** Independent discriminating observable or no-identification theorem/negative result within a declared class. | A shared numerical correlation is not a physical common cause. |
| X02 | [SEED](https://github.com/clickbytes/SEED) | H05 (R), H04 (R), P04 (U) | **Test minimal shared mechanisms R10.** Compare common criticality/flavour mechanism with known FN/modular/portal and independent-sector baselines. Account for all continuous, discrete and decoder choices; reserve validation before selection. **Deliverable:** Independent prediction or negative compression result; record which part of H05 is usable. | Do not replace an excluded criticality model by fitted terms without new lineage and cost. |
| X03 | [TRUTH](https://github.com/clickbytes/TRUTH) | G03 (R), C04 (R), P04 (U) | **Cross-domain experiment selection.** Use physical observation maps and uncertainty to choose one feasible discrimination test; compare information gain vs random/cheapest and matched-resource acquisition. **Deliverable:** One frozen proposal with expected contrast, required precision, validation plan and feasible owner; or explicit impossibility. | No unverified material or detector provides new information outside the light cone. |
| X04 | [FRACTALS](https://github.com/clickbytes/FRACTALS) | F04 (U), B03 (U) | **Test a conservation-aware 8D+F bridge.** Import only validated interfaces and one scale law or a negative control; compare ordinary non-fractal coarse graining to candidate scaling, with fixed observables and loss. **Deliverable:** Scoped CPU benchmark, independent check and rejected/retained model record. | Do not claim universal eight-dimensional physics or galaxy-to-quark exact simulation. |
| X05 | [FORMULA-OF-LIFE](https://github.com/clickbytes/FORMULA-OF-LIFE) | A03 (R), A02 (R) | **Close a bounded organization question.** Combine validated threshold/control with actual independent evidence if available; otherwise state required experiment and identifiability limits. No proof of abiogenesis from simulation. **Deliverable:** Evidence or negative/blocked verdict, preserved history and one next falsifiable question. | Do not treat lack of data as a measured absence or a prediction as detection. |

### W6 — Independent review and consolidation

| ID | Owner | Prerequisites | Work and acceptance | Stop / limitation |
|---|---|---|---|---|
| Z01 | [time-matters](https://github.com/clickbytes/time-matters) | T03 (R), T04 (R), T05 (R), T06 (R) | **Independent mathematical manuscript review.** Review AUDIT-A1/A2/A3 independently, include explicit assumptions and counterexamples, verified novelty search and reproducible proofs. Separate manuscripts; author decides publication. **Deliverable:** Submission-ready scoped draft or reject/narrow decision; no claim of journal acceptance. | Do not delay a finished proof manuscript for unrelated unification. |
| Z02 | [AVED](https://github.com/clickbytes/AVED) | H05 (R), X02 (R) | **Conditional prediction paper decision.** Review AUDIT-A4: align definitions, validate uncertainty and matching, cite seals and addenda, distinguish prediction from measured confirmation; owner approval. **Deliverable:** Reproducible draft or negative report with decisive future observables. | Do not claim a discovered axion, solved vacuum energy or confirmed inflation model. |
| Z03 | [GERG](https://github.com/clickbytes/GERG) | G03 (R), X03 (R) | **Observation-led paper decision.** Review AUDIT-A5 on independent data, calibrated uncertainty, component ambiguity and selection; document all inaccessible inputs. **Deliverable:** Scoped data-driven draft or clearly limited negative reconstruction result. | No unique 3D map from unresolved projections. |
| Z04 | [clickbytes](https://github.com/clickbytes/clickbytes) | X01 (R), X02 (R), X03 (R), X04 (R), X05 (R) | **Consolidate cross-programme research.** Review AUDIT-A6, dependency/evidence duplicates and failures. Assess each hypothesis independently and queue only the best remaining discriminators. No global proof from aggregate progress. **Deliverable:** Dated campaign report with owner handoffs, resolved and blocked tasks, fixed-roadmap completion and candidate next graph. | Do not make the review queue a physical proof. Negative results count; blocked nodes stay visibly blocked. |

## Ownership and non-duplication matrix

| Function | Owner | What the others import |
|---|---|---|
| Analytic clock/dispersion proofs | time-matters | Exact statement, domain, assumptions and counterexamples |
| Representation equivalence and geometry | SPECIAL-THEORY-OF-OBJECTIVITY | Proved transformation and physical deviations, not inferred common units |
| High-energy constants and FOUNDATION | SEED | Definition, input scheme, prediction history |
| Thresholds and resident EFTs | DESSERT | Matching, uncertainty, negative models; local patches distinguished |
| Scalar criticality and sky | AVED | V2/V3 predictions, independent validation and seals |
| Relative mass-scale anomaly | mass-confusion | One specified physical model and constraints |
| Nuclear response | NICEIL | Fit membership, measured/derived response, validity |
| Matter population and transformations | BABE | Verified interface, conservation and scope |
| Multiscale engine and scale law | FRACTALS | Benchmarks, loss, controlled scaling; engineering vs science |
| Identifiability and experiment ranking | PRISM | Covariance-aware sensitivity, blind directions and proposed discriminators |
| Relations and provenance | MATTER / SEED-G | Context, typed implications, exact equivalence and loss; no hidden solver |
| Observation reconstruction | GERG / ASAP | Forward model, identifiable region and selection/covariance |
| Instrument and causal tests | TRUTH | Calibration, equal-resource comparison, causal controls |
| Historical timing / randomness | time-matters-paradox-studies / time-will-tell | Scope of existing timing result; quantum branch requires its own test |
| Early structures | quasars / BABE | Growth assumptions, negative scenarios and observations |
| Origin and organization | recurrent-abiogenesis cluster / FORMULA-OF-LIFE | Independent evidence and bounded thresholds; separate scientific lane |
| Execution/tooling | NOVA / NOVA-X / SENSILICA / research-boilerplate | Tested software and provenance, only where needed |

## Success condition for the master programme

Do not define success as proving one SEED, an eight-dimensional universe or a single theory. A successful iteration resolves a question with sound evidence and a decision. A successful campaign may produce a restricted no-go theorem, a better predictive interval, a sharper observation, a verified equivalence, or a falsified common-root hypothesis. Only independent empirical predictions and applicable physics can support a new physical mechanism.

The first candidate for independent review remains the analytic no-go extension. The exact general finite-range question D1-077 remains open. The next steps in any repository are proposals, to be reconciled with its current records and owner decisions. This plan has not executed a scientific experiment, changed upstream claims, installed code or modified submodule pins.

## Graph inventory

Frozen baseline: **53 planned tasks**, **91 dependency edges**, seven planning waves (W0–W6), 10 lanes. Graph checks performed at creation: unique identifiers, existing parents, strictly increasing wave on every dependency, no directed cycles by construction. These are structural checks only; scientific acceptance gates have not been run.

## 2026-12-15: Middle Ground / Pressure research intake

[Cross-repository handoff and revision index](MIDDLE_GROUND_HANDOFF.md) records synthetic results, counterexamples, artifact hashes, owners, pending integration and next tests. It does not update generated findings or activate new graph gates.

[Physical property inheritance and emergence](PROPERTY_INHERITANCE.md) adds the relativistic, radio and finite-state controls, with commit-pinned evidence and per-repository integration status. Scientific acceptance remains a separate decision.
