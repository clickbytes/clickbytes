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
