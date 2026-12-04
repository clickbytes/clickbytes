# clickbytes

Research programmes, each in its own repository. Not peer reviewed. The section below is compiled automatically from every project's records.

<!-- findings:start -->
Not compiled yet: run the `compile` workflow.
<!-- findings:end -->

## How this page is made

`.github/workflows/compile.yml` runs `scripts/compile.py` every day and whenever a project signals a change. For each repository of the account it runs the project's `tools/findings.py`, which prints the project's claims, their status and novelty, as computed from its records. A repository without records is summarised by opencode instead, and its entry says so. Findings are ranked by status and novelty; only the part between the markers is rewritten.
