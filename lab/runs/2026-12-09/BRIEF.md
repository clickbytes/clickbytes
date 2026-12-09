# Common brief for the agents of the run of 2026-12-09

You are one of five agents, one per repository of the clickbytes lab (GitHub organisation `clickbytes`). The lab manager coordinates. You have **30 minutes**. Stop where you are at 30 minutes and write your report with how far you got.

## Read first
- `D:\Git\lab\RUN-PLAN.md`: the question tree, your node and task (section 2), the rules (section 3), the report format (section 4).
- `D:\Git\physics\ALIGNMENT.md` and `D:\Git\facts.toml`: the shared facts and who owns them.
- The rules of your repository: `AGENTS.md` and/or `CLAUDE.md` in its root, and any skill it names.

## How to work
- Clone fresh into `D:\work\run\<repo>` (`git clone https://github.com/clickbytes/<repo> D:\work\run\<repo>`). Git may complain of "dubious ownership"; use the environment variables `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=safe.directory GIT_CONFIG_VALUE_0=*` rather than changing the global config. Never work in `D:\Git\...` submodule checkouts: they hold other sessions' state.
- Shell: Git Bash. Python 3.14 is on PATH, with numpy and scipy.
- Write your prediction **before** you compute, and commit it on its own.
- Everything in repositories is in English.
- Never push a default branch, never push a tag, never merge. Work on a branch and open a pull request with `gh pr create`; the manager reviews and merges.
- Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Pull-request bodies end with `🤖 Generated with [Claude Code](https://claude.com/claude-code)`.
- Stage explicit paths only (`git add -- path`). Never edit a generated file; regenerate it with the repository's build tool.
- A number from memory is a pointer, never a result. Every number you report names the file that holds it.
- Identifiers of other repositories are written in words where a validator reads `C-NNNN` as local (for example "claim 11 of AVED").
- Do not edit `D:\Git\facts.toml`; propose changes in your report.

## Stop conditions
A validator or test that fails twice after one honest fix; a rule of the repository that forbids the change; a conflict with someone else's work (a branch or pull request on the same files). Then skip that part and say so in the report.

## Your report
Write it to `D:\Git\lab\runs\2026-12-09\<repo>.md` in the format of RUN-PLAN section 4 (do not commit it; the manager does). Your final message to the manager is a short summary of the report: result, whether the prediction held, pull-request links, anything not done.
