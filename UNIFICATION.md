# Clickbytes Master Unification

This document records the proposed federation of independent Clickbytes research projects. It coordinates shared infrastructure while preserving independent hypotheses, methods, reference implementations and negative results.

## Source of truth

- `domains.json` owns project names, local paths and domain descriptions.
- `relations.toml` owns declared project relationships. A project dependency does not imply a scientific or evidential dependency.
- `registry/programmes.json` assigns the planned primary programme. A project may participate in several programmes.
- `registry/responsibilities.json` records one proposed primary responsibility per project.
- `registry/ownership.json` records proposed ownership of shared mechanisms. It does not claim that every mechanism is implemented.
- `registry/graphs.json` keeps project, research, scientific, evidence and model-genealogy graphs separate.
- `registry/integrations.json` records the twelve proposed cross-project experiments and their participants.
- `registry/lab.json` records the coordinating repository separately from its project submodules.
- `registry/roadmap.json` tracks the twelve unification stages and their current status.
- `registry/dependency-lock.json` snapshots parent pins beside local checkout revisions and branch names. It is generated from `.gitmodules` and the Git index.
- `contracts/` contains versioned JSON Schemas for portable evidence, knowledge, model, experiment and result records.
- Research records must identify repository revision, assumptions, scope, evidence and consumers. Existing local identifiers remain valid and gain repository-qualified references where exported.

## Eight programmes

The [scope registry](registry/public-scope.json) covers 48 registrations. The 47 core repositories include the coordinator. The restricted P03 extension brings the workspace to 47 gitlinks. Both checkout selections omit the extension. An authorized `lab get all` selects 46 core projects. `lab get all --public-only` selects 45. See the [architecture review](lab/reviews/architecture-followup.md) for access boundaries, dependency checks and research gates.

## Interoperability layers

| Layer | Existing candidates | Contract |
| --- | --- | --- |
| Evidence | research-boilerplate | Provenance, sources, results and validation |
| Execution | NOVA, NOVA-X and domain solvers | Reproducible computation and experiment inputs |
| Knowledge | MATTER, SEED-G | Context, relations and formula genealogy |
| Agents | LAMB, model-context-language | Optional task instructions and execution |
| Presentation | MD² and GitHub Pages | Documentation and publication |
| Coordination | clickbytes and LINKZ | Ownership, tasks, dependencies and result exchange |

These are candidates for shared contracts, not mandatory runtime dependencies. Projects retain independent reference implementations for validation.

## Delivery order

1. Inventory all public repositories, revisions, paths and submodule URLs.
2. Assign one primary responsibility to each project and one owner to each shared mechanism.
3. Version interoperability contracts and validators in the central repository.
4. Export knowledge and evidence graphs without replacing local records.
5. Align physics, simulation and observation interfaces.
6. Add optional agent and toolchain adapters.
7. Run cross-project experiments with frozen protocols, independent baselines and explicit negative-result criteria.
8. Independently validate reproducibility, provenance and project independence.

## Acceptance criteria

- All 48 registrations have one primary programme and a registered source path.
- New shared results identify an immutable repository revision and evidence provenance.
- No experimental implementation becomes a required dependency of every project.
- Project, research, scientific, evidence and model-genealogy graphs remain distinct.
- Integration experiments permit negative results and retain independent reference implementations.
- No historical research records are removed as part of infrastructure unification.

## Local maintenance

Run the following from the workspace root after updating project records.

```powershell
rtk proxy python scripts/status.py --offline
rtk proxy python scripts/validate_registry.py
rtk proxy python scripts/check_dependencies.py
rtk proxy python scripts/build_dependency_lock.py
rtk proxy python scripts/audit_recursive_submodules.py
rtk proxy python scripts/build_master_graph.py
rtk proxy python scripts/detect_overlap.py
```

The overlap detector compares the 31 locally cached findings records with registered responsibilities for projects that have no findings cache. Its current report is in `audits/redundancy/overlap-report.md`. A similarity candidate flags work for review. It does not merge or relabel research questions.

The programme and ownership registries capture the proposal. Their presence does not indicate that the corresponding mechanisms, contracts or experiments are already implemented.
