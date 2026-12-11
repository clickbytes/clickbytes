# MASTER GRAPH — full task view

53 planned tasks, 91 directed prerequisite edges. Solid U edges require a usable reviewed artifact; dashed R edges require a reviewed outcome, including an explicit blocked or negative outcome where the dependent task can adapt. The seven columns are scheduling waves, not physical mutation depth. See the [full plan](MASTER_GRAPH_PLAN.md) and [machine-readable graph](MASTER_GRAPH.json). No task is marked complete by this visualization.

```mermaid
flowchart LR
  subgraph W0["W0 — Freeze evidence and work ownership"]
    direction TB
    L00["L00 · clickbytes<br/>Freeze the campaign manifest"]
  end
  subgraph W1["W1 — Parallel baseline and proof reproduction"]
    direction TB
    T01["T01 · time-matters<br/>Reproduce the existing no-go"]
    T02["T02 · time-matters<br/>Reproduce the two other proof candidates"]
    H01["H01 · SEED<br/>Freeze the four criticality formulations"]
    O01["O01 · SPECIAL-THEORY-OF-OBJECTIVITY<br/>Audit exact equivalences and physical postulates"]
    I01["I01 · MATTER<br/>Freeze provenance and representation contract"]
    P01["P01 · PRISM<br/>Finish PRISM R00"]
    G01["G01 · GERG<br/>Freeze M31 reconstruction audit"]
    R01["R01 · TRUTH<br/>Establish acquisition and calibration baselines"]
    B01["B01 · BABE<br/>Align typed matter regimes"]
    C01["C01 · ASAP<br/>Freeze the inverse-time question"]
    F01["F01 · FRACTALS<br/>Freeze R00 and engineering P00"]
    A01["A01 · recurrent-abiogenesis<br/>Map the independent origins evidence"]
  end
  subgraph W2["W2 — First independent verifications"]
    direction TB
    T03["T03 · time-matters<br/>Review the proposed analytic generalization"]
    T04["T04 · time-matters<br/>Assess publishable scope of D5-009 and D1-002"]
    H02["H02 · dessert<br/>Resolve remaining matching and threshold dependencies"]
    V01["V01 · AVED<br/>Freeze and reproduce V2 prediction baseline"]
    P02["P02 · PRISM<br/>Execute R01 QCD nullspace pilot"]
    I02["I02 · SEED-G<br/>Validate typed relation graph Q-0002/3"]
    M02["M02 · MATTER<br/>Test indistinguishable states and loss"]
    G02["G02 · GERG<br/>Test the gas-depth ambiguity"]
    B02["B02 · NICEIL<br/>Resolve fit provenance and nuclear response"]
    F02["F02 · FRACTALS<br/>Implement the smallest CPU control"]
    C02["C02 · ASAP<br/>Reproduce age-only counterexamples"]
    A02["A02 · FORMULA-OF-LIFE<br/>Test the reproduction threshold"]
  end
  subgraph W3["W3 — Bounded domain extensions and interfaces"]
    direction TB
    T05["T05 · time-matters<br/>Map the remaining D1-077 escape classes"]
    O02["O02 · SPECIAL-THEORY-OF-OBJECTIVITY<br/>Reconcile clock, energy and causal structure"]
    H03["H03 · AVED<br/>Test the two-field valley and prescriptions"]
    H04["H04 · SEED<br/>Re-evaluate independent parameter reduction"]
    P03["P03 · PRISM<br/>Execute R02–R05 by domain"]
    G03["G03 · TRUTH<br/>Design a discriminating observation"]
    B03["B03 · BABE<br/>Test one regime transition"]
    F03["F03 · FRACTALS<br/>Test information-preserving coarse graining"]
    I03["I03 · MATTER<br/>Unify provenance interfaces, not theories"]
    A03["A03 · origins-of-organization<br/>Choose a controlled organization measurement"]
    Q03["Q03 · quasars<br/>Constrain early black-hole scenario assumptions"]
  end
  subgraph W4["W4 — Cross-scale and physical consistency"]
    direction TB
    T06["T06 · time-matters<br/>Test composite energy and universal clock rates"]
    H05["H05 · AVED<br/>Test V3 generalization and predictive robustness"]
    P04["P04 · PRISM<br/>Execute R06–R09 on aligned observables"]
    O04["O04 · mass-confusion<br/>Test one relative-scale anomaly"]
    C04["C04 · ASAP<br/>Test conditional reconstruction and spectroscopy"]
    F04["F04 · FRACTALS<br/>Test actual multiscale laws"]
    N04["N04 · NOVA-X<br/>Benchmark only an identified bottleneck"]
    T07["T07 · time-will-tell<br/>Scope the quantum-randomness question"]
  end
  subgraph W5["W5 — Cross-programme discriminators"]
    direction TB
    X01["X01 · PRISM<br/>Cross-domain clock and scale identifiability"]
    X02["X02 · SEED<br/>Test minimal shared mechanisms R10"]
    X03["X03 · TRUTH<br/>Cross-domain experiment selection"]
    X04["X04 · FRACTALS<br/>Test a conservation-aware 8D+F bridge"]
    X05["X05 · FORMULA-OF-LIFE<br/>Close a bounded organization question"]
  end
  subgraph W6["W6 — Independent review and consolidation"]
    direction TB
    Z01["Z01 · time-matters<br/>Independent mathematical manuscript review"]
    Z02["Z02 · AVED<br/>Conditional prediction paper decision"]
    Z03["Z03 · GERG<br/>Observation-led paper decision"]
    Z04["Z04 · clickbytes<br/>Consolidate cross-programme research"]
  end
  L00 -->|U| T01
  L00 -->|U| T02
  L00 -->|U| H01
  L00 -->|U| O01
  L00 -->|U| I01
  L00 -->|U| P01
  L00 -->|U| G01
  L00 -->|U| R01
  L00 -->|U| B01
  L00 -->|U| C01
  L00 -->|U| F01
  L00 -->|U| A01
  T01 -->|U| T03
  T02 -->|U| T04
  H01 -->|U| H02
  H01 -->|U| V01
  P01 -->|U| P02
  I01 -->|U| I02
  I01 -->|U| M02
  G01 -->|U| G02
  B01 -->|U| B02
  F01 -->|U| F02
  C01 -->|U| C02
  A01 -->|U| A02
  T03 -. R .-> T05
  T01 -->|U| T05
  O01 -->|U| O02
  T03 -. R .-> O02
  H02 -->|U| H03
  V01 -->|U| H03
  H01 -->|U| H04
  H02 -. R .-> H04
  P02 -->|U| P03
  B02 -. R .-> P03
  G02 -. R .-> G03
  R01 -->|U| G03
  B01 -->|U| B03
  B02 -. R .-> B03
  F02 -->|U| F03
  M02 -->|U| F03
  B01 -->|U| F03
  I02 -->|U| I03
  M02 -->|U| I03
  A02 -. R .-> A03
  C02 -. R .-> Q03
  B02 -. R .-> Q03
  T05 -. R .-> T06
  O02 -->|U| T06
  B03 -. R .-> T06
  H03 -->|U| H05
  H04 -. R .-> H05
  P03 -->|U| P04
  I03 -->|U| P04
  O02 -->|U| O04
  P03 -. R .-> O04
  H04 -. R .-> O04
  C02 -->|U| O04
  C02 -->|U| C04
  G03 -. R .-> C04
  F03 -->|U| F04
  P03 -. R .-> F04
  F03 -. R .-> N04
  P03 -. R .-> N04
  T04 -. R .-> T07
  O02 -->|U| T07
  T06 -. R .-> X01
  O04 -. R .-> X01
  P04 -->|U| X01
  H05 -. R .-> X02
  H04 -. R .-> X02
  P04 -->|U| X02
  G03 -. R .-> X03
  C04 -. R .-> X03
  P04 -->|U| X03
  F04 -->|U| X04
  B03 -->|U| X04
  A03 -. R .-> X05
  A02 -. R .-> X05
  T03 -. R .-> Z01
  T04 -. R .-> Z01
  T05 -. R .-> Z01
  T06 -. R .-> Z01
  H05 -. R .-> Z02
  X02 -. R .-> Z02
  G03 -. R .-> Z03
  X03 -. R .-> Z03
  X01 -. R .-> Z04
  X02 -. R .-> Z04
  X03 -. R .-> Z04
  X04 -. R .-> Z04
  X05 -. R .-> Z04
```
