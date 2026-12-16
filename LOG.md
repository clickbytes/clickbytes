# Lab log

What was done to the lab as a whole, newest first. The work inside a project is recorded in that project; this log keeps what spans projects: the workspace, cleanups, moves, coordination, pull requests and issues opened across repositories. Private repositories are not named here.

## 2026-12-15: PULSE handoff published as its own repository

- The PULSE research studio handoff (product specification, HTML references, synthetic SEED and SYNAPSE fixtures, archived experiments, M0–M1 brief) was imported as [clickbytes/PULSE](https://github.com/clickbytes/PULSE), public, one commit on `main`. `tools/verify.py` passes on the tree.
- The local checkout `PULSE/` stays outside the workspace index (covered by the root `.gitignore`); it is not a submodule of this workspace. The handoff carries no license; that decision (D09) is still open.
- Plan and first implementation (PRs #1 to #3 in clickbytes/PULSE): M0–M1 core in Rust, tested against three public repositories at pinned commits (time-matters-paradox-studies, half-life-3, half-life-3-demo) with answers from an independent Python oracle. Findings: 12 draft statement edits and none after release in half-life-3, and C-0001 and C-0002 there are reused identifiers.
- LAMB is an optional submodule of PULSE (`related/LAMB`, `update = none`). LAMB and LINKZ were inspected and not changed: both are clean, in sync and free of PULSE-dependent assumptions.
- Iteration 1 (PR #4 in clickbytes/PULSE, same day): rules A01–A05, relations and prose citations, the TOML registry of time-matters, a format detector and a workspace report over all 47 submodules (13 s, local read only). An independent review by the worker found 18 defects; all are fixed with regression tests. Read-only finding for the workspace owner: 40 of 47 submodules sit at the pinned commit, 1 is ahead (SEED-G, 7 commits), 1 behind (origins-of-organization, 69 commits), 5 diverge (quasars, fate-of-carbon, recurrent-abiogenesis-supplement, dessert, mass-confusion). Nothing in those projects was changed.
- Later the same day (PR #4 in clickbytes/PULSE): commands `retro`, `inbox`, `evidence` and statement-edit classes in `since`; four rounds of independent review by the worker, every finding fixed or recorded; history walks 20 times faster. Half-life-3: 11 records await a decision, 2 of them for the author; the withdrawal of C-0012 has no declared dependants and one prose citation.
- Iteration 2 (PR #5 in clickbytes/PULSE, from 17:07, three hours, lead with one Sonnet and one Haiku worker): the first read-only window of PULSE (egui), a view layer tested against independent oracles, a shared command registry (`pulse replay`), and a loopback control channel through which agents drive and photograph the real window. Read-only finding across the workspace (`pulse workspace --inbox`): 438 records wait for a decision in 20 projects, 63 of them for the author in 16 projects. Nothing in those projects was changed.
- Iteration 2 closed at 20:00: exit criteria X1–X9 met with evidence in `docs/ITERATIONS.md` of PULSE; CI green on ubuntu and windows; three security reviews; open: two control-channel items (K4, K11) and a first use of the window by a person.
- Iteration 3 (PR #6 in clickbytes/PULSE, 2026-12-15 from 20:23, continued 2026-12-16): closing open topics. A register of every review finding (`docs/OPEN-ITEMS.md`) with a status column; K4 and K11 of the control channel closed, several reader and workspace defects fixed with tests that fail on the old code, two fact checks of the documents, owner questions listed in `docs/OWNER-DECISIONS.md`. The real window runs in CI on Linux and Windows (on Windows through an opt-in wgpu renderer on the software adapter, since the hosted runner has no OpenGL 2). A third review was closed the same way; the register stands at 48 of 58 closed with no open bug.
- 2026-12-16, from 17:20 (PR #6 in clickbytes/PULSE): the main window of PULSE, planned in `docs/SHELL.md` and built in three steps. A start dialog over the user's project list (folders from anywhere on disk plus projects folders); a rail and a four-region docked layout with region toggles; an Explorer with the open project's records. Two reviews by a worker, their bugs fixed with tests; the real window passes its walkthrough and attack on the new layout.
- 2026-12-16, from 18:22 (PR #6 in clickbytes/PULSE): the PULSE window moved toward its prototype, after the owner's screenshot. Drawn rail icons and breadcrumbs; the Explorer in sections; a Relations document that draws the declared links around the selected record (1 or 2 hops), opened from the Inspector. Built with two workers and reviewed by a third, the review's bugs fixed with tests. The real window passes its walkthrough and attack.
- 2026-12-16, from 19:50 (PR #6 in clickbytes/PULSE): the PULSE window's look. First a research note on how to match the prototype (`docs/THEME.md`), then the work. The bundled Inter font in three weights (OFL); role tokens; square dock tabs; compact density; tinted pills; tracked captions; a violet status bar; the Relations canvas; and the prototype's own icons on the rail. Two workers helped. The real window passes its walkthrough and attack.

## 2026-12-15: corrections to the SEED import (second review; pull requests merged the same day)

- Two review passes of the import (the run's own coordinator and an independent reader) found that it misread FOUNDATION and promoted results early. Corrected in SEED and dessert: the Higgs-criticality tests are FOUNDATION forms (F1-end, F1+F2-end, tangency) with sourced inputs; they agree with SEED's E1 (170.973 against 170.97 GeV), lambda-verdict (M_h 132.03 against 131.97) and the tangency scale 4.8 × 10¹⁷ GeV; tangency's tension depends on how the top mass is read (chi2 3.5 to 30.6, 1 dof). FOUNDATION stays an open path. The '29 sigma' and 'falsified' of the entry below are withdrawn.
- The quark census was quark-only; the lepton-quark link through a common modulus was not tested (the next gate is one extra coupling per quark row). F009 and F010 were moved out of SEED `findings/` to a pending page until reproduction and the SEED-G dependency audit; the audit is requested in an issue of SEED-G (see [SEED-G candidate interchange](https://github.com/clickbytes/SEED-G/blob/main/docs/CANDIDATE_INTERCHANGE.md); the entry below wrongly called SEED-G's purpose unknown). New rows 25 to 27 in [CONSISTENCY.md](CONSISTENCY.md).

## 2026-12-15: SEED modular-flavour phase 3 imported (pull requests open, nothing merged)

- [SEED PR 199](https://github.com/clickbytes/SEED/pull/199): an external autonomous run (three hours, own history) is imported as `research/modular-flavour/` with a write-up ([docs/modular-flavour-phase3.md](https://github.com/clickbytes/SEED/blob/9c0fdac/docs/modular-flavour-phase3.md)), findings F009 and F010 (both marked imported, not reproduced), negatives, handoff, methodology rules 17 to 19. Result: negative with controls. Minimal A4/S4 modular lepton grammars fail with the modulus alone (chi2 274) and with P = 3 or 4 fit NuFIT and also fit 7 of 10 and 10 of 10 random targets; one modulus shared by the quark rows fails (0 of 599, chi2 5224); asymptotic-safety Higgs criticality is 29 sigma at M_Pl and not excluded for a free scale (chi2 3.4 to 8.8, depends on the top-mass input). Classification unchanged: no seed candidate. Sealed rows untouched.
- [dessert PR 7](https://github.com/clickbytes/dessert/pull/7): docs-only cross-reference of the asymptotic-safety scan in `docs/seed-uv-integration.md`; the `upstream/seed` submodule pointer is not moved until the SEED PR is merged.
- Open decisions for the owner: the branch-ranking bandit in the imported engine rewards recently falsified branches; next informative runs are A5 and held-out measurements. No other repository was changed (SEED-G was not touched: purpose unknown). README and caches are generated and were not edited.

## 2026-12-14: universal SEED scope alignment

- [Cross-repository scope and exact revisions](physics/SEED-SCOPE-2026-12-14.md). SEED broadens its goal; SEED-G defines a proposed candidate interchange; OBJECTIVITY, DESSERT and AVED preserve their scoped assumptions and receive proposed controls. UV session results await archive recovery and repository reproduction. Existing sealed rows and pins remain unchanged.

## 2026-12-11: campaign 003 — characteristic rigidity and criticality audit

- [T03 pencil candidate](physics/campaign-2026-12-11/T03-PENCIL-RESULT.md): replace radial analyticity by scaled derivative limits, use finite Hermitian pencil reference and analytic increment obstruction; explicit escape controls. Conditional link to classical property L; no general D1-077 closure.
- [H01 criticality audit](physics/campaign-2026-12-11/H01-CRITICALITY-RESULT.md): regular free-scale vs fixed-scale rank, active-face Schur curvature and smooth V3 matrix controls. AVED C-0058 already identifies degenerate zeros and local approximation; new control does not refute that scoped claim. No physical RG/matching run.
- [Frozen protocol](physics/campaign-2026-12-11/CAMPAIGN-003-PROTOCOL.md), 27 executed symbolic/numerical checks archived; [state](physics/campaign-2026-12-11/state.json). All changes lab-side on main; no upstream releases. 0/53 closed, pending full source gates and review.

## 2026-12-11: campaign 002 — finite-spectrum no-go extension and QCD scenario envelope

- [T03 multiband candidate](physics/campaign-2026-12-11/T03-MULTIBAND-RESULT.md): analytic conical branch rigidity plus finite periodic spectrum obstruction, arbitrary finite number of bands subject to explicit assumptions. [Protocol](physics/campaign-2026-12-11/T03-MULTIBAND-PROTOCOL.md), ten grouped executed controls, code and stdout archived. No independent review, upstream gate, novelty or D1-077 closure asserted.
- [PRISM sigma envelope](https://github.com/clickbytes/PRISM/blob/1c888d8cb9a8d889fef2b53825618b8d757c24fc/research/R00/sigma-envelope/RESULT.md): exact response determinant and 194481-point scenario, source-anchored sigma terms but no joint covariance or higher-order QCD validation. R00/R01 remain open.
- All 22 owner mainline references refreshed in [campaign overlay](physics/campaign-2026-12-11/state.json); full evidence/issue deduplication remains open. 0/53 closed. No unrelated upstream changes.

## 2026-12-11: campaign 001 — PRISM preflight and review handoff

- Time Matters [#45](https://github.com/clickbytes/time-matters/issues/45) records a bounded follow-up of #16, with the frozen protocol, proof, controls and remaining independent review. No upstream registry or version changed.
- PRISM [main preflight](https://github.com/clickbytes/PRISM/blob/b873434df562fa44d4d4a46d96ac41aca3dd12fe/research/R00/fixture-preflight/RESULT.md): synthetic QCD fixture rank 4→5 with the kaon row, duplicate row stays rank 4, nonlinear solve and finite differences pass. Code blob matched the local executed script. This is R00 preparation, not physical R01 closure or a new physical prediction. Source/covariance and boilerplate gates remain.
- [Campaign overlay](physics/campaign-2026-12-11/state.json): fixed graph completion 0/53, L00/P01 running, T01 blocked on full upstream gate, T03 provisional review. All scientific claims retain their upstream status.

## 2026-12-11: master campaign iteration 001 — analytic cone rigidity

- [Protocol](physics/campaign-2026-12-11/T03-PROTOCOL.md) frozen before symbolic execution; [result and proof](physics/campaign-2026-12-11/T03-RESULT.md), [script](physics/campaign-2026-12-11/verify.py), [stdout](physics/campaign-2026-12-11/verify-output.txt). Ten exact symbolic controls passed. Stronger candidate removes entire-mass assumption and permits mixed positive-definite quadratic forms. Independent review and upstream full gate outstanding.
- [Campaign overlay](physics/campaign-2026-12-11/state.json) records selected refreshed heads and blocked/review states. No task closure, no upstream claim promotion. Owner directed mainline work; Time Matters main remains untouched because its mandatory full test/build gate could not be run.

## 2026-12-11: master research graph across the laboratory

- [Master graph plan](physics/MASTER_GRAPH_PLAN.md) and [machine-readable DAG](physics/MASTER_GRAPH.json): 53 proposed work packets, 91 prerequisite edges, seven planning waves. Named owners, deliverables and stop conditions; priority on the independent D1-127 extension audit, matching/criticality and observation-led reconstruction. Actual model mutations retain D6 independently of scheduling.
- The plan coordinates existing research; it does not supersede upstream questions, the physics queue, author decisions or seals. No experiments or upstream changes made. Structural DAG checks passed at construction.

## 2026-12-11: cross-programme physics audit and candidate clock no-go extension

- [Research audit](physics/RESEARCH-AUDIT-2026-12-11.md): inspected central findings, key public research records and selected proofs; distinguished established physics, restricted mathematical results, model predictions and unresolved problems. No major open-problem solution asserted.
- [Candidate analytic extension of D1-127](physics/UNIVERSAL-CLOCK-NO-GO.md): isolate entire analyticity, momentum periodicity, rest normalization and a nondegenerate cone; proof sketch and review controls. D1-077 remains open. Novelty and independent verification pending.
- Cross-programme observability synthesis and proposed review priorities recorded. No changes to upstream claims, seals, submodule pins or existing work queue. No solver or upstream test suite rerun during this documentation pass.

## 2026-12-08 (evening): vacuum discharge worked; pull requests closed

- THEORY-OF-OBJECTIVITY: PRs #4 (DESI DR2 in decision-o5), #2 (CONTRIBUTORS.md) and #1 (related projects block, taken out of draft) reviewed and merged. Work on `main`: [`docs/discharge-plan.md`](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/blob/main/docs/discharge-plan.md) (the tree with status), `docs/discharge-literature.md`, `proofs/discharge.py` (H13, H14, rate, percolation, P0; 116 tests pass). Commit b5c07db.
- Correction of the entry below: with w₀, w_a free, Ω_K is within 1σ of flat (Table 5 of arXiv:2503.14738); the 2.1σ pull to open space holds only for a cosmological constant. `decision-o5.md` and `BETS.md` corrected.
- Verdict of the discharge branch: a mechanism, not an observable. One large step is anisotropic (NEG-4, estimate); small steps are a smooth w ≥ −1 fluid; whether nucleation changes ΔΛ is open. Stage 3 was run afterwards with BAO + Planck distance priors + three supernova samples: CPL Δχ² = 7.2 (Pantheon+), 10.4 (DES-Dovekie), 13.3 (Union3); a late step-down 3.6, 6.2, 8.5 (δ 8 to 16 %, at the lower bound of z_s). Kaloper–Westphal 2023 read from section 3 to its conclusions: only a single |q| > 1 step can act at today's Λ. A dipole test on Pantheon+ low-z supernovae: 4 % in H₀ before the 2M++ peculiar-velocity correction (about 6σ), 1.8 % after it (about 2.3σ); not decisive. The compressed CMB priors were checked against the Planck 2018 low-ℓ TT and EE, plik-lite and lensing likelihoods (Cobaya's native versions, installed from PyPI and GitHub, with CAMB): the gains grow to about 9.1 (CPL) and 6.0 (step), ranking unchanged. A first run omitted the A_planck prior from the objective; found by the A_planck = 1.02 result and fixed. The unbinned Planck NPIPE CamSpec joint fit (data downloaded; the Planck Legacy Archive returned HTTP 503) converged once the nested models were started at the ΛCDM minimum: CPL gains Δχ² ≈ 1.8, the step ≈ 0 (minimiser reliability about 3), against about 9 and 6 with plik-lite. The CMB likelihood choice matters at the level of the whole effect; the step is allowed, not demanded. Not done: the official `clik`, a dipole test with a model of the reconstruction's errors. G1b was decided from the PDF texts of Kaloper 2018 and Kaloper–Westphal 2023: a discharge changes the flux Q, so it belongs to the local form of O5, not the global one. Awkward results (h·r_d ≈ 85 from BAO alone, a step at z ≈ 0, two forms of the weak-gravity bound, a saturating rate) are analysed in `discharge-plan.md`, section *Puzzle pieces*.
- Reading levels: the arXiv HTML of Kaloper 2018, Kaloper–Westphal 2023 and Khoury–Muntz–Padilla 2026 came verbatim only in part; the plan says which parts.
- For dessert (F3), no change made there: the same thin-wall bubble calculation applies to the Higgs vacuum (a different vacuum, ε near the Planck scale). The pointer lives here and in BETS.md.
- Local state: a stash in physics/THEORY-OF-OBJECTIVITY holds only `docs/figures/thesis-progress.txt` (rewritten by a hook).

## 2026-12-08 (later): the open inputs as bets; vacuum energy first

- `physics/BETS.md`: the owner's working rule (first a small problem with a number, then the unknown), the four places where objectivity says it more simply, and each open field as a bet with its record.
- THEORY-OF-OBJECTIVITY [PR #4](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/pull/4): DESI DR2 read against O5's global bets. Ω_K = (2.3 ± 1.1) × 10⁻³ leaves closed space 2.1σ out; w₀ > −1 leans toward the transient. Proofs unchanged (107 pass); the fork stays the author's.
- Slip, corrected: the branch was first pushed to the old `clickbytes/objectivity` repository, a separate repository and not a redirect. The local checkout still has it as remote `old-objectivity`. The branch was deleted there.

## 2026-12-08: the physics domain gets a manager; the workspace is built

Done by Claude (Opus 5.5) at the owner's request, as manager of the physics and mathematics projects.

### Changes prepared earlier that day, applied

| Repository | Change | Pull request |
|---|---|---|
| SEED | `docs/seed-function.md` §9, the quantum world as a generator G(α, β). §3 adds the sum of the two lengths: its minimum is 2√2 l_Pl at x = 1/√2, and it is not the hyperbola's geometric vertex. The 77σ miss is now attributed to iteration 104, not 118 | [SEED#188](https://github.com/clickbytes/SEED/pull/188) |
| dessert | decision 0014, study P13 at state `idea` (the gauge couplings as a second meter) | [dessert#3](https://github.com/clickbytes/dessert/pull/3) |
| THEORY-OF-OBJECTIVITY | `CONTRIBUTORS.md` | [THEORY-OF-OBJECTIVITY#2](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/pull/2) |
| time-will-tell | roadmap phase 5 hands the ε(f) bound to AVED | [time-will-tell#1](https://github.com/clickbytes/time-will-tell/pull/1) |

Already done before this session: AVED created with step 1 on `version/0.1`, and time-will-tell rebuilt on research-boilerplate with its submodules.

Checks made while applying them:
- ħ/mc + 2Gm/c²: minimum 2√2 l_Pl.
- v/M_Pl = 2.02 × 10⁻¹⁷; y_e = 2.9 × 10⁻⁶.
- HRCM lattice step (D1-098) as a Compton mass: 1.2 × 10⁹ GeV if an atom is one carrier, 1.6 × 10⁴ GeV for separate constituents.
- Axion frequency table of time-will-tell.
- ToO D1: 2.34 × 10⁻⁷ s.

### The desert, read across the repositories

[`physics/DESERT.md`](physics/DESERT.md). One resident never meets F2 (dessert P9, P10). A vacuum-value singlet plus one seesaw neutrino meets F1 and F2 at y_N = 0.27, which gives M_N ≈ 4.5 × 10¹³ GeV (ToO L11; checked here at one loop). If the axion field also gives N its mass, the axion sits near 0.02–0.3 µeV rather than SMASH's 50–200 µeV [inference, for AVED].

Issues opened:
- [dessert#4](https://github.com/clickbytes/dessert/issues/4): P14, reproduce L11 with the validated instrument;
- [SEED#189](https://github.com/clickbytes/SEED/issues/189): `foundation.md` wording;
- [THEORY-OF-OBJECTIVITY#3](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/issues/3): reconcile R28 with L11;
- [AVED#1](https://github.com/clickbytes/AVED/issues/1): the F2 + seesaw branch;
- [time-will-tell#2](https://github.com/clickbytes/time-will-tell/issues/2): the 4–77 MHz band first.

### The workspace

This repository became the lab's workspace, checked out at the root of the lab's folder ([clickbytes#3](https://github.com/clickbytes/clickbytes/pull/3)):
- `domains.json` puts the 36 public projects in seven domains.
- Every project is a submodule at `<domain>/<repository>`, with `<domain>/STATUS.md` beside it, generated by `scripts/status.py`.
- `scripts/workspace.py` applies a local, untracked layout.
- The relations registry of [clickbytes#2](https://github.com/clickbytes/clickbytes/pull/2) was merged in and extended to every project, with 12 proposed edges.
- The README carries a generated domain index: relations and git submodules per project.
- [GERG#1](https://github.com/clickbytes/GERG/pull/1): the LGLBS cube is read from `$LGLBS_CUBE`, or else from the new `data/` folder.

Moves, by old folder → new place. Each project's Claude Code memory was copied to its new path.

| Old | New |
|---|---|
| seed, dessert, AVED, objectivity, time-matters, pradoxes-iteration-03, confusion, NICEIL | physics/SEED, dessert, AVED, THEORY-OF-OBJECTIVITY, time-matters, time-matters-paradox-studies, mass-confusion, NICEIL |
| quasars, ANDROMEDA, BABE | astrophysics/quasars, GERG, BABE |
| life-3, fate-of-carbon, half-life-3, half-life-3-demo, reasoning-trail, origins-of-organization, FORMULA-OF-LIFE | origins/… (life-3 → recurrent-abiogenesis-supplement) |
| NOVA, NOVA-X, matter | computation/NOVA, NOVA-X, MATTER |
| MOSAIC, SENSILICA, powershellx, UUL | systems/… |
| md-squared, md2-* | tooling/… |
| pradoxes (an old research-boilerplate clone) | replaced by a fresh clone at lab/research-boilerplate |
| private repositories (six) | private/ |
| personal repositories and tools | personal/ |
| data folders (the M31 cube, source PDFs, supplement PDFs) | data/ |
| unversioned studies (a supernova ledger near the Sun, a sky visualisation) | drafts/ |

**Still in the old place (a running process holds them):** time-will-tell, life (recurrent-abiogenesis), are-these-lifeforms-wannabies (lifeform-wannabies), RELIVE, and one personal folder. `python scripts/workspace.py --apply` finishes them once those processes are closed.

### Cleanup

**Removed: content held elsewhere** (on GitHub, or by an unpushed branch kept in its repository):
- **Worktrees:** two of SEED, three of time-matters, two of RELIVE, three inside recurrent-abiogenesis, one inside the supplement, and one agent worktree in a private repository.
- **Stale clones:**
  - a second copy of recurrent-abiogenesis with two worktrees (736 MB);
  - a second md-squared;
  - a nested second FORMULA-OF-LIFE;
  - the old research-boilerplate clone;
  - a RELIVE status snapshot.
- **Empty folders:** four.
- **Duplicate index clone:** the separate clone of this repository.

**Archived** in `_archive/2026-12-08/` (local only, ignored here):
- uncommitted files of the removed copies and worktrees, among them three Polish reports of the functional-memory study that exist on no branch;
- two skills from the boilerplate clone;
- a RELIVE preview image;
- loose scratch files from the workspace root.

**Broken by the cleanup:** recurrent-abiogenesis `analysis/obelisk_first_detection_sites.py` reads from the removed worktree `external/integration-worktree`. The data are on branch `integration/unify-research`. Fix pending the owner's choice: restore the worktree, or point the script at the branch.

### THEORY-OF-OBJECTIVITY contributors completed

At the owner's request, `CONTRIBUTORS.md` ([THEORY-OF-OBJECTIVITY#2](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/pull/2)) now lists every author the docs and proofs cite.
- **Alexander Friedmann** (with Lemaître, Robertson, Walker) had appeared only in the naming note, though his equations carry T5, E1, B3, L16 and H1–H10. He now has his own row.
- Thirteen more rows of cited authors were added.
- Michael Friedman (1983) and Brukner (2014) went to the reading list.

### Contributors per project (physics)

`scripts/contributors.py` builds [`physics/contributors/<project>.md`](physics/contributors/README.md) for the nine physics projects, at the head of each one's default branch (or its newest `version/*` branch when that is ahead). It reads the project's source records (`references.bib`, `sources/`, dessert's `literature/`), every arXiv identifier and DOI in its text, resolved to authors through arXiv and Crossref, and author-year citations in prose. Lookups are cached in `contributors.cache.json`. Each list has people, works with the project's own reading level, prose-only citations and unresolved identifiers.
- People: SEED 400, time-matters 1159, NICEIL 210, mass-confusion 153, ToO 110, AVED 71, dessert 66, time-will-tell 66, paradox-studies 48.
- Known noise: some prose-only rows are not people (KP, KPSZ, LZ, QM, MICROSCOPE). The ToO hand-written list stays authoritative for that project.
- Unresolved: 22 identifiers, mostly dataset DOIs of other registries (Zenodo, NIST, ScienceDB).
- **`CONTRIBUTORS.md` in every physics project** (the owner's request: every project of the list has one). The generated list is a PR in each repository, on the branch the list was built from: [SEED#190](https://github.com/clickbytes/SEED/pull/190), [dessert#5](https://github.com/clickbytes/dessert/pull/5), [AVED#2](https://github.com/clickbytes/AVED/pull/2), [time-matters#41](https://github.com/clickbytes/time-matters/pull/41), [time-matters-paradox-studies#32](https://github.com/clickbytes/time-matters-paradox-studies/pull/32), [time-will-tell#3](https://github.com/clickbytes/time-will-tell/pull/3), [mass-confusion#2](https://github.com/clickbytes/mass-confusion/pull/2), [NICEIL#1](https://github.com/clickbytes/NICEIL/pull/1). ToO keeps its hand-written list ([#2](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/pull/2)). The name is `CONTRIBUTORS.md`; the other domains have none yet.
- ToO's own `CONTRIBUTORS.md` also gained the naming note on Krutkov and Lemaître ([THEORY-OF-OBJECTIVITY#2](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/pull/2)).

### Merged (2026-12-08, at the owner's request)

All pull requests listed above are merged into their default branches (the version branch where the project works on one): clickbytes#2, #3, #4; SEED#188, #190; dessert#3, #5; THEORY-OF-OBJECTIVITY#2; time-will-tell#1, #3; GERG#1; AVED#2; time-matters#41; time-matters-paradox-studies#32; mass-confusion#2; NICEIL#1. Their checks passed, and none was merged over a failing check. Four pull requests by others stay open and were not touched: time-matters#31, time-matters-paradox-studies#29 and #31, mass-confusion#1. The five issues of the desert note (dessert#4, SEED#189, ToO#3, AVED#1, time-will-tell#2) stay open: they are the work, not a change.

### Merged after review (2026-12-08, evening)

Five pull requests by others, and one of mine, were examined before merging. Rule: merge only what does not change existing content and passes the project's own gate, compared before and after the change.
- **Merged:** clickbytes#6 (the compile workflow staged a removed `status/` folder; main was red), the relations blocks of mass-confusion#1, time-matters-paradox-studies#31, MATTER#36, NOVA#1, NOVA-X#31, quasars#7, and time-matters#42 (new; the only project with a declared edge and no block). Each adds 8 to 28 lines, removes none, and equals what `scripts/relations.py render` prints for the project.
- **time-matters-paradox-studies#29 (release 0.3.0)** merged too: the trial merge with #31 was clean and the project's gate passed. `release.yml` published tag and release `v0.3.0`.
- **mass-confusion#1:** the project's gate fails one test (`analysis/results/scales.csv` differs from a fresh computation) both before and after the block, so the block is not the cause. The block adds one validator warning (`Q-0008` typed into the template). That repository's `main` receives only releases, so the block is on `version/0.1` and reaches `main` with the next release; until then the registry check lists it.
- **NOVA-X#31:** `repro (macos-latest)` had been cancelled, not failed; a rerun passed.
- **Not merged:** time-matters#31 (P15, the grandfather paradox): four days old, conflicts with main in `CHANGELOG.md`, `README.md`, `claims/README.md` and `registry/d1.toml`, and its `pytest` and `render` checks failed. It needs rebuilding on main by its author.

### The objectivist and the relativistic model, and a model in the middle

At the owner's request, [`physics/MODELS-ABC.md`](physics/MODELS-ABC.md) with [`scripts/models_abc.py`](scripts/models_abc.py) and a figure. One family, m_A(U) = m_A(0) exp[−(κ + ε q_A)U]: B (relativistic) is κ = ε = 0, A (objectivist) has the composition-dependent ε of O6, and C (the carrier of time, the note's own construction) has a universal κ and ε = 0, which is general relativity with G_eff = (1 + κ)G. The equations (clock ratio exp[−ε(q_A − q_B)U], free fall, η) are checked symbolically; the numbers reproduce ToO N1 and N2 (q_Ti − q_Pt = −2.83 × 10⁻³, ε < 2.5 × 10⁻¹²). Iteration 1 gave the carrier its own dynamics (`scripts/carrier.py`, §7): κ = α_S α_u becomes γ − 1 = −2κ/(1 + κ), bounded by Cassini at κ < 1.25 × 10⁻⁵, which with MICROSCOPE makes the coupling universal to 2 × 10⁻⁷. Result: along ε the middle has no room of its own, since A is squeezed against B by MICROSCOPE; what separates C from B is the ontology, not an observable.

### Findings about the repositories

- **Submodule cycle:** THEORY-OF-OBJECTIVITY holds time-matters, which holds THEORY-OF-OBJECTIVITY. The READMEs of THEORY-OF-OBJECTIVITY and time-will-tell still recommend `--recurse-submodules`; a recursive clone of time-will-tell checks out 28 repositories.
- **Pins drift:** dessert is pinned at five different commits across the lab.
- **Repository rename:** `clickbytes/seed` is now `clickbytes/SEED`.

**2026-12-09.** Converged MCMC for CPL with the unbinned CamSpec NPIPE joint likelihood (four chains, R̂ 1.005, 1.008, 1.05): w = −0.86 ± 0.05, w_a = −0.47 ± 0.19. This corrects an earlier note that the posterior was centred on ΛCDM, which was the burn-in of one chain. The step-down chains did not converge. Still not done: the official `clik` (Planck archive HTTP 503), the algebra of KMP V.B to VI.

## 2026-12-08, late evening: where the desert, objectivity and relativity meet

- `physics/JUNCTION.md`: reads DESERT.md, MODELS-ABC.md, BETS.md and the unlanded dessert P14/P15 patches (`physics/foundation/dessert-P14-P15.zip`) together.
- Exploratory (no frozen plan, SEED three-loop engine): F1 at the end scale moves the top mass by only 0.03 GeV across M_Pl, M_Pl/√2 and M_Pl/√(8π); F2 at the end scale changes by a factor 1.9 (+1.33e-4 → +7.0e-5). Tangency (P14) gives M_t = 170.776 GeV, touching at 4.8e17 GeV, where β_λ = 0 automatically and the end scale does not enter.
- Consequence proposed: the objective form of FOUNDATION is tangency; ToO L11's M_N inherits the end-scale ambiguity (~40 %); the two-resident requirement and desert fork (a) become conditional. Plan for the next hour in JUNCTION.md §5 (land P14/P15, renumber dessert#4 to P16, freeze and run P16).

## 2026-12-09: MATTER 0.28.0, the track

- **Released** clickbytes/MATTER v0.28.0 (PR #37, merged at the author's instruction). I-0028 answered Q-0026 with the author's decisions of 2026-12-09: D-0007 (the core is a ledger; numerical work in declared modules outside it, each call recorded and counted), D-0008 (baseline the remaining cases first, starting with cases from the other labs), D-0009 (one core, vocabularies per domain, modules outside; a concept enters the core only when two independent domains need it). Part 2 of the formulation changed; T-0004 and T-0008 closed.
- `reviews/2026-12-09-lab-cases.md`: 12 kinds of knowledge problem found across 31 workspace repositories (keyword search and samples). Queue: Q-0027 (absent within a search scope; fate-of-carbon, recurrent-abiogenesis-supplement, GERG), Q-0028 (convention dependence; physics and radiocarbon), Q-0029 (shared lineage; NICEIL), Q-0030 (what a value is about; half-life-3), Q-0031 (pages of mathematics, small structural statement; AVED first).
- The Tare design (repository `clickbytes/tare`, withdrawn) is kept in MATTER as `reviews/2026-12-09-tare-proposal.md`; the repository itself still waits for deletion (needs the `delete_repo` scope).
- Merged clickbytes#8 (MODELS-ABC) and clickbytes#9 (JUNCTION, LOG conflict resolved by keeping both entries).

## 2026-12-09: aligning SEED, dessert, AVED and ToO

- `physics/ALIGNMENT.md`: one owner per shared fact (FOUNDATION forms, "empty", top inputs, Λ_I, seesaw window, axion window, E15, P14 to P20, the three worlds), the conflicts, and an ordered update list. Highest priority: the instability scale (AVED C-0011: dessert engine 1.48 × 10¹¹ GeV against SMASH's printed 6.5 × 10¹² at the same inputs; AVED gate G1 failed) and landing dessert P14 to P20 with the P20 correction.
- Review of an outside analysis ("empty desert + FOUNDATION = Shaposhnikov's programme"): two errors (heavy N below about 10^13.5 GeV are invisible to the meter, so the νMSM is not forced; E15 assumes the νMSM rather than confirming it), two overstatements (the read-out can supply about 0.5 of 1.8 GeV; the Salvio record in the workspace is about axions and right-handed neutrinos). Three worlds instead of two. Recorded in ALIGNMENT.md §1 and §2.
- MATTER: the same facts recorded as `reviews/2026-12-09-physics-alignment.md` (input to Q-0028 and Q-0031).

## 2026-12-09: MATTER use-case issues

- clickbytes/MATTER issues #45 to #60 (labels `use-case`, `lab-case`, `beyond-lab`) and the pinned overview #61: sixteen problems a full MATTER would solve. Twelve arose in the lab: stale shared facts, conventions, absence within a search scope, circular evidence, the wrong object, shared lineage, disagreeing computations (Λ_I), stale agents, lost artefacts, failed instruments, two senses of "empty", structure behind pages of mathematics. Four lie beyond it: replication, systematic reviews, standards, AI teams. Each names where the problem happened, what MATTER would do, and the baseline test that decides it; none claims that MATTER is already better than a plain registry.

## 2026-12-09: ALIGNMENT.md after AVED 0.5.0 and 0.6.0

- `physics/ALIGNMENT.md` §5: AVED's new results set against the other repositories. Λ_I is still unexplained, and the seal rests on the same engine. AVED's CI skips the numerical tests (no numpy). The n_s tension appears only with DESI and presses world A as well, so it separates prescriptions, not worlds. AVED's Yukawa bracket (Q-0015) may coincide with THEORY-OF-OBJECTIVITY L11's y_N = 0.27; this needs a check of what y4 denotes. The KSVZ quark in α_s needs a dessert patch.

## 2026-12-09: ALIGNMENT.md checklist, and a correction

- `physics/ALIGNMENT.md` §6: what to fill in, by repository (AVED A1 to A8, dessert D1 to D5, SEED S1 to S3, THEORY-OF-OBJECTIVITY T1 to T3, workspace W1 to W3, MATTER M1 to M3), with what blocks what.
- Correction in §5: AVED's y4 is ΣY⁴/(16π² λ_σ), so its bracket does not coincide with L11's y_N = 0.27; the remark of the previous entry is withdrawn.

## 2026-12-09: lab/PLAN.md, the lab plan

- `lab/PLAN.md`: a sweep of the 31 repositories (releases, pull requests, issues, CI), AVED at 0.8.0 and MATTER at 0.32.0. Eighteen ordered actions and thirteen decisions for the author. First: the instability scale, AVED's CI, the boilerplate's release fault, five out-of-date issues of 2026-12-08 (time-will-tell's band among them), and a plain registry of shared facts in the workspace, which MATTER's six ties recommend.
- From AVED 0.7 and 0.8: ALIGNMENT §6 items A4, A6 and A8 are done or closed (V2 bounds the Yukawas; the KSVZ quark is negligible; the hashes are published).

## 2026-12-09: lab/PLAN.md §5, the execution tree

- Nine stages of changes the manager applies: the workspace (with `facts.toml` and its checker), five out-of-date issues, SEED, THEORY-OF-OBJECTIVITY, dessert patches, an AVED hand-off, the boilerplate's release fault, MATTER's issues, and the closing pins. Not yet run.

## 2026-12-09: stage 1 of the execution tree (workspace)

- `physics/DESERT.md`: an update banner (fork (a) and section 4 superseded in part; three worlds); the three lines that quote the old window are marked superseded.
- `physics/ALIGNMENT.md` §7: AVED 0.7 and 0.8 (A4, A6, A8 closed), the sealed addendum, and the 2/L remark, marked as an inference to be checked in AVED.
- `physics/QUEUE.md` (first tracked here): item 1 no longer blocked.
- `CONSISTENCY.md` rows 20 to 24: the forms of FOUNDATION, the instability scale, the axion window, two senses of "empty", what E15 tests.
- `facts.toml`, `scripts/facts.py`, `scripts/test_facts.py`: six shared facts with one owner each, and a checker for stale citations. First run: four stale citations, all in SEED and dessert ("F1 and F2 predict no mass"), which stages 3 and 5 address. The checker exits 0 unless run with `--strict`: it would fail every run until those land.
- The status files are not regenerated by hand: the `compile` workflow rewrites them on every push to `main`.

## 2026-12-09: the execution tree run (stages 1 to 9)

- Merged: clickbytes #18 (workspace), SEED #191 (four forms of FOUNDATION, "no mass" for one resident, E15 note), THEORY-OF-OBJECTIVITY #5 (L11 conditional; closes #3), research-boilerplate #7 (`--decide` in the bootstrap state; closes #6).
- Open for the author or the session of the project: THEORY-OF-OBJECTIVITY #6 (tangency proposal), AVED #11 (numpy in CI, green) and AVED #12 (hand-off issue).
- Closed as out of date: SEED #189, AVED #1. Commented: dessert #4, ToO #3, time-will-tell #2 (retitled). MATTER #45, #46, #47, #51, #55, #56 and #61 carry the results of iterations 29 to 32.
- Delivered as a patch, not pushed: dessert notes (README, a note under E15) in `physics/dessert/suppl/dessert-notes-2026-12-09/`.
- Found: GERG's red release run is not the boilerplate's fault; a claim was merged under a tagged version.
- `lab/PLAN.md` §6 holds the report.

## 2026-12-09: review of the execution tree

- AVED #11 (numpy in CI) closed on review: it would not have made the numerical tests run (the engine submodule is missing), so its green checks showed nothing; the AVED session's branch `research/ci-analyses` (T-0020) is the fix and needs a pull request from that session. AVED #12 corrected.
- THEORY-OF-OBJECTIVITY #6 (tangency proposal) merged on the author's order.
- The numbers written into SEED, THEORY-OF-OBJECTIVITY and the proposal were re-checked against `physics/JUNCTION.md`: they agree.
- Not merged: the dessert patch (the owner's).

## 2026-12-09: lab/RUN-PLAN.md, one agent per repository

- A plan for a 45-minute run: five agents (AVED: the instability scale; THEORY-OF-OBJECTIVITY: L11 under tangency; dessert: what rests on the instability scale, as a patch; SEED: the sealed rows against the question tree; MATTER: Q-0029). The question tree of the lab ("does FOUNDATION hold, and which world is ours"), the rules that keep the run consistent, the report format, and what each outcome would decide. Not yet run.

## 2026-12-09: the run of five agents (lab/RUN-PLAN.md)

- THEORY-OF-OBJECTIVITY #7 merged: under tangency two residents fix no neutrino mass (a family, y_N from 0 to 0.27); L11's y_N = 0.273 is the edge of the family, and at the reduced Planck mass it is 0.171 (M_N by a factor 2.6). JUNCTION's "about 40 %" corrected; DESERT.md's fixed M_N marked superseded.
- AVED: the instability-scale gap is not a difference of definition (SMASH also uses λ = 0; λ_eff = 0 closes 0.79 of 1.64 decades; the engine reproduces Buttazzo et al.). **Held**: the work (#13) used Q-0017, I-0009 and C-0050, which another session took for its own version 0.9 (#15) a minute earlier; to be renumbered as 0.10. AVED #14 (CI runs the numerical tests, T-0020) merged.
- dessert: an audit of the 24 places that rest on the instability scale, delivered as a patch (`physics/dessert/suppl/dessert-instability-audit-2026-12-09/`), with a manager's note.
- SEED #192 merged: `docs/sealed-rows-map.md` (every sealed row against the worlds and the forms; no row assumes tangency; no row tests world B alone) and `handoff.md` brought to 2026-12-09.
- MATTER 0.33.0 released (#64): Q-0029, shared lineage, a seventh tie.
- `facts.toml`: the instability-scale fact with its definition; new facts `l11-mass` and `sealed-rows-forms`. `lab/CONCLUSIONS.md`: the question tree with each node's state. The five agents' reports are in `lab/runs/2026-12-09/`.

## 2026-12-09: the run, round two

- SEED #193 merged: a proposal (not sealed) for a row that singles out world B. THEORY-OF-OBJECTIVITY #8 merged: the tangency proposal records the result of L11 under tangency.
- dessert: a patch for the literature note on 1307.3536 (§4.3, eq. 67; the engine's "Λ_I" is Buttazzo et al.'s Λ_λ), in `physics/dessert/suppl/dessert-literature-1307-3536-2026-12-09/`.
- A read-only study of SMASH's y_t matching: no matching order reproduces SMASH's 6.5e12 GeV; it equals a top mass 0.69 GeV lower (not 1.6 GeV); SMASH's other sections give about 1e11 GeV. `lab/CONCLUSIONS.md` and `facts.toml` updated; reports in `lab/runs/2026-12-09/round2-*.md`.

## 2026-12-09: THEORY-OF-OBJECTIVITY renamed SPECIAL-THEORY-OF-OBJECTIVITY

- At the author's request the public repository is renamed `clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY`. GitHub redirects the old repository URLs; the GitHub Pages site does not redirect, so the repository's own links, badges, site address and build URL change in its pull request 9.
- Workspace: `.gitmodules` URL, `domains.json` name, `relations.toml` (and `RELATIONS.md` regenerated), `facts.toml`. The submodule keeps its path `physics/THEORY-OF-OBJECTIVITY`: moving the folder failed (it is held open locally); a later change of path is one `git mv` and a `domains.json` edit.
- Left for follow-up: the generated relations blocks in the READMEs of SEED, quasars, time-matters and mass-confusion name the old title (`python scripts/relations.py render <name>` in each, by pull request); `findings/THEORY-OF-OBJECTIVITY.json` is the compiler's cache under the old name; the document's own title ("the General Theory of Objectivity") is unchanged, the author's call.

## 2026-12-09: the run, round three (dessert)

- dessert, as a patch (`physics/dessert/suppl/dessert-n-bound-2026-12-09/`): the meter's bound on the heavy-neutrino mass as a function of the light neutrino mass (one and three degenerate N, 0.001 to 0.1 eV), reproducing P5 at 0.0502 eV. The bound stays at least 3.9 decades above the thermal-leptogenesis floor, so world B has no kill line from the meter. `facts.toml` (new fact `seesaw-bound-world-b`) and `lab/CONCLUSIONS.md` (node W) updated; report in `lab/runs/2026-12-09/round3-dessert.md`.

## 2026-12-09: the run, round four; relations blocks after the rename

- Round four (read-only, `lab/runs/2026-12-09/round4-yt-term.md`): the y_t term behind the engine–SMASH offset is not Hempfling and Kniehl's electroweak correction (wrong sign); three candidates of the right size remain (four-loop QCD, the scale of y_t, the vev). CONCLUSIONS node I and `facts.toml` updated; AVED issue 12 informed.
- After the rename to SPECIAL-THEORY-OF-OBJECTIVITY: relations blocks regenerated in SEED (#194) and quasars (#8), merged; dessert as a patch (`physics/dessert/suppl/dessert-readme-relations-2026-12-09/`). mass-confusion builds its README from a template and time-matters is out of scope: left.
- SEED #195 merged: `docs/foundation.md` carries the result of L11 under tangency (no mass).

## 2026-12-09: the run, round five (dessert)

- dessert, as a patch (`physics/dessert/suppl/dessert-yt-4loop-2026-12-09/`): the engine uses a four-loop QCD term (−0.00105) for the critical mass but not for Λ; with it Λ moves +0.3 decade, with Buttazzo et al.'s estimate +0.7 to +0.9. P10's window moves 0.4σ to 1.1σ. CONCLUSIONS node I and `facts.toml` updated; report in `lab/runs/2026-12-09/round5-dessert.md`.

## 2026-12-09: the run, round six

- Read-only (`lab/runs/2026-12-09/round6-4loop.md`): the exact four-loop QCD shift of y_t(M_t) is −0.00118 ± 0.00003 (Marquard et al.); Buttazzo et al.'s −0.00244 is an older estimate, the engine's −0.00104 is 12 % low. Four-loop QCD explains about 0.4 of the engine–SMASH offset. CONCLUSIONS node I, `facts.toml` and ALIGNMENT unchanged in status (disputed); AVED issue 12 informed; dessert's `dyt4` fix is the owner's.

## 2026-12-09: the run, round seven

- Read-only (`lab/runs/2026-12-09/round7-vev-scale.md`): Hempfling and Kniehl's full one-loop electroweak term agrees with Buttazzo et al. (round four's +1.5 % withdrawn); no consistent literal reading of SMASH's prescription produces the missing −0.0023 in y_t. Node I: the offset most likely lies in SMASH's numerics; closing it needs SMASH's code. CONCLUSIONS, `facts.toml` updated; AVED issue 12 informed.

## 2026-12-09: the run, round eight (dessert)

- dessert, as a patch (`physics/dessert/suppl/dessert-dyt4-exact-2026-12-09/`): the exact four-loop term in `critical.dyt4` (Marquard et al., −0.001175 at 172.5 GeV); the four-loop critical top mass moves +0.024 GeV. It fails one pinned test (E14's centre) by design: the owner decides whether to keep the old formula for E14 or move the pin, and whether Λ should use the term. Report `lab/runs/2026-12-09/round8-dessert.md`.
- Coordinator: patch 0003 added to `dessert-dyt4-exact-2026-12-09` (citation label in `qcd.py`, `pole_mass` docstring). All twelve dessert patches of the day apply in sequence on a fresh clone; the order is in `physics/dessert/suppl/ORDER-2026-12-09.md` (local, beside the patches).
- mass-confusion #3 merged: the related-projects block added through `tools/readme-template.md`. Its `build.py --test` fails one test on `main` as well (a last-digit rounding in `analysis/results/scales.csv`), reported as mass-confusion #4, not fixed; no Actions run has ever been recorded there. Relations blocks now missing only in dessert (patch delivered) and time-matters (out of scope).

## 2026-12-09: THEORY-OF-OBJECTIVITY is now SPECIAL-THEORY-OF-OBJECTIVITY (workspace and satellites)

- The repository was renamed on GitHub; GitHub redirects old repository URLs, GitHub Pages does not. Merged earlier: THEORY-OF-OBJECTIVITY #9, #10; SEED #194, #196; quasars #8; mass-confusion #3; AVED #17; clickbytes #25 (`.gitmodules` URL, `domains.json`, `relations.toml`, `RELATIONS.md`, `facts.toml`). Merged now: time-matters #43 (submodule URL, WORKFLOW, unreleased changelog entry, related block).
- dessert, as a patch only (`physics/dessert/suppl/dessert-rename-framework-2026-12-09/`, item 8 of `ORDER-2026-12-09.md`): FRAMEWORK.md. All thirteen dessert patches apply in order on a fresh clone with `git am --3way`.
- This workspace: the name replaced in the living documents (README, GLOSSARY, CONSISTENCY, `lab/PLAN.md`, `lab/RUN-PLAN.md`, `lab/CONCLUSIONS.md`, `physics/` ALIGNMENT, JUNCTION, DESERT, BETS, MODELS-ABC, STATUS, `scripts/models_abc.py`, the note in `relations.toml` and `RELATIONS.md` regenerated); `physics/contributors/THEORY-OF-OBJECTIVITY.md` renamed to `SPECIAL-THEORY-OF-OBJECTIVITY.md`, as `scripts/contributors.py` names files by the `domains.json` name. `findings/SPECIAL-THEORY-OF-OBJECTIVITY.json` already existed and no old file was tracked.
- Not changed: past LOG entries, `lab/runs/`, reviews and handoffs. The local submodule path `physics/THEORY-OF-OBJECTIVITY` (in `.gitmodules` and `domains.json`) stays: `git mv` failed again with Permission denied because the folder is held open; rename it once nothing has it open.
- Checks: `unittest` of `test_status`, `test_relations`, `test_facts` pass; `relations.py check` is clean.

## 2026-12-09: repairs after the rename; where the weight goes

- mass-confusion: GitHub Actions had never run there although its workflows were active; re-enabled (toggled off and on through the API). #5 merged: the scales table is compared as numbers (closes #4, a last-digit rounding boundary). #6 merged: `release.py --decide` ported from research-boilerplate #7 (the first release run on main had refused a bootstrap push); release now green.
- Not repaired (others' decisions): time-will-tell's release refuses for the same bootstrap reason (its future is the author's); fate-of-carbon's and GERG's refuse because reader files changed under a tag (a new version is the author's). The local folder `physics/THEORY-OF-OBJECTIVITY` cannot be renamed while VS Code and other sessions hold it.
- `lab/CONCLUSIONS.md` §5: the weight moves to AVED's inflationary predictions and to whether α (the frame) is physical, the question of SPECIAL-THEORY-OF-OBJECTIVITY.

## 2026-12-09: the old site address of SPECIAL-THEORY-OF-OBJECTIVITY redirects

- GitHub Pages does not follow repository renames, so `clickbytes.github.io/THEORY-OF-OBJECTIVITY/` returned 404. A new public repository `clickbytes/clickbytes.github.io` (the organisation's Pages site) holds only redirects: `THEORY-OF-OBJECTIVITY/index.html` and a `404.html` that sends every old path to the same path under `/SPECIAL-THEORY-OF-OBJECTIVITY/`. Checked: the old address answers 200 and redirects; the new site is unchanged.
- The repository's description is set ("The Special Theory of Objectivity: …").
- Left as decided: the local folder `physics/THEORY-OF-OBJECTIVITY` keeps its name (the author's call, to avoid disturbing other sessions); historical records keep the old name; dessert's two patches wait for its owner.

## 2026-12-09: public domain (CC0 1.0) across the lab

- At the author's request every project's own work is dedicated to the public domain (CC0 1.0); no rights are claimed. Third-party material keeps its licence and is listed in each project's `CREDITS.md` and marked in `REUSE.toml`. The README of each project carries the author's note: "If you think I deserve a contribution, please put my name somewhere in credits list. That should warm my heart <3".
- The pattern is research-boilerplate #8; the workspace follows here; ten agents carry it into the other repositories by pull request, reviewed by the coordinator. Full texts whose licence forbids redistribution are removed from recurrent-abiogenesis and origins-of-organization (DOI and SHA-256 kept in `REMOVED.md`); purging them from git history waits for the author's decision. Forks keep their upstream licences.

## 2026-12-09: the public-domain change is in every repository

- Merged after review, each with `LICENSE` (CC0 1.0), `CREDITS.md`, `REUSE.toml` and the README note: AVED #20, BABE #23, FORMULA-OF-LIFE #16, GERG #2, LAMB #1, LINKZ #2, MATTER #66, MOSAIC #2, NICEIL #2, NOVA #2, NOVA-X #32, RELIVE #123, SEED #197, SENSILICA #38, SPECIAL-THEORY-OF-OBJECTIVITY #12, clickbytes.github.io #1, fate-of-carbon #10, half-life-3 #22, half-life-3-demo #80, lifeform-wannabies #18, mass-confusion #7, origins-of-organization #15, powershellx #1, prompt-syntax-operators #1, quasars #9, reasoning-trail #2, recurrent-abiogenesis #22, recurrent-abiogenesis-supplement #4, time-matters #44, time-matters-paradox-studies #33, time-will-tell #4. research-boilerplate #9: the validator no longer reads "CC0 1.0" or "<3" in the README template as a number.
- Fixes made in review: recurrent-abiogenesis marks every kept full text and record in `sources/` and `analysis/archive/` with its folder's licence, so none falls under the CC0 default; prompt-syntax-operators drops the project's own MIT text; GERG's template test allows the licence name; lifeform-wannabies records the author's licence decision where its migration rule asks for one; reasoning-trail names the author and the census copy's licence.
- Removed from the current tree (DOI and SHA-256 kept in `REMOVED.md`): nine files in recurrent-abiogenesis; the Frantz and Granick article with 116 images derived from it, and three theses and a review, in origins-of-organization. They stay in git history until the author decides on a purge.
- dessert: patch `suppl/dessert-cc0-2026-12-09/` (item 9 of `ORDER-2026-12-09.md`), not applied. UUL is empty; forks keep their upstream licences.
- Known: the NOVA-X macOS reproduction job fails now and then on an identical commit (it passed in the sibling run); the README validator of projects made from the template keeps one warning until they take research-boilerplate #9.

## 2026-12-09: plan of a referee's audit of the physics programme

- `lab/AUDIT-PLAN-2026-12-09.md`: a tree of 47 agent tasks (19 Haiku, 28 Sonnet) in nine branches: independence of evidence, novelty and prior work, the frame question, sealing and the choice of data, the registers of claims, provenance of inputs, licences, structure, and SPECIAL-THEORY-OF-OBJECTIVITY; then the coordinator's synthesis. The audit only reads; repairs are planned after it. Not yet run.
- 2026-12-16 21:55 PULSE: depth pass from THEME-COMPARE.md (lead plus three Sonnet workers): Explorer bands and icon rows, Inspector card with direct relations, timeline card, centred filter, status bar, queue bands, side tree clamped to 200-320 px; pushed bfed08a to PR #6 (iter/it3-closing).
