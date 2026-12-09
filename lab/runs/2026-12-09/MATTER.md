# MATTER, run of 2026-12-09
Node: K1 (Shared lineage of sources, Q-0029)

Form and sense: not applicable (a question about keeping knowledge; no form of FOUNDATION and no sense of "empty" is used).

Prediction (committed at a0b34ce, on its own, before `run.py` existed; `analysis/q0029/manifest.json`): on 12 sources and 6 roots of input taken from NICEIL at 855b681 (master document section 12.2; audit `research/audits/I003_R01_R02_source_audit_2026-12-05.md`), 84 items (shared roots of 66 pairs, roots of 12 sources, 6 withdrawals). The recursive SQL query, the Datalog-style fixpoint and the core's loop reader answer all 84; controls 37 (three levels) and 13 (direct); conventions 2 / 2 / 3; no operation beyond the six; at most 32 entities, 40 to 150 instructions per program; core host work at least 10x each baseline; by the rule of I-0027, nothing gained on any question (a tie).

Result (`analysis/results/q0029.json` in clickbytes/MATTER, branch version/0.33):
- 56 of 66 pairs of sources share a root (counted twice when taken as agreeing). Of the six agreements NICEIL names, 5 are counted twice: FRDM2012 and HFB-24 share M03 (the input of AME2003); FRDM residual and AME2020 share M03, M12, M20; own and published S1n share all four measurement roots, as do E02 and AME2026; HFB-24 against AME2026 shares M03, M12. The demonstration model against FRDM2012 is independent as far as recorded.
- SQL WITH RECURSIVE, Datalog fixpoint and the core's loop reader: 84 of 84. Three-level reader 37 (26, 7, 4), direct 13 (10, 2, 1).
- Core: no operation beyond the six; 56 to 70 instructions, at most 15 entities per program, 63 to 346 executed; both backends equal; `playground/reach.py` used unchanged.
- Host work: core 1,026 operations, SQL 120, Datalog 101.
- By the rule of I-0027: nothing gained on any of the three questions (claim C-0086). Claims C-0085 and C-0086 recorded; Q-0029 answered by I-0033.

Prediction held: partly. 24 of 25 comparisons held. The miss: core host work is 8.6x the SQL query's (10.2x the Datalog's), not at least 10x each. The prediction is left as written.

What it changes in the tree: K1 → a tie (the seventh). Per RUN-PLAN section 6: the case for the plain registry strengthens; the verdict of criterion 4 stays the author's. A caveat for the manager: the double counts are a property of the graph, so any method that computes reachability finds them. This case cannot separate methods of equal reach. The graph's assumption (an edition carries the earlier input forward) is MATTER's encoding, not NICEIL's text.

For facts.toml: none.

For other repositories: NICEIL: nothing required. Its section 12.2 warning is confirmed in the encoding: the FRDM2012 and HFB-24 "ensemble" shares the input of AME2003. A finer test would need NICEIL's fit membership lists at the level of nuclides, which its R01 still lacks.

Pull requests: https://github.com/clickbytes/MATTER/pull/64 (version/0.33 into main; head 65cc1d7). `build.py --check` and `build.py --test` pass locally; `tools/plan.py` regenerated docs/PLAN.md.

Not done, and why: `release.py --close` not run and no tag, as instructed. **The version is ready to close** (iteration closed, Unreleased changelog entry present). No existing reasoning system (Souffle, an ATMS) was run as a baseline: not in scope and not installed. The core runs only under WSL (Linux and gcc); on Windows the test of the core is skipped, as for q0033. I had to initialise the vendor/NOVA submodule in the clone; the submodule pointer is unchanged.
