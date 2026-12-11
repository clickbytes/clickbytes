# MIDDLE GROUND — 8D+F Universe Explorer

**Version:** 0.1.0 / exploratory demonstrator · **Status:** mathematical and interface prototype, not a physical theory.  
**Purpose:** visualize an eight-domain relational state at different scales and separate simulation time, proper time, and renormalization-like scale flow.  
**Mutation depth:** ≤ 6 (FAFO genealogy); visual hierarchy depth is a separate setting.

## 0. Question and boundary

Can matter and geometry be described as effective representations of a common multiscale relational structure? A recursive renderer is not evidence that the Universe is fractal. Eight domains are not eight spacetime dimensions. No claim is made about a microscopic law, an absolute velocity, a new field, a fundamental seed, or new measurements. The implemented model deliberately distinguishes exact special-relativistic kinematics, a chosen linear scale-flow model, and a synthetic hierarchical geometry.

## 1. Architecture / dependency graph

```mermaid
flowchart TD
  D0["D0 Reference contracts: SR, 8D domain schema, units, seed"]
  D0 --> D1A["D1 Exact clock & dispersion baseline"]
  D0 --> D1B["D1 Dimensionless scale-flow model"]
  D0 --> D1C["D1 Recursive geometry / seed"]
  D1B --> D2A["D2 Eight coupled observables"]
  D1C --> D2B["D2 Hierarchy + projection + depth"]
  D1A --> D2C["D2 Integrate t and proper time tau"]
  D2A --> D3A["D3 Coupling matrix, scale chart, state projection"]
  D2B --> D3B["D3 Orbit, pan, zoom, selected node"]
  D2C --> D3C["D3 Clock comparison and phase"]
  D3A --> D4A["D4 Independent synthetic time evolution"]
  D3B --> D4A
  D3C --> D4A
  D4A --> D5A["D5 Objectivity representation: phase / scale product"]
  D4A --> D5B["D5 Relativity representation: spacetime / interval"]
  D5A --> D6["D6 Compare observables, limits and provenance"]
  D5B --> D6
  D6 --> V["TRUTH-style verification: analytic controls, uncertainty, negative results"]
```

This is an implementation dependency DAG. It is not a derivation of physical law. FAFO's separate mutation DAG uses `depth(child) = 1 + max(depth(parents))`, no resetting or renaming to avoid the cap. Validation, literature import and rendering do not consume mutation depth. Physical hypotheses may be rejected before depth 6.

## 2. State contract

| Domain | Symbol | Later physical payload | V0.1 payload |
|---|---|---|---|
| Geometry | G | metric, curvature, distance, spectral and Hausdorff dimension | dimensionless signed deviation x_G |
| Causality | C | partial order, characteristics, retarded response | x_C |
| Quantum | Q | density operator, correlations, relative phase | x_Q |
| Energy & momentum | P | four-momentum, stress-energy, invariant mass | x_P |
| Matter | M | particles, nuclear/atomic populations, composition | x_M |
| Interactions | I | Lagrangian, coupling constants, reaction channels | x_I |
| Thermodynamics | T | temperature, pressure, entropy, EOS | x_T |
| History | K | transitions, rates, proper-time histories | x_K |

The eight toy observables are **not measured physical quantities**. A later model needs typed unit-aware payloads, physical solvers, uncertainty, validity regime and provenance. BABE's actual 8D+F is a descriptive framework, not the same schema; NICEIL has seven documented domains. Map each explicitly, do not overwrite either.

## 3. Mathematical models and three independent axes

- `t`: simulation coordinate time, in illustrative seconds; integrate only while running, with `dt = wall_dt * timescale`. Clamp the real-frame step to prevent tab-resume jumps. Pause freezes the model; changing a slider while paused is an explicit parameter edit.
- `tau`: proper time of a model clock in piecewise inertial motion, `dτ = dt * sqrt(1 - beta²)`. Changes in velocity are idealized instantaneous changes between inertial segments; no acceleration field or trajectory solver.
- `s = ln(ell/ell_ref)`: independent logarithmic description scale. `ell_ref` is unspecified; no conversion to metres, cosmological time or energy without a matching model.
- For a free electron of rest energy `q = 0.51099895 MeV`, `gamma=1/sqrt(1-beta²)`, `E=gamma*q`, `pc=gamma*q*beta`, `E²-(pc)²=q²`. Phase accumulated on the timelike path is `-q τ / ħ`; count cycles as `q τ/h`. The displayed normalized clock dial uses one cycle per simulated second, not a directly readable Compton clock. Free-electron phase is not itself an observable absolute phase. Compare actual clock rates only through relative phase or transition frequencies.
- Scale re-expression: `m' = m/Omega`, `dτ' = Omega dτ`; product `m' dτ' = m dτ`. This is a representational control on free-particle action, not equivalence of complete Objectivity and GR, not a physical mass change.

### Chosen eight-mode scale model

`x = Q z` with the normalized real Walsh-Hadamard basis `Q` (8×8 orthogonal). Four 2×2 blocks have `A_k = [[a_k, -w_k],[w_k,a_k]]`. The seed sets the initial modal values `z0`; the parameters `alpha`, `omega` choose the block rates with fixed offsets/factors, shown in the UI. Thus `A = Q blockdiag(A_k) Q^T` is a real coupled 8×8 matrix, `dx/ds = A x`. Evaluate the exact exponential using the four rotations, not a numerical integrator. Each block `z_k(s,t) = exp(a_k*s) R(w_k*s + nu_k*t) z_k(0)`, where `nu_k = (0.12 + 0.07*k) rad/s` if synthetic time dynamics are enabled, otherwise zero. This independent time generator commutes with the scale generator by construction; it has no derived physical meaning. Domain scores are signed deviations around a toy fixed point at zero. Never clamp the mathematical result to fit the chart; rescale the display axes. Frequency ratios are arbitrary controls, not physical constants.

### Geometry controls (distinct objects)

- Generate a seeded recursive branching hierarchy, with branch count B, contraction r, depth h≤6, and positions in R³. Node count `(B^(h+1)-1)/(B-1)` for B>1. Each child has its own direction and display radius shrinking with level. Color by computed domain values at `s + level ln(r)`; child perturbations are deterministic synthetic heterogeneity.
- The 3D hierarchy is a visual graph, not reconstructed spacetime. The state-space view uses the first three normalized domain components G,C,Q; it is a projection of toy state values, not the actual geometry of 8D space.
- `D_proxy = ln(B)/ln(1/r)` is an ideal similarity exponent for a non-overlapping iterated self-similar construction; the drawn hierarchy need not meet that condition. Do not equate it with a measured Hausdorff dimension or spacetime dimension.
- Optional independent smooth interpolation `D_eff(s)=D_UV+(4-D_UV)/(1+exp(-q_s*s))`. This is a hypothetical dimension-of-volume scaling profile with IR target 4, not a measured fractal dimension or evidence of dimensional flow. Display both quantities separately.

## 4. UI modules

1. Header: model version, play/pause, step/reset, deterministic seed, explicit synthetic status.
2. Clock row: t, τ, γ, time multiplier, e− energy and phase. Step changes time by 1 simulation second, independent of slider. Reset resets both clocks and keeps current settings; default reset restores settings too. Velocity is relative to the reference frame.
3. Main viewport: 3D hierarchy and 3D state projection; drag to orbit, wheel/pinch-equivalent browser controls for zoom, fit camera, select nearest visible node. Depth, branching, contraction and seed are independent controls. Layer colors and moving highlights are visualization aids, not causal signal trajectories.
4. Eight-domain radar / signed values and 8×8 actual matrix heatmap. Color scale centered at zero. Domain names and units explicit. Select domain for hierarchy color.
5. Scale chart: all eight calculated responses over a scale window; cursor at selected scale. Dimension chart: D_eff(s), D_proxy as separate text. Chart axes do not represent physical time.
6. Reference / Objectivity: Minkowski interval vs invariant phase, scale re-expression slider, numerical residuals, direct clock baseline; no assertion of a full correspondence.
7. Status/provenance: model vs measured, visible validation report, export current state JSON, reset seed and camera, no networking required.

## 5. Research mutation graph (after V0.1)

| Family | D1 | D2 | D3 | D4 | D5 | D6 | Owner / reference |
|---|---|---|---|---|---|---|---|
| A Phase | free phase | internal energy | coupling mutants | bound clocks | cross-species | held-out clock data | Time Matters |
| B Cones | free dispersion | published RG | interaction network | threshold/matching | common cone | sector constraints | Objectivity/TRUTH |
| C Binding | energy budget | nuclear/atomic inputs | inertial coupling | stress-energy | multiscale checks | composition prediction | NICEIL/BABE |
| D Geometry | causal order | relation graph | topology | reconstruct metric | continuum limit | independent geometry test | Time Matters/MATTER |
| E Matter | domain mapping | reference solvers | perturbations | reductions | scale-law tests | held-out regime | BABE/NICEIL |
| F Evidence | causal null | measured bounds | detector model | nuisance audit | blind test plan | verdict | TRUTH/ASAP |
| G Foundation | audit F1/F2/TAN/V2 | competing fixed points | field hypotheses | RG matching | parameter count | predictive test | SEED/DESSERT/AVED |
| H Equivalence | transformation rules | counterexamples | new structures | mapping proof | distinguishability | verdict | Objectivity/SEED-G |

Crossovers: A2+C2→X1 (D3), B3+D3→X2 (D4), C4+E4→X3 (D5), B4+G4→X4 (D5), F5+H5→X5 (D6), A5+C5+E5→X6 (D6), X2+X4→X7 (D6). The project does not assume any of these crossovers succeeds. First resolve the existing DESSERT/AVED instability-scale mismatch if high-energy predictions depend on it. Do not rerun known excluded Time Matters D1-127 families without a new reason.

## 6. Integration sequence and scientific acceptance gates

| Gate | Independent reference / check | Failure action |
|---|---|---|
| G0 | Exact schema, valid units, sources pinned, no hidden assumptions | reject malformed model |
| G1 | Seed reproducibility; depth cap; count formula; orthogonality; analytical scale derivatives vs finite difference | correct instrument |
| G2 | Exact SR control at beta=0, 0.6, 0.8, 0.99; phase/action invariance; split-time accumulation | correct clock baseline |
| G3 | Locality, symmetry, stability, conservation and domain validity of a physical candidate | reject or restrict candidate |
| G4 | BABE/NICEIL cross-scale mappings with explicit losses; no double counting of binding energy | revise adapter |
| G5 | TRUTH causal null and empirical bounds; calibration, uncertainties and nuisance parameters | reject or mark unresolved |
| G6 | Independent reproduction and held-out predictions vs known simpler models | no novelty claim without passing |

V0.1 implements the mathematical/UX controls G1–G2, not physical validation G3–G6. A PASS applies only to the scoped check. Later work must import actual solvers, covariance, measurements and physical coupling definitions before fitting anything. A fractal rendering, low-rank fit or log-periodic oscillation is not evidence of a universal physical root.

## 7. Source registry / integration targets

- BABE: https://github.com/clickbytes/BABE/blob/main/HYPOTHESIS.md — descriptive 8D+F, populations and effective laws.
- NICEIL: https://github.com/clickbytes/NICEIL/blob/main/NICEIL_MASTER_RESEARCH.md — seven domains and nuclear/atomic constraints.
- MATTER: https://github.com/clickbytes/MATTER/blob/main/HYPOTHESIS.md — typed relations, reduction loss and provenance.
- Time Matters: https://github.com/clickbytes/time-matters/blob/main/HYPOTHESIS.md — clock rates, binding, D1-065, D1-077 and D1-127.
- Objectivity: https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY — invariants, representational equivalence, O6.
- TRUTH: https://github.com/clickbytes/TRUTH/blob/main/docs/FRONTIER.md — causal and measurement nulls.
- SEED-G: https://github.com/clickbytes/SEED-G/blob/main/docs/DATA_MODEL.md — typed graph relations.
- SEED: https://github.com/clickbytes/SEED/blob/master/docs/foundation.md — distinguish F1/F2, tangency, V2; not derived by this prototype.
- DESSERT: https://github.com/clickbytes/dessert — high-energy matching and thresholds; AVED: https://github.com/clickbytes/AVED — conditional scalar tangency.
- Anber & Donoghue (2011): https://doi.org/10.1103/PhysRevD.83.105027 — emergent limiting speed; prior-art target, not a model used by the demo.

No repositories were modified. These are integration references, not executable submodules of this standalone page. All V0.1 inputs and display labels are explicitly synthetic except the standard free-particle reference equations and illustrative electron rest energy.

## V0.2 scale and visual resolution

- The root scale is entered as `d = log10(ell/ell_ref)` on `[-32,+32]`, in steps of 0.001. The equations still use `s = d ln(10)`. A contracting child follows `d_node = d + level log10(r)`, which can be below the root control's lower bound. Chart windows of 1, 4, 12, 24 or 64 orders stay inside the root range. These are relative, uncalibrated scales, not length in meters or a claimed physical validity interval.
- The eight curves show the root state; the optional second vertical line marks the selected node's scale, not its value. Charts sample by output pixel density and by the fastest mode. Signed logarithmic amplitude uses a linear neighborhood of zero and compresses the tails for display only. Linear amplitude remains available. The model's dimension profile saturates by construction at its UV/IR targets.
- The camera is independent of scale flow. It zooms toward the pointer, supports pan and can center a specific node. Canvas backing resolution adapts up to 4× per axis within pixel and dimension budgets.
- Hierarchy generation is breadth-first in V0.2. Increasing visual depth now preserves existing nodes, states and IDs within this version. The default has 1,093 nodes and the maximum is 9,841. V0.1 node IDs and seeded positions are not compatible with V0.2. This changes neither the chosen evolution law nor the FAFO genealogy cap.
