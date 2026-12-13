# Agent instructions for the lab workspace

These rules apply to every agent (Claude Code, Codex and others) working in this folder and in the projects under it. They add to each agent's global instructions; the projects' own `AGENTS.md` or `CLAUDE.md` add more.

## RTK: run shell commands through it

[RTK](https://github.com/rtk-ai/rtk) is a CLI proxy that shortens command output so it costs fewer tokens.

- With the agent's hook installed (`rtk hook claude` in Claude Code), commands such as `git status` are rewritten to `rtk git status` on their own; write commands normally.
- Without the hook, prefix noisy commands yourself: `rtk git log`, `rtk cargo test`, `rtk pytest`.
- When you need the raw, unfiltered output (debugging a failure, exact bytes for a hash or a replay), use `rtk proxy <command>`.
- `rtk gain` shows the savings; `rtk discover` finds commands that were not proxied.

## CodeGraph: ask the code graph before searching text

[CodeGraph](https://github.com/colbymchenry/codegraph) keeps a symbol and call graph of the workspace in `.codegraph/` at its root. The index is local to each machine and never committed; it covers the workspace and the projects under it, and is found from any subfolder.

- To find or understand code, use CodeGraph first, before Grep, Glob, `find` or reading whole files.
  - MCP tool (when the `codegraph` server is connected): `codegraph_explore`, which returns the relevant symbols' source and the call paths between them.
  - Shell (always works): `codegraph explore "<symbols or question>"`, and the focused commands `codegraph query <name>`, `callers <sym>`, `callees <sym>`, `impact <sym>`, `affected <files...>`, `node <sym|file>`, `status`.
- Fall back to scoped text search for prose, data and anything the graph does not hold (Markdown, TOML, JSON, results).
- The MCP server keeps the index in sync while it runs. Run `codegraph sync` only when `codegraph status` shows the index is stale.
- On a fresh machine the index does not exist yet. Build it only when the user asks: `codegraph init --yes --local-only` in this folder (about 4 minutes, about 700 MB).
