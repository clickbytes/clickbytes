# FRACTALS engineering task graph

From the project directory, run `python graph_task.py P00.01.1.spec` to print one assignment with its model ceiling, evidence inputs and applicable execution rule. Substitute any task ID. Check predecessor verdicts before assigning the packet.

Start with `P00.01.1.spec` in [graph-plan.json](graph-plan.json). Each row below groups related assignments. Dispatch one JSON node per agent, using its `agent` role and the graph's Luna High ceiling. [MASTERPROMPT.md](MASTERPROMPT.md) defines the scientific and engineering requirements.

Read scheduling dependencies from each node's `depends_on` array. List order has no scheduling meaning. For example, after `P10.01.close`, four agents can specify the four diagnostic controls independently. Phase gates collect the applicable §13 exit evidence and §15 benchmark reviews.

Give the agent its node, the relevant master-prompt section and evidence from its direct predecessors. Reserve its output path before dispatch. Include any node-specific domain contract or execution condition. Return the node ID, changed paths, reproduction command, expected and observed result, evidence path and verdict. Release dependents only after predecessor acceptance. Apply a documented device exception when its probe supports it. Use a separate agent instance for independent review.

## P00 — R00 infrastructure pilot

Entry gates: none. Exit criteria: MASTERPROMPT.md §13, P00.

| ID | Assignment and required observable result |
|---|---|
| P00.01 | Record HEAD and dirty paths |
| P00.02 | Probe compiler and CMake versions |
| P00.03 | Probe host RAM and device limits |
| P00.04 | Check existing R00 evidence against §14 |
| P00.05 | Freeze seed, finite range, tolerances, sizes and repetition budget |
| P00.06 | Build a CPU-only headless executable |
| P00.07 | Implement the exact integer control |
| P00.08 | Implement the independent serial FP64 reference |
| P00.09 | Check empty input |
| P00.10 | Check invalid input |
| P00.11 | Measure completed CPU work with a monotonic clock |
| P00.12 | Probe optional CUDA build and record availability |
| P00.13 | Run the bounded device transform if supported |
| P00.14 | Compare integer and FP outputs to CPU controls |
| P00.15 | Time synchronized kernel and transfers separately |
| P00.16 | Record transferred bytes and peak memory |
| P00.17 | Compute median and p95 from raw repetitions |
| P00.18 | Replay from archived manifest and compare hashes |

## P01 — Typed state

Entry gates: P00. Exit criteria: MASTERPROMPT.md §13, P01.

| ID | Assignment and required observable result |
|---|---|
| P01.01 | Define SI dimensions for one state record |
| P01.02 | Reject an incompatible unit |
| P01.03 | Represent unknown and inapplicable values distinctly |
| P01.04 | Map all eight domains to the §4 contract |
| P01.05 | Assign stable entity IDs |
| P01.06 | Round-trip a local position at extreme scale |
| P01.07 | Round-trip local time against its epoch |
| P01.08 | Reproduce seeded state |
| P01.09 | Round-trip a versioned snapshot |

## P02 — Direct gravity

Entry gates: P01. Exit criteria: MASTERPROMPT.md §13, P02.

| ID | Assignment and required observable result |
|---|---|
| P02.01 | Freeze a dimensioned circular two-body fixture |
| P02.02 | Compute the analytic period independently |
| P02.03 | Implement pairwise CPU acceleration |
| P02.04 | Check force magnitude and antisymmetry |
| P02.05 | Advance one integration step |
| P02.06 | Measure orbital phase error over one period |
| P02.07 | Measure energy drift |
| P02.08 | Measure momentum drift |
| P02.09 | Sweep timestep and report convergence |
| P02.10 | Compare optional GPU at matched error |
| P02.11 | Export a deterministic dated scene |

## P03 — Sparse gravity

Entry gates: P02. Exit criteria: MASTERPROMPT.md §13, P03.

| ID | Assignment and required observable result |
|---|---|
| P03.01 | Freeze a bounded direct-force oracle dataset |
| P03.02 | Build a sparse spatial tree |
| P03.03 | Verify cell mass aggregation |
| P03.04 | Evaluate one opening criterion |
| P03.05 | Sweep opening angle against direct forces |
| P03.06 | Measure time versus particle count |
| P03.07 | Record peak memory and feasible size |

## P04 — Refinement and restart

Entry gates: P03, P01. Exit criteria: MASTERPROMPT.md §13, P04.

| ID | Assignment and required observable result |
|---|---|
| P04.01 | Assign one owner per physical contribution |
| P04.02 | Split one cell and check totals |
| P04.03 | Merge children and check roundtrip |
| P04.04 | Check boundary flux balance |
| P04.05 | Synchronize two local timesteps |
| P04.06 | Compare checkpoint restart with uninterrupted run |
| P04.07 | Vary camera and compare state hashes |
| P04.08 | Vary presentation speed and compare state at fixed physical time |

## P05 — Hydrodynamics

Entry gates: P04. Exit criteria: MASTERPROMPT.md §13, P05.

| ID | Assignment and required observable result |
|---|---|
| P05.01 | Freeze analytic advection fixture |
| P05.02 | Implement conservative flux update |
| P05.03 | Check CFL bound |
| P05.04 | Compare advection error across meshes |
| P05.05 | Compare shock tube with independent solution |
| P05.06 | Check positivity |
| P05.07 | Measure boundary flux residual |
| P05.08 | Record AMR decision from error and cost |

## P06 — Chemistry

Entry gates: P05. Exit criteria: MASTERPROMPT.md §13, P06.

| ID | Assignment and required observable result |
|---|---|
| P06.01 | Declare reaction units and validity range |
| P06.02 | Freeze independent reaction-box reference |
| P06.03 | Implement one H/H2 source term |
| P06.04 | Couple cooling to the energy ledger |
| P06.05 | Compare stiff trajectory to independent solver |
| P06.06 | Check species positivity and hydrogen balance |
| P06.07 | Measure energy residual |

## P07 — Molecular sample

Entry gates: P06, P01. Exit criteria: MASTERPROMPT.md §13, P07.

| ID | Assignment and required observable result |
|---|---|
| P07.01 | Freeze a bounded MD benchmark |
| P07.02 | Reproduce its reference observable |
| P07.03 | Define closure input units and validity |
| P07.04 | Estimate closure uncertainty |
| P07.05 | Test conditional reconstruction on withheld samples |

## P08 — Coupled scenario

Entry gates: P03, P06, P07. Exit criteria: MASTERPROMPT.md §13, P08.

| ID | Assignment and required observable result |
|---|---|
| P08.01 | Freeze one galaxy-cloud-sample manifest |
| P08.02 | Select a weighted tracer |
| P08.03 | Record tracer ancestry through refinement |
| P08.04 | Pass one dimensioned cloud boundary state |
| P08.05 | Apply one molecular closure |
| P08.06 | Measure bridge residuals |
| P08.07 | Compare coupled output to feasible reference |

## P09 — Cockpit

Entry gates: P01, P04. Exit criteria: MASTERPROMPT.md §13, P09.

| ID | Assignment and required observable result |
|---|---|
| P09.01 | Load a dated scene fixture |
| P09.02 | Draw a physical ruler and verify its endpoints |
| P09.03 | Lock camera to tracer ID |
| P09.04 | Display physical time and step |
| P09.05 | Test playback speed at identical physical times |
| P09.06 | Label recorded and live data |
| P09.07 | Capture a reproduced scene and verify camera independence |

## P10 — Fractal diagnostics

Entry gates: P08, P09. Exit criteria: MASTERPROMPT.md §13, P10.

| ID | Assignment and required observable result |
|---|---|
| P10.01 | Freeze estimator and scale-window selection |
| P10.02 | Recover known fractal dimension |
| P10.03 | Measure Poisson control |
| P10.04 | Measure radial control |
| P10.05 | Measure clustered control |
| P10.06 | Quantify window sensitivity and uncertainty |
| P10.07 | Apply frozen estimator to coupled output |

## P11 — Experimental models

Entry gates: P10. Exit criteria: MASTERPROMPT.md §13, P11.

| ID | Assignment and required observable result |
|---|---|
| P11.01 | Pin one published reference and its assumptions |
| P11.02 | Reproduce one reference observable |
| P11.03 | Run ordinary-physics null on same inputs |
| P11.04 | Test phase observable against null |
| P11.05 | Check causal propagation limits |
| P11.06 | Check composite-system prediction |
| P11.07 | Record supported range or failed comparison |

## P12 — Frozen D6 pilot

Entry gates: P11. Exit criteria: MASTERPROMPT.md §13, P12.

| ID | Assignment and required observable result |
|---|---|
| P12.01 | Verify research graph IDs and parent links |
| P12.02 | Recompute mutation depths and reject D7 |
| P12.03 | Freeze budget, selection rule and holdout |
| P12.04 | Record one eligible candidate with actual parents |
| P12.05 | Canonicalize against prior candidates |
| P12.06 | Archive every candidate outcome |
| P12.07 | Evaluate frozen selection on withheld observations if available |
| P12.08 | Record empirical, null or unresolved verdict |

## Research handoff

Read the current research/graph.json before assigning a scientific slot. For each eligible family or crossover in §12.2, issue separate assignments to verify parent evidence, specify one physical change, freeze its discriminator and budget, run the ordinary-physics control, evaluate the candidate and archive the verdict. Record actual parent IDs for a physical mutation. Administrative tasks add no mutation depth. Stop at D6. Keep holdout access separate from model selection.
