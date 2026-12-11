# Aligning SEED, dessert, AVED and SPECIAL-THEORY-OF-OBJECTIVITY

Coordination note of the physics domain, synchronized 2026-12-11. It holds no result of its own. It lists the facts that several repositories use, says which repository owns each, marks where the repositories disagree or are out of date, and gives the order in which to update them. Sections 5 to 8 record the earlier 2026-12-09 state; section 9 is the current AVED and lab update.

**What was read for this update (2026-12-11):**

| Repository | What was read |
|---|---|
| SEED (`master`) | `docs/foundation.md`, `docs/predictions.md`, `docs/leads.md` |
| dessert (`main`) | `CHARTER.md`, `README.md`, the P3 and P5 reports |
| dessert (patches, not on `main`) | P14 and P15 in `physics/foundation/dessert-P14-P15.zip`. P16 to P20 are not in the workspace |
| AVED (`main`, v0.14.0) | `HYPOTHESIS.md`, `README.md`, `CHANGELOG.md`, C-0051, C-0059, Q-0005, I-0014, and the December seal addenda |
| SPECIAL-THEORY-OF-OBJECTIVITY | `README.md`, the archived `seed_lambda` handover |
| workspace notes | DESERT.md, JUNCTION.md, BETS.md, MODELS-ABC.md |

`physics/big-unknown` exists only locally; it has no GitHub repository.

## 1. Shared facts: owner, value, consistency

| Fact | Owner (proposed) | What the repositories say now | State |
|---|---|---|---|
| **FOUNDATION, its forms** | SEED | SEED `foundation.md`: F1 and F2 *at* M_Pl = 1.22 × 10¹⁹ GeV (end point). dessert P14/P15 (patches): tangency, min_μ λ = 0, invariant under the end scale. AVED C-0006: tangency of the flattest valley (V2); C-0001 (F1) withdrawn. ToO L7/L11: F1 and F2 at the end point. JUNCTION.md (exploratory): F1 moves M_t by 0.03 GeV across M_Pl, M_Pl/√2 and M_Pl/√(8π), F2 by a factor 1.9 | **conflict**: the owner states the end-point form, two users use tangency |
| **"Empty desert"** | dessert | CHARTER: \|D\| < B = 0.0019 (by the meter). AVED: the same. Outside analyses sometimes read it as "no particles at all" | consistent in the records; the literal reading must be named when it is used (section 3) |
| **Top-mass inputs** | dessert P7 | SEED iteration 134: 172.57 GeV (PDG 2024). dessert row A: 172.60 (PDG 2026). AVED: row A, and SMASH's 172.38 for its gate | consistent if the two instruments are never put in one table (rule 13 of the master prompt) |
| **Instability scale Lambda_I** | dessert | AVED C-0051 confirms both engine and SMASH define the scale by lambda = 0; lambda_eff = 0 closes 0.79 of the original 1.64-decade gap, leaving 0.85 decades. Later lab review finds the engine sound against Buttazzo et al.; the residual origin remains unresolved, and SMASH publishes neither code nor its y_t input. The lab reported a 0.61-0.69 GeV equivalent top-mass shift when matching curves; this is not proof of a specific matching cause. | **Unresolved; do not assign the origin.** Keep dependent windows conditional on the adopted engine pending owner review of dessert patches or further SMASH evidence. |
| **Seesaw visible to the meter** | dessert P5 | \|D\| > B above M_N = 10^13.79 GeV (one N) or 10^13.48 (three). Below that the seesaw is invisible | consistent. ToO L11's M_N = 4.5 × 10¹³ (10^13.65) sits in the visible band by construction, and is conditional on the end-point F2 (JUNCTION) |
| **Axion window** | AVED | DESERT.md fork (a): 0.02–0.3 µeV (from F2 with two residents). AVED and SMASH-V2: 50–200 µeV. AVED C-0003: m_A ≈ 57 µeV × (10¹¹ GeV / f_A) | DESERT.md is **out of date** |
| **E15 (Σm_ν = 0.059 eV)** | dessert (sealed), SEED (pointer) | its premise, lightest neutrino below 10⁻⁵ eV, is cited from the νMSM (P5, L3) | consistent, but **E15 tests only the literal empty desert (νMSM)**, not every empty desert. A note is owed; the seal is not changed |
| **Studies P14 to P20** | dessert | only patches; the owner works on dessert locally | every citation of them (AVED, JUNCTION, master prompt) is to unlanded work |
| **Three candidate worlds** | AVED (Q-0005, still proposed) | A: literally empty (nuMSM, Higgs inflation). B: empty by the meter (seesaw below about 10^13 GeV). C: populated (SMASH-V2). SEED has a proposal for a joint row that can single out B, but it is not sealed. I-0014 finds alpha_run tests the chain and does not decide between the inflationary readings; r remains the branch decider. | The measurement table is incomplete: the axion-side and LiteBIRD rows remain open. |

## 2. What to update, where, and how

| # | Repository | Change | How | Priority |
|---|---|---|---|---|
| 1 | **dessert + AVED** | Resolve Λ_I: dessert engine against SMASH's printed 6.5 × 10¹² at the same inputs. Candidate causes: matching, loop order, the definition of Λ_I, SMASH's own inputs. Gate: reproduce Buttazzo et al. (1307.3536) Λ_I at their reference point | AVED, as the next iteration on its gate (it owns the failed G1); the fix to the engine as a patch for dessert | **1** |
| 2 | **dessert** | Land P14 to P20 (the owner's local work), with the P20 correction: the bound r < 3 × 10⁻⁸ assumes the barrier at Λ_I with the measured top; the test reads "r detected and top truly 172.6, so the desert is populated" | the owner; patches are ready (P14, P15 in the workspace; P16 to P20 in the owner's files) | **1** |
| 3 | **SEED** | `docs/foundation.md`: state four forms (F1 and F2 at an end point, tangency, V2 with a resident), say which is invariant under the end scale, and mark F2 at an end point as depending on the convention. Add the note to E15's pointer | PR to SEED (master) | 2 |
| 4 | **SPECIAL-THEORY-OF-OBJECTIVITY** | Mark L11 (y_N, M_N) as conditional on F2 at the end point; propose "the objective form of FOUNDATION is tangency" (change 2 plus change 5) | PR; the author decides what enters `theory.md` | 2 |
| 5 | **workspace** | DESERT.md: fork (a) superseded by SMASH-V2; add the three worlds; point to this note | PR to clickbytes | 2 |
| 6 | **AVED** | Q-0005: the table of the three worlds, with the decisive measurements. The top-mass threshold scan decides H0 cleanly; an axion detection at 50–200 µeV kills the empty desert, and non-detection supports it only weakly; Σm_ν > 0.07 eV kills world A | AVED iteration (after #1) | 3 |
| 7 | **AVED or dessert** | Branch "D3+": critical Higgs inflation (world A) on the engine. Gate: published n_s, r and ξ of critical Higgs inflation, read at L3 or better. Sources to read first: X-ray and Lyman-α limits on keV sterile neutrinos; the νMSM prediction for the lightest neutrino; Salvio on critical Higgs inflation (the record in the workspace, 1501.03781, is about axions and right-handed neutrinos, not this) | a plan frozen first | 3 |
| 8 | **big-unknown** | Decide whether it gets a GitHub repository; its window (10¹⁷ to 1.22 × 10¹⁹ GeV) contains the tangency point μ* = 4.8 × 10¹⁷ GeV, a second positive control | the author | 4 |

## 3. Rules for the cluster, to keep it aligned

1. **One owner per shared fact** (section 1). Others cite the owner's record and do not restate the number.
2. **Every use of "empty" says which**: by the meter (|D| < B), or literally no particles.
3. **Every use of FOUNDATION names its form** (F1-end, F2-end, TAN, V2) and, for an end-point form, the end scale.
4. **Two instruments are never in one table** (SEED iteration 134 at 172.57; dessert row A at 172.60).
5. **A citation of unlanded work says so**, for example "dessert P15 (patch, not on main)".

## 4. MATTER

These cross-repository facts are a working case for MATTER:
- type 10 of its catalogue (an assumption carried across labs: F1 withdrawn in AVED and still stated by SEED);
- type 1 (a convention: the end scale; the meaning of "empty").

It is recorded there as `reviews/2026-12-09-physics-alignment.md`, an input to Q-0028 and Q-0031.

## 5. Update after AVED 0.5.0 and 0.6.0 (2026-12-09)

AVED released 0.2.0 to 0.6.0 today; read from its README and the report of its session.

| AVED result | What it touches elsewhere | Action |
|---|---|---|
| Λ_I against SMASH (C-0011) is still `computed`, not explained, after six versions | AVED's own V2 jump and its sealed predictions (`sealed/PREDICTIONS-2026-12.md`) are computed with the same dessert engine | still **priority 1** (§2 item 1). The seal should say that it rests on an engine whose Λ_I disagrees with SMASH by 1.6 decades |
| CI does not install numpy, so the numerical tests are skipped there; only local `build.py --test` runs them | every "green CI" statement about AVED | add numpy (and scipy if used) to `ci.yml`; until then, cite AVED results as "tested locally" |
| Hamada et al. reproduced (N, ξ within 1 to 2 %), Gialamas et al. first-order shifts within 2 to 5 %; the McDonald table failed twice | none outside AVED | none; the first test of the chain against numbers it did not write |
| Novelty (D-0005): the mathematics of the chain is published; AVED's own part is the V2 criterion on the SMASH valley, the hyperbola shift and the forward chain | MATTER issue #56 (Q-0031): a case of "pages of mathematics, a small structural statement" | cite as a case there |
| Against data, the Einstein end is 2.6 to 3.6 σ off in n_s, but **only in data sets that include DESI**; Planck 2018 alone: 0.0 to 0.1 σ | world A (critical Higgs inflation) predicts a similar n_s (from memory, to check), so it is under the same pressure. The data then favour prescription I, the Jordan end: the Ω question of JUNCTION.md | add to the three-worlds table (§2 item 6): n_s separates prescriptions, not worlds, and only if DESI is trusted |
| Neutrino Yukawas lower r by up to 11 % (Jordan end); the V2 solver finds no root beyond y4 = 0.004 to 0.007 (Q-0015 asks whether that is the solver or V2) | **Corrected 2026-12-09 after reading AVED C-0044:** y4 = ΣY⁴/(16π² λ_σ(m_ρ)), so the bracket is Y⁴ ≲ 0.6 to 1.1 × λ_σ; it is a bound relative to the inflaton's quartic, not Y ≈ 0.27. The earlier remark here, that it might coincide with SPECIAL-THEORY-OF-OBJECTIVITY L11's y_N = 0.27, was wrong: L11's singlet has λ_S = 0.1 and is a different resident. What it does touch: with a small λ_σ the heavy neutrinos are light (M_N = Y v_σ/√2), which is the leptogenesis question of Q-0015 | Q-0015 in AVED; state Y and M_N at the sealed points |
| The KSVZ quark in the running of α_s: 0.4 to 4.3 times the α_s error, depending on its mass (T-0019; needs a dessert patch) | dessert engine (α_s runs the top Yukawa, so it moves D and Λ_I) in world C only | patch for dessert, with the owner's consent |
| The sealed file's hash is not published | the seal has no anchor outside AVED | the author decides; publishing it in this workspace's LOG is enough |

## 6. Checklist: what to fill in, by repository (2026-12-09)

Order inside each repository is the order of work. "Blocked by" names what must come first.

### AVED (releases by iteration; another session works there)

| # | What | Where | Blocked by |
|---|---|---|---|
| A1 | Explain Λ_I: dessert engine 1.48 × 10¹¹ against SMASH's 6.5 × 10¹² GeV. Gate: Λ_I of Buttazzo et al. at their reference point | new iteration on C-0011 | none |
| A2 | Install numpy in CI so the numerical tests run | `.github/workflows/ci.yml` | none |
| A3 | Note beside the seal: it rests on an engine whose Λ_I is unexplained (a note; the sealed file is not touched) | `sealed/README.md` | none |
| A4 | Q-0015: is the end of the Yukawa bracket the solver or V2; give Y and M_N at the sealed points; read SMASH's leptogenesis section | iteration on Q-0015 | A1 |
| A5 | Three worlds (A literal, B by the meter, C populated) with the deciding measurements; n_s separates prescriptions, and only with DESI | Q-0005 or HYPOTHESIS.md | none |
| A6 | KSVZ quark in the engine (T-0019) | patch for dessert | A1, owner's consent |
| A7 | T-0003: bring in the S0 and S0b runs | `analysis/` | none |
| A8 | Publish the seal's hash | clickbytes `LOG.md` | the author's word |

### dessert (the owner works locally; patches only)

| # | What | Where | Blocked by |
|---|---|---|---|
| D1 | Land P14 to P20 | `studies/` | the owner |
| D2 | P20: the bound r < 3 × 10⁻⁸ assumes the barrier at Λ_I with the measured top | P20 report | D1 |
| D3 | E15: note that its premise comes from the νMSM, so it tests world A only | `sealed/E15.md` (note; seal unchanged) | none |
| D4 | "F1 and F2 together predict no mass" holds for one resident; say so | README, OWNER, P9, P10 | none |
| D5 | Engine fix for Λ_I, if A1 finds the fault there; then every number resting on Λ_I = 4.0 × 10¹⁰ (P10, P14, P15, P20) | engine, reports | A1 |

### SEED

| # | What | Where | Blocked by |
|---|---|---|---|
| S1 | FOUNDATION in four forms (F1 at an end point, F2 at an end point, tangency, V2); which is invariant under the end scale | `docs/foundation.md` | none |
| S2 | The SMASH row (window up to 4.0 × 10¹⁰ GeV): mark as pending Λ_I | `docs/foundation.md` | none (update after A1) |
| S3 | E15 pointer: add the νMSM note | `docs/predictions.md` | D3 |

### SPECIAL-THEORY-OF-OBJECTIVITY

| # | What | Where | Blocked by |
|---|---|---|---|
| T1 | L11 (y_N = 0.27, M_N = 4.5 × 10¹³ GeV): conditional on F2 at an end point | `docs/theory-space.md` | none |
| T2 | README item 5 and `pq_window.py` (m_ρ ≤ 4.4 × 10¹⁰ GeV): pending Λ_I | README, archive note | none (update after A1) |
| T3 | Proposal: the objective form of FOUNDATION is tangency | PR for the author's decision | S1 |

### Workspace (clickbytes/clickbytes)

| # | What | Where | Blocked by |
|---|---|---|---|
| W1 | Fork (a) (axion 0.02 to 0.3 µeV) superseded by 50 to 200 µeV; add the three worlds; point to this note | `physics/DESERT.md` | none |
| W2 | Section 1 of this note: AVED is at 0.6.0 | `physics/ALIGNMENT.md` | none |
| W3 | Seal hash | `LOG.md` | A8 |

### MATTER

| # | What | Where | Blocked by |
|---|---|---|---|
| M1 | AVED's novelty verdict (D-0005 there) as a case | issue #56 | none |
| M2 | Λ_I as the working case of "two computations disagree" | issue #51 | A1 gives the answer key |
| M3 | Next iteration: Q-0027 | `version/0.29` | the author starts the agent |

### Decisions that are the author's

- big-unknown: a GitHub repository or not.
- AVED 0.7 (the valley in two fields): recommended after A1, A2 and A4.
- Publishing the seal's hash (A8).
- Landing dessert P14 to P20 (D1).

## 7. Update after AVED 0.7.0 and 0.8.0, and a remark on the sky (2026-12-09)

**Done in AVED, so closed in section 6:** A4 (V2 bounds the Yukawa couplings: y4 ≈ 0.0105 to 0.0110 if the Higgs quartic is to stay below 1, a conventional threshold, about three times tighter than SMASH's own condition; the end of 0.6's bracket was the solver's interval), A6 (the KSVZ quark moves r by −1.4 to −4.3 %, at most a quarter of the α_s error; the estimate of 0.6 is refuted), A8 (the hashes are in the release notes of v0.6.0 and v0.7.0; the author agreed on 2026-12-09).

**Still open:** A1 (the instability scale), A2 (numpy in AVED's CI), A3 (a note beside the seal), A5, A7. New: the account of why r turns and why μ* answers the Yukawas and the quark as it does (two predictions of direction failed in 0.7 and 0.8).

**The sealed file has an addendum** (`sealed/ADDENDUM-2026-12.md`): the second falsifier, n_s > 0.986, now refutes V2 only together with y4 ≤ 0.004, because r at the Jordan end turns and rises beyond y4 ≈ 0.007. The sealed file itself was not changed.

**[inference, to be checked in AVED against `analysis/explore/forward.py`] The 2/L term.** The tilt of the valley potential, d ln f/dL = 2/L − c₀, equivalently f ∝ L² e^(−c₀L), has a double zero at μ*. A plain crossing of zero would give 1/L. A double zero is tangency, min λ = 0 (JUNCTION.md). If so, at the Jordan end (α = 0) the sky reads the very form of FOUNDATION that JUNCTION found independent of the end scale; at the Einstein end (α = 1) the running disappears (the factor w tends to zero on the plateau) and what remains is Higgs-like inflation with a non-minimal coupling. The two ends differ by the choice of renormalisation scale μ = φ/Ω^α, which is the conformal factor Ω of SPECIAL-THEORY-OF-OBJECTIVITY's carrier. Two numbers: c₀ = 0.0204 read from profiles, 0.0222 from the derivation (9 % apart).

**Data:** sets that include DESI reject the Einstein end by 2.6 to 3.6σ in n_s; Planck 2018 alone by 0.0 to 0.1σ. So n_s separates prescriptions, and only if DESI is trusted; it does not separate the worlds A, B and C.

## 8. State of the checklist of section 6 (2026-12-09, after the run of agents)

| Item | State |
|---|---|
| A1 instability scale | explained in kind (rounds 2 to 5, `lab/CONCLUSIONS.md` node I): SMASH is self-consistent; the engine matches its curve with m_t 0.61 GeV lower; the offset is in SMASH's y_t matching (not Hempfling and Kniehl's term); candidates: four-loop QCD, the scale of y_t, the vev. The engine applies its four-loop term to the critical mass but not to Λ (dessert patch `dessert-yt-4loop-2026-12-09`). AVED recorded the definition result as 0.10 (C-0051); #13 closed |
| A2 numpy in CI | done by the AVED session (T-0020, #14 merged): the analyses suite is now required in CI |
| A3 note beside the seal | open |
| A4, A6, A8 | done (section 7) |
| A5 three worlds | partly: SEED `docs/sealed-rows-map.md` and the world-B proposal; dessert patch `dessert-n-bound-2026-12-09` shows the meter cannot kill world B (bound ≥ 3.9 decades above the leptogenesis floor) |
| A7 S0 runs | open |
| D1 P14 to P20 | the owner's |
| D2 P20 wording | text in `physics/dessert/suppl/dessert-notes-2026-12-09/APPLY.md` |
| D3, D4 | patch delivered (`dessert-notes-2026-12-09`) |
| D5 | not needed while the engine stands (audit patch `dessert-instability-audit-2026-12-09`; literature patch `dessert-literature-1307-3536-2026-12-09`) |
| S1, S2, S3 | done (SEED #191, #192, #193) |
| T1, T2 | done (SPECIAL-THEORY-OF-OBJECTIVITY #5); L11 redone under tangency: no mass (#7) |
| T3 | proposal merged (#6, #8); the decision on O4 is the author's |
| W1, W2 | done |
| M1 to M3 | done (issues commented; MATTER 0.29 to 0.33 released) |

## 9. Synchronization after AVED 0.14.0 and the lab review (2026-12-11)

AVED I-0014/C-0059 reports alpha_run = -0.00064 to -0.00037 across the wedge; at a fixed xi the two frame branches differ by at most 0.00024. ACT DR6 is 1.26 to 1.32 sigma above the predictions. The running is a consistency check on the chain, not a practical discriminator between the readings; r remains the branch discriminator. The second sealed addendum records its falsifier. Q-0005 remains proposed because its axion-side and LiteBIRD table is still unwritten. See AVED iterations/I-0014.md, claims/C-0059.md, questions/Q-0005.md, and sealed/ADDENDUM-2026-12-b.md.

For the instability-scale comparison, AVED C-0051 settles the definition question but not the residual: lambda_eff = 0 leaves about 0.85 decades at the SMASH inputs. The lab later corrected the 1.6 GeV equivalent-top estimate to 0.61-0.69 GeV as a curve comparison and did not locate the physical source of the remaining offset. Do not treat the early slope extrapolation in C-0051 as a diagnosis of a matching error. Lab node I still calls for the source code or further SMASH evidence; the engine result remains the lab value.

Checklist snapshot: A1 definition gate closed, residual origin open; A2 CI dependency done; A3 seal caveat open; A5 world table partial (r and neutrino rows recorded, axion/LiteBIRD open, B row proposed but unsealed); A7 S0/S0b runs open. A4, A6, A8 remain done as recorded in section 8. This snapshot supersedes the AVED version references in sections 1, 6, and 7; those sections retain their original dated history.
