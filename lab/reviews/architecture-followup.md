# Architecture follow-up

12 December 2026 · Baseline `70be890`. This review records decisions and open tests. It changes no pin, repository visibility or experiment state.

## Scope and recovery

The [scope registry](../../registry/public-scope.json) covers 48 registrations including the coordinator. There are 47 [gitlinks](../../.gitmodules). The separate extension leaves 46 projects in `lab get all` and 45 in `lab get all --public-only`. Keep the existing public catalog metadata and approved historical columns. Exclude both restricted entries before reading findings or traversing dependencies. Offline generation must preserve notes and leave the README index untouched. The [report tests](../../scripts/test_status.py) check synthetic hypotheses, dates, counts and questions. The [compiler tests](../../scripts/test_compile_privacy.py) cover partial refresh and stale highlights.

For X11, restore the pinned systems checkout in an authorized workspace and replay the approved synthetic fixture once available. Keep run data local. A private catalog overlay would reduce future metadata exposure but require separate pin synchronization, access checks and recovery tests. Moving catalog entries cannot erase public history. Retain the current boundary pending an owner decision.

## Duplicate files

A public-only scan of 45/45 index revisions reproduced all 24 historical blob groups and copy counts from `463225dd`. The earlier scan covered 46 projects. The [scanner](../../physics/audit_shared.py) reads nonempty files with selected extensions at the parent pins. Use `inventory(selected=...)` with the [public selection](../../scripts/lab_scope.py) and group blobs spanning multiple repositories across all domains. The physics-only report omits some groups. Keep every copy pending the checks below. Equal bytes establish shared content. Independent replication and redistribution rights each need separate evidence.

| Blob prefix | Copies | File | Owner and decision |
|---|---:|---|---|
| 0453d34950cb | 18 | tests/__init__.py | Each consumer keeps its package marker. |
| 6b340d6713a0 | 17 | research.py | Each consumer keeps its entry point and paths. |
| d30f8226c673 | 17 | tools/cli.py | research-boilerplate tests local settings and writes in two consumers. |
| 85148fdbac40 | 17 | tools/render.py | research-boilerplate keeps the [renderer release](../../physics/pilots/renderer/REPORT.md) separate. Windows and Linux comparisons passed within each platform. Require hosted replay and real consumer pin checks before rollout. |
| 98afa6a7c60c | 16 | tests/test_findings.py | Each consumer keeps export assertions. |
| 22fe8d4434fd | 16 | tools/findings.py | research-boilerplate compares all fields and legacy readers in AVED and MATTER before sharing. |
| f6357cd0977a | 16 | tools/generate.py | research-boilerplate compares generated outputs against local templates. |
| f2c928e7a006 | 15 | tools/records.py | research-boilerplate tests validation, project root and legacy records. |
| af7a9fc65239 | 15 | REUSE.toml | Each repository retains its license declarations. |
| 8ca5d3956161 | 15 | build.py | Each project retains its build entry point. |
| 886dfdc4e58d | 14 | init.py | Template consumers retain the initializer and test an empty project. |
| d649524d2028 | 13 | tests/test_cli.py | Consumers retain CLI checks. |
| 5d23301a5151 | 13 | tools/check.py | research-boilerplate compares both validator variants on valid and invalid records. |
| ce4de0bffc10 | 7 | tests/test_check.py | Consumers retain rejection tests. |
| 89b54e383791 | 7 | tools/release.py | Release owners compare branch rules and self-checks without publishing. |
| 04ea3199c62c | 2 | rge134.py | SEED and Objectivity keep the original and archived handoff as one implementation. |
| ef1cefd8cbe0 | 2 | analysis/example_estimate.py | NICEIL and research-boilerplate retain the template example. |
| 7bc79c0cdcf3 | 2 | analysis/results/example.csv | NICEIL and research-boilerplate keep this fixture outside scientific evidence. |
| 348f31857be2 | 2 | tests/test_example.py | NICEIL and research-boilerplate keep the companion test. |
| 5d785acc49f1 | 2 | tools/check.py | SEED-G and research-boilerplate verify compatibility with the older validator. |
| 5211a81674cc | 2 | fr2.csv | lifeform-wannabies and FORMULA-OF-LIFE verify the extraction and reconcile rights. |
| a6ec9ef6f9ef | 2 | iron-exchange-end.csv | fate-of-carbon and half-life-3 replay the export and record its date. |
| 9788c692d49a | 2 | census.csv | half-life-3 and reasoning-trail document selection and verify licensing. |
| d16fde333a42 | 2 | tools/release.py | LAMB and research-boilerplate compare version policy with the other release tool. Preserve tags. |

### Three shared data sources

Each pair contributes one evidence root. The revisions below identify the copies inspected. Resolve provenance and reuse rights before consolidating or redistributing any of them.

- **FR2.** [lifeform-wannabies](../../origins/lifeform-wannabies/CREDITS.md) `2f436f2a38`, `simulations/well-carryover/fr2.csv`, and [FORMULA-OF-LIFE](../../origins/FORMULA-OF-LIFE/CREDITS.md) `64dd4c2d00`, `data/fr2/fr2.csv`. Both cite [Dryad](https://doi.org/10.5061/dryad.fbg79cp99). The former records version 422652 and CC0-1.0. The latter marks the license unverified.
- **Iron exchange.** [fate-of-carbon](../../origins/fate-of-carbon/CREDITS.md) `112cec555a`, `analysis/results/iron-exchange-end.csv`, and [half-life-3](../../origins/half-life-3/CREDITS.md) `dfb5cec41d`, `data/inputs/fate-of-carbon-iron-exchange-end.csv`. The consumer cites `ddb7cc9` and 18 solid-dose pairs from ThomasArrigo et al. (2018). Supplement rights remain unresolved.
- **Census.** [half-life-3](../../origins/half-life-3/README.md) `dfb5cec41d`, `data/census.csv`, and [reasoning-trail](../../origins/reasoning-trail/CREDITS.md) `e0613ab2c5`, `data/inputs/census.csv`. The consumer cites CC-BY-4.0 for the source copy and flags the license for verification.

## Direct dependencies

The [inventory](../../physics/dependencies/inventory.json) identifies each path by consumer and path, including the provider, pin and source location. The [path report](../../physics/dependencies/REPORT.md) lists all 63 unique pairs across 11 consumers. Each consumer owns its gitlink and the test below. [Mechanism ownership](../../registry/ownership.json) and participation alone create no checkout requirement.

| Class | Consumer and inventory filter | Paths | Acceptance check |
|---|---|---:|---|
| Context | ASAP · reference | 16 | Verify manifest paths, URLs and SHAs against the index. |
| Context | FRACTALS · reference | 12 | List ready tasks without nested checkouts. |
| Context | PRISM · context | 13 | Validate the graph without initializing linked projects. |
| Context | time-matters · reference | 6 | Check sibling citations against pinned sources and the workflow. |
| Context | SPECIAL-THEORY-OF-OBJECTIVITY · reference | 5 | Verify README references and preserve historical revisions. |
| Context | SEED-G · reference | 2 | Validate integration provenance from the manifest. |
| Context | AVED · reference | 1 | Verify the read-only upstream pin against the index. |
| Optional | LINKZ · proposed | 3 | Run plan and docs checks with all three vendor paths absent. Require an adapter test before promotion. |
| Execution | AVED · related/dessert | 1 | Run engine tests with required analyses enabled. |
| Execution | MATTER · vendor/NOVA | 1 | Replay q0002 at the consumer pin. |
| Execution | PRISM · submodules/research-boilerplate | 1 | Run the records check. |
| Execution | dessert · upstream/seed | 1 | Run validation against the consumer's SEED revision. |
| Execution | model-context-language · vendor/prompt-syntax-operators | 1 | Rebuild and compare archived examples. |

Totals are 55 context paths, 3 proposed integrations and 5 execution inputs. For each execution input, run the [profile](../../registry/lab-profiles.json) in a clean copy, then confirm that omitting the input produces a diagnostic. Preserve the 27 differing pins pending review. Of the remaining paths, 35 match the parent and one points outside the catalog.

## Seven domain boundaries

| [Domain](../../domains.json) | Responsibility and exchange boundary |
|---|---|
| physics | Keep ASAP at its current path until both domain selections pass. Exchange calibrated observations with GERG in X04. Keep PRISM assumptions alongside identifiability results. |
| astrophysics | Keep BABE here. Share pinned transition data with NICEIL and FRACTALS through X03. |
| origins | Track source tables and versions. Hold out entire source series for X05. |
| computation | FRACTALS schedules X03 work. MATTER consumes its own NOVA pin and exports traceable results to X09. |
| systems | Use synthetic inventory and expected outputs for X11. Keep restricted runs under authorized access. |
| tooling | Test the MD² specification, parser and clients separately. Preserve archived language examples and X12 round-trip fixtures. |
| lab | research-boilerplate maintains record formats. LINKZ handles exchange. Keep optional adapters separate from X09 evidence. |

## Research acceptance

The [readiness register](../../registry/experiment-readiness.json) records ten planned experiments, one preflight and one pilot. The teams below share responsibility for the [registered questions](../../registry/integrations.json). Planned rows have no linked result in that register. Each needs a frozen baseline, a rejection rule and a traceable result. Thresholds remain open unless the linked protocol supplies them.

| Experiment | State | Responsible projects | Evidence or decision required to proceed |
|---|---|---|---|
| X01 | Preflight | SEED, dessert, AVED, PRISM | [Kernel comparison](../../physics/pilots/solver/README.md) covers implementation agreement. Freeze held-out observations, parameter counting and acceptable prediction loss. |
| X02 | Planned | time-matters, SPECIAL-THEORY-OF-OBJECTIVITY, MATTER | Choose an observable, independent derivation and invalid transformation control. |
| X03 | Planned | NICEIL, BABE, FRACTALS | Specify an isotope transition and conservation tolerances. Demonstrate the adapter. |
| X04 | Planned | FRACTALS, GERG, ASAP, TRUTH | Freeze an independent simulator, blinded split, calibration, noise and minimum gain in balanced accuracy over the nearest-template baseline. PRISM provides context only. |
| X05 | Planned | fate-of-carbon, half-life-3, origins-of-organization, FORMULA-OF-LIFE | Define a binary property and time window. Compare Brier scores on held-out series against a decay baseline independent of carbon age. |
| X06 | Planned | NOVA, NOVA-X, MOSAIC, FRACTALS | Match workload and accuracy thresholds before timing. |
| X07 | Planned | SENSILICA, TRUTH, MOSAIC | Freeze the spectral benchmark and maximum reconstruction loss. |
| X08 | Planned | LAMB, model-context-language, prompt-syntax-operators, md-squared | Fix model, task sample, retry budget and correctness rule. |
| X09 | Pilot | MATTER, LINKZ, research-boilerplate | The [local adapter](../../physics/pilots/x09/result.json) checked ten fields. [Three follow-up records](../../physics/pilots/x09-phase2/README.md) share one artifact. Test independent sources, receiving applications, native transport, revision changes and withdrawals. |
| X10 | Planned | LINKZ, clickbytes | Match task groups, flag deliberate replications and freeze a coordination cost metric. |
| X11 | Planned | Systems team | Supply an approved synthetic inventory with missing fields and expected outputs. Verify authorized recovery before a run. |
| X12 | Planned | POSTPAPER, md-squared | Agree on round-trip fixtures and allowable metadata loss. |

The [X04 and X05 proposals](shared-research-v1.json) define comparisons. Neither records a completed experiment. Under the [roadmap](../../registry/roadmap.json) and [acceptance criteria](../DEFINITION-OF-DONE.md), U02 remains in progress pending adoption of versioned contracts and validators. U10 requires twelve frozen experiments with independent baselines. U11 requires an independent audit of reproducibility, provenance and acceptance. Both remain unstarted. Passing infrastructure checks changes none of these states.

The [graph export](../../graph/MASTER_GRAPH.md) contains project and research records. Three categories each have zero nodes and zero edges. [Their owners](../../registry/graphs.json) need distinct exports. SEED-G must supply scientific dependencies, LINKZ must supply evidence provenance and independence, and domain projects must supply model genealogy. Empty exports leave those questions open.
