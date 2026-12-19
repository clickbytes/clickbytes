# Labs agent instructions

## Record significant findings

Before completing a research task, record its significant findings in the project's existing canonical research records. Follow the project's own instructions for record locations, identifiers and validation commands. Link each finding from the project's existing findings summary where one is maintained.

A significant finding changes a conclusion, assumption, method, implementation decision or next experiment. Include unexpected observations, failed reproductions, negative results, limitations and unresolved questions when they affect the work.

For each finding, record the statement, why it matters, evidence and source links, relevant input and code revisions, reproduction command or method, uncertainty and next action. Use the project's established evidence status. Identify hypotheses and preliminary observations explicitly. Describe novelty only to the extent supported by comparison with prior work.

Update the records with the work that produced the finding. Before the final response, check that the most important findings are discoverable from the project summary and link to their supporting records. If the task produced no significant finding, say so briefly in the handoff.

Where a findings exporter exists, run its documented validation and check that the updated records appear with their correct evidence status. Generated coordinator caches are outputs of the publication pipeline. Store source findings in the owning project. Keep private research within its authorized repository and publication scope.

For a project with no established record location, use a root FINDINGS.md with dated entries and evidence links. When maintaining instructions in an independently cloned repository, include this recording requirement in its own AGENTS.md and make CLAUDE.md reference it so the requirement is available outside this Labs checkout.

## Merge completed authorized work

The author requests that completed, authorized work be committed, pushed, and merged into each repository’s designated integration branch as part of the task. Use its native review and validation procedure and verify the resulting merge remotely. Preserve explicitly pending work and report actual blockers. An open version iteration is merged into its designated version branch according to that repository’s release workflow.

## Frozen projects

GERG is frozen by explicit user instruction. Exclude GERG from modification tasks until the user explicitly reopens it. This includes its files, agent instructions, commits, branches and submodule pin. Apply this exclusion before batch operations.

## Permanent findings register

The author requires every research project to maintain a root `FINDINGS.md` or, where a findings directory is the established source of records, a discoverable `findings/README.md`. A register is an append-only index of significant findings and their canonical evidence. Existing claim registries, native issue records and generated findings exports remain the authoritative sources where they exist.

For every significant finding, append a dated, stable identifier, precise statement, evidence status, assumptions and domain, why it matters, source and protocol references, data/code revision or hash, reproduction method or command, uncertainty and negative controls, limitations and the next unresolved question. Reference the immutable source commit or evidence manifest for transferred results. Record failed, negative, inconclusive, blocked and superseded outcomes explicitly, distinguishing them from unperformed measurements. A correction adds a dated entry referring to the original; retain the earlier evidence and identifiers.

Update the register in the same research checkpoint as the evidence, including cross-project handoffs within the authorized scope. Before finishing, check links and source hashes, update the existing project summary, run applicable native validators, commit, push and merge to the designated integration branch. A source intake does not count as an independent replication or native claim promotion. Do not edit generated coordinator findings caches by hand.
