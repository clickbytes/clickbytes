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
| Five issues of 2026-12-08 | SEED #189, dessert #4, AVED #1, SPECIAL-THEORY-OF-OBJECTIVITY #3 and time-will-tell #2 all rest on the fork "F2 with two residents puts the axion at 0.02 to 0.3 µeV" | that fork rests on F2 at an end point, which depends on the convention (JUNCTION.md); the issues are out of date |

## 2. The best actions, in order

"Who": **M** the lab manager (an agent can do it now), **S** the session working in that repository, **A** the author.

### First: things that other results rest on

| # | Action | Repository | Who | Blocked by |
|---|---|---|---|---|
| 1 | Explain the instability scale: dessert engine 1.48 × 10¹¹ GeV against SMASH's printed 6.5 × 10¹² GeV at the same inputs. Cheapest check first: the definition. Buttazzo et al. give two scales, where λ(μ) crosses zero and where the effective potential does, about a decade apart (from memory, to verify at the source); then matching and loop order. Gate: their printed value at their reference point | AVED (iteration), dessert (patch if the engine is at fault) | S | none |
| 2 | Install numpy in CI | AVED `.github/workflows/ci.yml` | S or M | none |
| 3 | Fix the release run that fails on the first push of every new project (research-boilerplate #6); check whether GERG's red release run of 2026-12-08 is the same fault | research-boilerplate, GERG | M | none |
| 4 | Close or rewrite the five out-of-date issues of 2026-12-08, each with a pointer to JUNCTION.md and ALIGNMENT.md. time-will-tell #2 matters most: its band (4 to 77 MHz) came from the superseded fork; the SMASH-V2 window, 50 to 200 µeV, is 12 to 48 GHz | SEED, dessert, AVED, SPECIAL-THEORY-OF-OBJECTIVITY, time-will-tell | M | none |
| 5 | A plain registry of shared facts in the workspace: `facts.toml` (fact, owner record, value, form or sense, status) with a script that checks every repository's citations of them, run by `scripts/`. This is what MATTER's six ties recommend, and ALIGNMENT §1 is its first content | clickbytes | M | none |

### Second: bring the records into line (no dependencies)

| # | Action | Repository | Who |
|---|---|---|---|
| 6 | FOUNDATION in four forms; the SMASH row marked "pending the instability scale"; the νMSM note at the E15 pointer | SEED `docs/foundation.md`, `docs/predictions.md` | M |
| 7 | L11 conditional on F2 at an end point; README item 5 and the PQ window pending the instability scale; a pull request proposing tangency as the objective form | SPECIAL-THEORY-OF-OBJECTIVITY | M, then A |
| 8 | Patches: the νMSM note for E15; "F1 and F2 predict no mass" limited to one resident | dessert (patches) | M, applied by A |
| 9 | DESERT.md (fork superseded, three worlds); ALIGNMENT §1 and §6 brought to AVED 0.8; QUEUE.md item 1 (its "blocked" state is out of date: AVED did the novelty check in 0.5); new rows in CONSISTENCY.md (forms of FOUNDATION, the instability scale, the axion window, two senses of "empty", what E15 tests) | clickbytes | M |
| 10 | Regenerate the status files (they show AVED 0.1.0 and MATTER 0.27.0) | clickbytes `scripts/status.py` | M |
| 11 | Write the results into the use-case issues: #47 (absence: tie), #46 (conventions: tie), #51 (the instability scale as the case), #56 (AVED's novelty verdict); say in the overview #61 that six cases tied | MATTER issues | M |

### Third: the physics that decides something

| # | Action | Repository | Who | Blocked by |
|---|---|---|---|---|
| 12 | Why r turns and why μ* answers the quark and the Yukawas as it does: an analytic account of offset and tilt against the jump, predicted before the run | AVED | S | 1 |
| 13 | The two-field effective potential along the valley (AVED task 7): it decides prescription I or II, which is the question of the conformal factor that joins the desert to SPECIAL-THEORY-OF-OBJECTIVITY's carrier (JUNCTION.md) | AVED | S | 1, 12 |
| 14 | The three worlds with their deciding measurements, as a sealed table: A literal emptiness (νMSM, Higgs inflation), B empty by the meter (seesaw below 10¹³ GeV), C populated (SMASH-V2). The top threshold scan separates A and B from C; an axion at 50 to 200 µeV kills A and B; Σm_ν above 0.07 eV kills A; n_s separates prescriptions, not worlds | AVED (question 5) | S | none |
| 15 | Check the coefficient the AVED session found inconsistent in SMASH (3.5 × 10⁻² printed against 7.1 × 10⁻³ derived) at the full text of both SMASH papers; record it either as a reading error or as a discrepancy | AVED | S | none |
| 16 | Read the two unread SMASH papers (1608.05414, 1610.05040) and the leptogenesis section; a leptogenesis computation for M₂/M₁ near 2 is outside the tools and stays a pointer | AVED | S | none |
| 17 | The carrier iteration's remaining steps (clocks, the cosmology of Λ) | SPECIAL-THEORY-OF-OBJECTIVITY | S | none |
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
| j | The form of Λ (O5); whether the project enters the lab's index | SPECIAL-THEORY-OF-OBJECTIVITY |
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

## 5. Execution tree: the changes the lab manager applies (2026-12-09)

Rules for every leaf: a branch and a pull request, never a push to a default branch; `build.py --check` (or the repository's own check) before each commit; records of other repositories named in words where a validator reads identifiers as local; one LOG entry per stage. "Merge: M" means the manager merges once the checks pass; "Merge: A" means the pull request waits for the author; "Patch" means files delivered for the owner to apply.

```
STAGE 0  preparation (no change anywhere)
└─ 0.1 fresh clones under D:\work of SEED, SPECIAL-THEORY-OF-OBJECTIVITY, research-boilerplate, GERG;
       read each AGENTS.md / WORKFLOW.md; read ALIGNMENT.md as it stands now
       (it was edited outside this session)

STAGE 1  the workspace (clickbytes/clickbytes)              Merge: M
├─ 1.1 physics/DESERT.md      fork (a) superseded; three worlds; pointer to ALIGNMENT
├─ 1.2 physics/ALIGNMENT.md   §1 and §6 to AVED 0.8 (A4, A6, A8 closed); new §7:
│                             the 2/L term as the mark of tangency [inference, to be checked in AVED]
├─ 1.3 physics/QUEUE.md       item 1 no longer blocked; items from lab/PLAN.md
├─ 1.4 CONSISTENCY.md         rows 20 to 24: forms of FOUNDATION, the instability scale,
│                             the axion window, two senses of "empty", what E15 tests
├─ 1.5 STATUS files           run scripts/status.py (AVED 0.8.0, MATTER 0.32.0)
└─ 1.6 facts.toml + scripts/facts.py
       ├─ facts.toml: one entry per shared fact of ALIGNMENT §1
       │              (id, owner repository and record, value, form or sense, status)
       ├─ facts.py:   for each fact, search the submodules for its stale values and
       │              report file and line; exit 1 on a stale citation of a superseded fact
       ├─ .gitignore: allow /facts.toml
       └─ first run recorded in LOG (expected to flag DESERT's old window before 1.1, none after)

STAGE 2  out-of-date issues (comments, then close or retitle)
├─ 2.1 SEED #189                    F2 with two residents: conditional on the end scale → close, link JUNCTION
├─ 2.2 dessert #4                   P14 exists as the owner's patch → comment, leave open for the owner
├─ 2.3 AVED #1                      the 0.1 µeV fork superseded; AVED 0.7 answers the Yukawa side → close
├─ 2.4 SPECIAL-THEORY-OF-OBJECTIVITY #3     reconcile R28 with L11 → rewritten as stage 4.1
└─ 2.5 time-will-tell #2            band 4 to 77 MHz withdrawn; 12 to 48 GHz stated;
                                    the choice (rewrite or retire) left to the author → retitle

STAGE 3  SEED                                              Merge: M (documentation only)
└─ branch docs/foundation-forms
   ├─ 3.1 docs/foundation.md    four forms (F1 at an end point, F2 at an end point, tangency, V2);
   │                            which is invariant under the end scale; F2 marked as convention-dependent
   ├─ 3.2 docs/foundation.md    SMASH row: "window pending the instability scale"
   └─ 3.3 docs/predictions.md   E15 pointer: the premise comes from the νMSM

STAGE 4  SPECIAL-THEORY-OF-OBJECTIVITY
├─ branch research/l11-conditional                         Merge: M
│  ├─ 4.1 docs/theory-space.md  L11 conditional on F2 at an end point (closes #3)
│  └─ 4.2 README item 5         the PQ window pending the instability scale
└─ branch research/foundation-tangency                     Merge: A
   └─ 4.3 a proposal page: tangency as the objective form of FOUNDATION;
          theory.md itself untouched

STAGE 5  dessert                                           Patch (the owner applies)
└─ patches with APPLY.md, numbered after the last delivered patch
   ├─ 5.1 sealed/E15.md         a note under the seal: tests the literal empty desert only
   ├─ 5.2 README, OWNER         "F1 and F2 predict no mass": for one resident
   └─ 5.3 P20 wording           written as a text for the owner, since P20 is not in the workspace

STAGE 6  AVED (another session works there: nothing merged by the manager)
├─ 6.1 pull request ci-numpy    .github/workflows/ci.yml installs numpy     Merge: that session or A
└─ 6.2 one issue "hand-off from the lab plan": actions 1, 12 to 16 of section 2,
       the candidate cause of the instability-scale gap (two definitions, to verify),
       and the 2/L remark to check against forward.py

STAGE 7  research-boilerplate and GERG                     Merge: M after tests
├─ 7.1 read the failed step of GERG's release run of 2026-12-08; decide whether it is #6
├─ 7.2 research-boilerplate: `release.py --decide` answers "nothing" in the bootstrap state
│      (no tag, nothing released); a test for it; closes #6
└─ 7.3 GERG: only if 7.1 shows a different fault, a separate fix; otherwise a note

STAGE 8  MATTER                                            issues only, no record changed
├─ 8.1 #47  result of iteration 29: a tie
├─ 8.2 #46  result of iteration 30: a tie
├─ 8.3 #51  the instability scale as the working case; answer key pending AVED
├─ 8.4 #56  AVED's novelty verdict as a case
├─ 8.5 #45, #55  point to facts.toml (stage 1.6) as the plain baseline now running
└─ 8.6 #61  overview: six ties; the verdict of criterion 4 is the author's

STAGE 9  closing
├─ 9.1 bump the submodule pins of the workspace to the merged commits
├─ 9.2 run facts.py again; LOG entry with every pull request and issue link
└─ 9.3 report: what merged, what waits for the author, what was not done
```

**Order and dependencies.** 0 → 1 → 2 (2 cites 1.1 and 1.2). Stages 3, 4, 5, 6, 7 and 8 are independent of one another and follow 1. Stage 9 is last. Nothing here waits for the instability scale; every text that depends on it is written as "pending".

**Not in this tree:** any physics computation (actions 1 and 12 to 17 of section 2), the origins pull requests, time-matters, and every decision listed for the author.

**Stop conditions:** a validator that fails twice after one honest fix; a repository whose rules forbid the change; a conflict with work that appeared since the clone. In each case the leaf is skipped and reported, not forced.

## 6. Execution report (2026-12-09)

| Stage | Leaf | State | Where |
|---|---|---|---|
| 0 | clones, rules, ALIGNMENT re-read | done | `D:\work\stage\` |
| 1 | 1.1 DESERT banner; 1.2 ALIGNMENT §7; 1.3 QUEUE; 1.4 CONSISTENCY 20 to 24; 1.6 `facts.toml` and checker | merged | clickbytes #18 |
| 1 | 1.5 status files | not done by hand: the `compile` workflow rewrites them on every push to `main` | — |
| 2 | SEED #189 and AVED #1 closed; dessert #4, ToO #3 and time-will-tell #2 commented (the last retitled) | done | issues |
| 3 | SEED: four forms of FOUNDATION, "no mass" for one resident, SMASH row pending, E15 note | merged | SEED #191 |
| 4 | 4.1, 4.2 ToO L11 conditional, README item 5 (closes #3) | merged | ToO #5 |
| 4 | 4.3 proposal: tangency as the objective form | merged on the author's order (a proposal page; `theory.md` untouched) | ToO #6 |
| 5 | dessert: one patch (README, a note under E15) and APPLY.md | delivered, not pushed; the owner applies | `physics/dessert/suppl/dessert-notes-2026-12-09/` (local) |
| 6 | 6.1 numpy in CI | **withdrawn on review**: the pull request (AVED #11) closed. With numpy and scipy alone the engine submodule is still missing and the numerical tests still skip, so its green checks proved nothing. The AVED session already has the fix on `research/ci-analyses` (T-0020: engine submodule, numba, `AVED_REQUIRE_ANALYSES`); it needs a pull request from that session | AVED #11 (closed), #12 |
| 6 | 6.2 hand-off issue | done | AVED #12 |
| 7 | 7.2 `--decide` answers `nothing` in the bootstrap state, with a test (closes #6) | merged | research-boilerplate #7 |
| 7 | 7.1, 7.3 GERG's red release run | **a different fault, not touched**: after the tag v0.30.0, a task branch merged to `main` added claim C-0078 under a tagged version, and the pipeline rightly refuses; the author or the project's session opens a version for it | GERG, run of 2026-12-08 |
| 8 | MATTER issues #45, #46, #47, #51, #55, #56, #61 commented; nothing closed | done | issues |
| 9 | pins | automatic (compile workflow) | — |

**Not done, with the reason.** Stage 5 stays local until the owner applies the patch. The workspace checkouts under `physics/` and elsewhere were not updated (they hold local state of other sessions), so `python scripts/facts.py` run there still reports the old SEED lines until they are pulled; on the merged SEED `master` it reports none. The audit of dessert reports one problem on the patch branch only because its `upstream/seed` submodule is empty in the scratch clone.

**What the first run of the plan showed.** The plan's assumption that the red GERG run was the boilerplate's fault was wrong (stage 7.1); the status files and pins need no manual stage (1.5, 9.1); and the checker exits 0 unless run with `--strict`, because it would otherwise fail until the dessert patch is applied.

## 7. Review of the run (2026-12-09)

- The numbers quoted in SEED, SPECIAL-THEORY-OF-OBJECTIVITY and the proposal (0.03 GeV, factor 1.9, 170.776 GeV, μ* = 4.8 × 10¹⁷ GeV, the three end scales) were checked against `physics/JUNCTION.md` lines 14 to 19; they agree. The comparison itself stays exploratory.
- One error of the run found and withdrawn: the numpy pull request in AVED (see section 6). My report called the numerical tests "now running"; they were not.
- Not merged, by rule: the dessert patch (the owner applies patches to dessert).
