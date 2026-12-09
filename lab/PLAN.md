# Lab plan, 2026-12-09

Coordination note for the whole lab, kept by the lab manager. It holds no result. It lists the best next actions for every repository of the workspace, in order, with who can do each and what blocks it. The physics detail is in [physics/ALIGNMENT.md](../physics/ALIGNMENT.md); the physics order of work is in [physics/QUEUE.md](../physics/QUEUE.md).

**What was read on 2026-12-09:** releases, open pull requests, open issues and the last CI run of the 31 repositories of the workspace (through `gh`); the READMEs of AVED (0.8.0) and MATTER (0.32.0); MATTER's iterations 29 to 32; AVED's claims 11 and 44 and its session reports for 0.5 to 0.8; the status files of every domain; `CONSISTENCY.md`; `physics/QUEUE.md`. Not read: the bodies of the open pull requests in the origins domain, and the 26 open issues of time-matters beyond their titles.

## 1. What changed today

| Where | Change | Consequence |
|---|---|---|
| AVED 0.7 | The Yukawa bracket of 0.6 was the solver's search interval. V2 does bound the neutrino Yukawas: y4 ≈ 0.0105 to 0.0110 if the Higgs quartic is to stay below 1 (a conventional threshold); about three times tighter than SMASH's own condition. Ordinary leptogenesis then needs M₂/M₁ between 1.2 and 2.4 (SMASH's own estimate; not computed) | item A4 of ALIGNMENT §6 is done; the mild degeneracy is a new, testable-in-principle condition of world C |
| AVED 0.7 | r at the Jordan end turns and rises beyond y4 ≈ 0.007; the sealed falsifier "n_s > 0.986" holds only together with y4 ≤ 0.004 (addendum, seal untouched) | the seal has one weaker falsifier |
| AVED 0.8 | The KSVZ quark moves r by −1.4 to −4.3 %, at most a quarter of the α_s error; the estimate of 0.6 is refuted | no dessert patch is needed for it (A6 and the KSVZ part of D5 are closed) |
| AVED 0.6, 0.7 | Seal hashes published in the release notes of v0.6.0 and v0.7.0 | A8 done |
| AVED | Two predictions of direction failed (the Yukawas, the quark): the response of μ* and r is not understood | the next AVED question |
| AVED | The instability scale against SMASH (claim 11) is still unexplained | still first |
| AVED | CI still installs no numpy | still open |
| MATTER 0.29 to 0.32 | Four more iterations: absence within a scope, conventions, a consolidation, frames. **Six ties in all**; a recursive query or a table with one more structure does each case, with fewer conventions. The verdict of criterion 4 is the author's | the evidence favours a plain registry for the lab's bookkeeping; see action 5 |
| Five issues of 2026-12-08 | SEED #189, dessert #4, AVED #1, THEORY-OF-OBJECTIVITY #3 and time-will-tell #2 all rest on the fork "F2 with two residents puts the axion at 0.02 to 0.3 µeV" | that fork rests on F2 at an end point, which depends on the convention (JUNCTION.md); the issues are out of date |

## 2. The best actions, in order

"Who": **M** the lab manager (an agent can do it now), **S** the session working in that repository, **A** the author.

### First: things that other results rest on

| # | Action | Repository | Who | Blocked by |
|---|---|---|---|---|
| 1 | Explain the instability scale: dessert engine 1.48 × 10¹¹ GeV against SMASH's printed 6.5 × 10¹² GeV at the same inputs. Cheapest check first: the definition. Buttazzo et al. give two scales, where λ(μ) crosses zero and where the effective potential does, about a decade apart (from memory, to verify at the source); then matching and loop order. Gate: their printed value at their reference point | AVED (iteration), dessert (patch if the engine is at fault) | S | none |
| 2 | Install numpy in CI | AVED `.github/workflows/ci.yml` | S or M | none |
| 3 | Fix the release run that fails on the first push of every new project (research-boilerplate #6); check whether GERG's red release run of 2026-12-08 is the same fault | research-boilerplate, GERG | M | none |
| 4 | Close or rewrite the five out-of-date issues of 2026-12-08, each with a pointer to JUNCTION.md and ALIGNMENT.md. time-will-tell #2 matters most: its band (4 to 77 MHz) came from the superseded fork; the SMASH-V2 window, 50 to 200 µeV, is 12 to 48 GHz | SEED, dessert, AVED, THEORY-OF-OBJECTIVITY, time-will-tell | M | none |
| 5 | A plain registry of shared facts in the workspace: `facts.toml` (fact, owner record, value, form or sense, status) with a script that checks every repository's citations of them, run by `scripts/`. This is what MATTER's six ties recommend, and ALIGNMENT §1 is its first content | clickbytes | M | none |

### Second: bring the records into line (no dependencies)

| # | Action | Repository | Who |
|---|---|---|---|
| 6 | FOUNDATION in four forms; the SMASH row marked "pending the instability scale"; the νMSM note at the E15 pointer | SEED `docs/foundation.md`, `docs/predictions.md` | M |
| 7 | L11 conditional on F2 at an end point; README item 5 and the PQ window pending the instability scale; a pull request proposing tangency as the objective form | THEORY-OF-OBJECTIVITY | M, then A |
| 8 | Patches: the νMSM note for E15; "F1 and F2 predict no mass" limited to one resident | dessert (patches) | M, applied by A |
| 9 | DESERT.md (fork superseded, three worlds); ALIGNMENT §1 and §6 brought to AVED 0.8; QUEUE.md item 1 (its "blocked" state is out of date: AVED did the novelty check in 0.5); new rows in CONSISTENCY.md (forms of FOUNDATION, the instability scale, the axion window, two senses of "empty", what E15 tests) | clickbytes | M |
| 10 | Regenerate the status files (they show AVED 0.1.0 and MATTER 0.27.0) | clickbytes `scripts/status.py` | M |
| 11 | Write the results into the use-case issues: #47 (absence: tie), #46 (conventions: tie), #51 (the instability scale as the case), #56 (AVED's novelty verdict); say in the overview #61 that six cases tied | MATTER issues | M |

### Third: the physics that decides something

| # | Action | Repository | Who | Blocked by |
|---|---|---|---|---|
| 12 | Why r turns and why μ* answers the quark and the Yukawas as it does: an analytic account of offset and tilt against the jump, predicted before the run | AVED | S | 1 |
| 13 | The two-field effective potential along the valley (AVED task 7): it decides prescription I or II, which is the question of the conformal factor that joins the desert to THEORY-OF-OBJECTIVITY's carrier (JUNCTION.md) | AVED | S | 1, 12 |
| 14 | The three worlds with their deciding measurements, as a sealed table: A literal emptiness (νMSM, Higgs inflation), B empty by the meter (seesaw below 10¹³ GeV), C populated (SMASH-V2). The top threshold scan separates A and B from C; an axion at 50 to 200 µeV kills A and B; Σm_ν above 0.07 eV kills A; n_s separates prescriptions, not worlds | AVED (question 5) | S | none |
| 15 | Check the coefficient the AVED session found inconsistent in SMASH (3.5 × 10⁻² printed against 7.1 × 10⁻³ derived) at the full text of both SMASH papers; record it either as a reading error or as a discrepancy | AVED | S | none |
| 16 | Read the two unread SMASH papers (1608.05414, 1610.05040) and the leptogenesis section; a leptogenesis computation for M₂/M₁ near 2 is outside the tools and stays a pointer | AVED | S | none |
| 17 | The carrier iteration's remaining steps (clocks, the cosmology of Λ) | THEORY-OF-OBJECTIVITY | S | none |
| 18 | MATTER's next cases: shared lineage (Q-0029, NICEIL), what a value is about (Q-0030), then the structure cases (Q-0031, AVED first) | MATTER | S | the author's verdict on criterion 4 may change the order |

### What waits for the author

| # | Decision | Repository |
|---|---|---|
| a | Land studies P14 to P20, and apply the delivered patches (P21 to P23, the notes of action 8) | dessert |
| b | Approve or change the first formulation: after eight versions it is still "Draft, not adopted" | AVED (Q-0001, T-0001) |
| c | Where the 7D or 8D matter model lives: the queue's answer is SEED iteration 157, a state vector (Z, N, T, ρ, Y_e, s, B, τ) with no moduli, so it cannot be the clock. Confirm, and the task closes | AVED (T-0009) |
| d | Whether critical Higgs inflation (Salvio, 1810.00792), world A, is studied in AVED, elsewhere, or not | AVED (T-0011) |
| e | The verdict of criterion 4 after six ties; whether the form goes below the atom (Q-0011); the split from the NOVA handoff (T-0005) | MATTER |
| f | Merge or decline the six pull requests of 2026-12-07 (five on the built cell, and version 0.14.0 of FORMULA-OF-LIFE); review and release 0.8.0 of half-life-3 | origins |
| g | Pull request 31 (open since 2026-12-04) and issue 18, "Decisions that wait for the author" | time-matters |
| h | Write the hypothesis, or retire the project: its first target band is gone (action 4), and 12 to 48 GHz may be out of its instrument's reach | time-will-tell |
| i | big-unknown: a GitHub repository and an entry in `domains.json`, or stay local | clickbytes |
| j | The form of Λ (O5); whether the project enters the lab's index | THEORY-OF-OBJECTIVITY |
| k | UUL (empty): fill, archive or remove; the three proposed relations of CONSISTENCY row 19 | clickbytes |
| l | Run `gh auth refresh -h github.com -s delete_repo`, so that the retired design repository of 2026-12-09 can be deleted | GitHub |
| m | AVED 0.9: the README recommends question 12 (not decidable inside the model, by the session's own report); this plan recommends actions 1, 2 and 12 first | AVED |

## 3. Repositories with nothing to do now

NOVA, NOVA-X, NICEIL, BABE, quasars, mass-confusion (its block on `main` waits for its first release), MOSAIC, SENSILICA, RELIVE, powershellx, origins-of-organization, recurrent-abiogenesis-supplement, half-life-3-demo, reasoning-trail (beyond its pull request), and the tooling domain: no red run, no open pull request, nothing that another repository waits for.

## 4. What this plan does not know

- Whether GERG's red run is the boilerplate fault (the log read did not show the failing step).
- The contents of P16 to P20, which are not in the workspace.
- Whether the instability-scale difference is a definition; that sentence is from memory.
- The reach of time-will-tell's instrument at 12 to 48 GHz.
