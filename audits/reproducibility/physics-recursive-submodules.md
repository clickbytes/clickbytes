# Physics recursive submodule audit

This bounded local scan reads pinned commits and `.gitmodules` metadata. It does not fetch or initialize submodules. A listed edge records a repository reference, not a mandatory runtime dependency.

- Root projects: 14
- Unique repository/commit nodes: 43
- Submodule references: 80
- Repeated references: 22
- Cycles detected: 0
- Unresolved references: 2
- Bounded scan stops: 0

Unresolved commits are not fetched. Review `physics-recursive-submodules.json` for paths and exact repository revisions.
