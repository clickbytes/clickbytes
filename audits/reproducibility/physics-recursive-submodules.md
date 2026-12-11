# Physics recursive submodule audit

This bounded local scan reads pinned commits and `.gitmodules` metadata. It does not fetch or initialize submodules. A listed edge records a repository reference, not a mandatory runtime dependency.

- Root projects: 14
- Unique repository/commit nodes: 42
- Submodule references: 67
- Repeated references: 20
- Cycles detected: 0
- Unresolved references: 10
- Bounded scan stops: 0

Unresolved commits are not fetched. Review `physics-recursive-submodules.json` for paths and exact repository revisions.
