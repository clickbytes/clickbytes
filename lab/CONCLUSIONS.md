# Where the lab's work leads: the question tree and its state

Coordination note of the lab, kept by the lab manager and updated after every run of agents ([RUN-PLAN.md](RUN-PLAN.md)). It holds no result of its own: each node names the record that carries its state. **For**, **against** and **open** refer to the node's question, not to any hypothesis of a repository.

Last update: 2026-12-09, after the run of five agents (section 3).

## 1. The tree

| Node | Question | State | Rests on | Next |
|---|---|---|---|---|
| **R** | Does FOUNDATION hold, and which world is ours? | open | all below | — |
| **F** | Which form of FOUNDATION is objective? | **tangency, proposed** (F1 at an end point moves the top mass by 0.03 GeV across end scales; F2 at an end point by a factor 1.9; tangency names no scale) | clickbytes `physics/JUNCTION.md` (exploratory); SEED `docs/foundation.md`; SPECIAL-THEORY-OF-OBJECTIVITY `docs/proposal-tangency.md` | the author's decision on O4 |
| F1 | Do two residents still fix a mass under tangency? | **against: no.** Tangency is one condition on two couplings and leaves a family (y_N from 0 to 0.27, touching point 1.6 × 10¹⁸ to 1.1 × 10¹⁹ GeV). L11's y_N = 0.273 is the edge of the family, where the touching point reaches M_Pl; at the reduced Planck mass it is 0.171 (M_N by a factor 2.6). The lab's "first mass inside the desert" was set by the end scale | SPECIAL-THEORY-OF-OBJECTIVITY, paragraph after L11 and `analysis/l11-tangency/` (#7, merged) | dessert's two-resident study, if run, under tangency too |
| **I** | Where does the Standard Model become unstable? | **explained in kind, not in detail**: the engine is sound (it reproduces Buttazzo et al.'s printed scales and SMASH's λ(m_h) = 0.132); the gap is not a definition (I1) and not a matching order (round 2). SMASH is self-consistent: its "about 10¹¹" is at m_t = 173.34 GeV and its 6.5 × 10¹² at 172.38 GeV, both on its Figure 5. The engine matches that curve with m_t lowered by a constant 0.61 ± 0.02 GeV (y_t about 0.0035 lower) from 172 to 174 GeV: the offset is in SMASH's top-Yukawa matching, but not in its electroweak term: Hempfling and Kniehl's full one-loop term is +0.119 %, in agreement with Buttazzo et al.'s +0.129 % (round 7; round four's +1.5 % used their heavy-top approximation, invalid at M_H = 125 GeV). Candidates: four-loop QCD, whose exact value (Marquard et al. 1502.01030, −859.96 for (α_s/π)⁴ at μ = M_t) shifts y_t by −0.00118 ± 0.00003 (round 6): Buttazzo et al.'s −0.00244 is a 2010 estimate (Kataev and Kim) about twice too large, and the engine's −0.00104 is 12 % low (right coefficient, applied around m̄_t). It accounts for about 0.4 of the offset (Λ_I about 10^11.57 at 172.38 GeV), leaving about −0.0023 in y_t unlocated. No literal, consistent reading of SMASH's prescription (v from G_F, y_t at m_t, two-loop running, or running from M_Z) produces it: consistent readings reproduce the engine (round 7). Remaining: y_t set at the MS-bar top mass instead of the pole mass (10^12.31), a vev 0.4 % above G_F's (10^12.57); tadpoles and a tree-level vev are excluded. SMASH publishes no code or y_t value, so the paper cannot say which. Near 172 GeV the scale moves about 2.4 decades per GeV of top mass | AVED claim 11; `runs/2026-12-09/` AVED, round2-smash-yt, round3-smash-appendix | read Hempfling and Kniehl and find the term; until then the engine's value is the lab's, and a comparison with SMASH is made at equal y_t, not at equal m_t |
| I1 | Is the gap a difference of definition? | **against: no.** SMASH uses λ = 0, as the engine; λ_eff = 0 closes 0.79 of 1.64 decades; two-loop running widens the gap by 0.19 | AVED branch `research/instability-scale` (#13, **held**: its identifiers collide with another session's version 0.9) | renumber and release as 0.10 after #15 |
| I2 | What rests on the instability scale? | **mapped**: 24 places in dessert (16 numbers or gates, 8 statements); every verdict survives a shift of one or 1.6 decades, except that P14's "the read-out cannot close the gap alone" becomes marginal at 1.6; an engine error would also shrink the meter by 36 to 54 % | dessert patch `suppl/dessert-instability-audit-2026-12-09/` (the owner applies) | none while I stands on SMASH's side |
| **W** | Which world: A literally empty (νMSM, Higgs inflation), B empty by the meter (seesaw below about 10^13.5 GeV), C populated (SMASH-V2)? | open. **B cannot be killed by the meter**: the meter's bound on the heavy neutrino stays at least 3.9 decades above the thermal-leptogenesis floor for every light-neutrino mass from 0.001 to 0.1 eV (10^9.3 to 10^13.2 GeV open). B can be singled out only jointly (critical top mass with Σm_ν beyond E15's kill line; a proposal, not sealed), and any result that rules B out also rules out A | dessert CHARTER, P5, `notes/n-bound` (patch); SEED `docs/proposal-world-b-row.md`; AVED | a sealed table (AVED question 5); the author's decision to seal the world-B row |
| W1 | Top threshold scan: A and B (critical top, m_t(m_t) ≈ 161.4 GeV) against C | sealed, waiting for a collider; E1, E2, E5 and E14 are one test | SEED E1, E14; `docs/sealed-rows-map.md` | — |
| W2 | Axion at 50 to 200 µeV: found, A and B are dead | open | AVED | — |
| W3 | Σm_ν above 0.07 eV: A is dead | sealed; DESI's bound (0.064 eV) leaves 5 meV. E15 is the only sealed row that separates A from B; no row tests B alone | dessert E15; SEED `docs/sealed-rows-map.md` | a row for world B |
| W4 | n_s and r | separate prescriptions, not worlds; the Einstein end is 2.6 to 3.6σ off only in data with DESI | AVED 0.6 | — |
| W4a | Is the 2/L term of the valley tilt the mark of tangency? | **weakened**: another AVED session's iteration (version 0.9, #15, not merged) finds that r follows μ* alone for the quark and α_s, but along larger neutrino Yukawas the tilt constant falls and changes sign and the form 2/L − c₀ no longer describes the profile | AVED #15 | read #15 when it lands |
| **P** | Which renormalisation prescription (α = 0 Jordan, α = 1 Einstein): the question of Ω, shared with SPECIAL-THEORY-OF-OBJECTIVITY's carrier | open, not decidable inside the model (AVED's own report) | AVED Q-0008, task 7 | needs I first |
| **K** | How should the lab keep what it knows? | six ties: a table with one more structure, or a recursive query, does each case MATTER took; a plain registry (`facts.toml`) is running | MATTER 0.29 to 0.32 | — |
| K1 | Shared lineage of sources | **a seventh tie**: the core, a recursive SQL query and a Datalog fixpoint each find every double count (56 of 66 pairs share a root; five of NICEIL's six named agreements are counted twice); the core needs three conventions, the others two; its host work is 8.6 to 10.2 times theirs | MATTER 0.33.0 (#64, merged) | the author's verdict on criterion 4 |

## 2. What the lab can say today, in one paragraph

Written in its objective form, as tangency, FOUNDATION fixes the top mass (about 170.8 GeV, inside SEED's sealed E1) and nothing else that the lab has found: with one resident or with two it fixes no mass inside the desert, and the one mass the lab had (M_N ≈ 4.5 × 10¹³ GeV) came from the choice of the end scale. What is left to decide between the worlds is measurement: the top threshold scan (empty against populated), the axion at 50 to 200 µeV (populated), Σm_ν (the literal empty desert, the only world a sealed row singles out). The instability scale that bounds the residents' windows is computed soundly by the lab's engine; the disagreement with SMASH is not a convention and most likely lies on SMASH's side. The lab's knowledge, kept in a plain registry, has so far needed nothing a table and a recursive query cannot do.

## 3. The run of 2026-12-09

Five agents, one per repository, 11:48 to about 12:00 UTC; reports in [runs/2026-12-09/](runs/2026-12-09/).

| Agent | Node | Prediction held | Outcome |
|---|---|---|---|
| AVED | I1 | yes | not a definition; **held** (identifier collision with another session's version 0.9) |
| SPECIAL-THEORY-OF-OBJECTIVITY | F1 | partly (no mass: yes; size of the end-scale shift: no, 0.171 against 0.23 predicted) | merged (#7) |
| dessert | I2 | partly (did not foresee that an engine error moves the meter) | patch delivered |
| SEED | sealed rows | partly (five rows depend on the desert, not three or four) | merged (#192) |
| MATTER | K1 | 24 of 25 checks (host work 8.6×, predicted ≥ 10×) | released as 0.33.0 (#64) |

**What the run changed in the tree:** F1 against (no mass under tangency); I1 against (not a definition), which moves I toward SMASH's side; W4a weakened by a parallel AVED result; K a seventh tie.

**Round two (12:04 to 12:13 UTC):** SEED #193 merged (a proposal, not sealed, for a row that singles out world B: a critical top mass together with Σm_ν beyond E15's kill line; it can single B out but cannot kill it alone, and needs evolving dark energy given DESI's ΛCDM bound; E8's lower range, 1.5 to 3.0 × 10¹³ GeV, is a concrete example of B); SPECIAL-THEORY-OF-OBJECTIVITY #8 merged (the proposal page records that L11 under tangency fixes no mass); a dessert patch adds Buttazzo et al. §4.3 and eq. (67) to the literature note and says that the engine's "Λ_I" is their Λ_λ; a read-only study of SMASH's y_t matching (node I above).

**Round three (12:11 to 12:20 UTC):** a read-only study of SMASH's TeX source: references 152 to 154 identified (one-loop electroweak and three-loop QCD top-mass relations), appendix B has no inputs, and the round-two reading that SMASH contradicts itself was wrong (its two numbers are at two top masses).

**Round three, dessert:** the meter's bound on the heavy-neutrino mass against the light neutrino's mass, delivered as a patch (`physics/dessert/suppl/dessert-n-bound-2026-12-09/`): M_N,max ≈ ∝ 1/m_ν, never near the leptogenesis floor.

**Round four (12:32 to 12:50 UTC):** the term search (`round4-yt-term.md`): the engine is three-loop QCD like SMASH (round two's "four-loop omission has the wrong sign" is withdrawn); Hempfling and Kniehl's term goes the wrong way; three right-sized candidates remain.

**Round five, dessert (patch `dessert-yt-4loop-2026-12-09`):** the engine carries a four-loop term (−0.00105) only in its critical-mass code, not in Λ, so it is not consistent with itself; with that term Λ moves +0.28 to +0.35 decade and P10's window top from 4.0e10 to 7.8e10 GeV (0.4σ); both four-loop numbers move it more than the stated y_t error does.

**Round six (read-only, `round6-4loop.md`):** the exact four-loop shift is −0.00118; round four's 10^12.07 does not stand.

**Round seven (read-only, `round7-vev-scale.md`):** SMASH's prescription, read literally and done consistently, reproduces the engine; the remaining offset most likely lies in SMASH's numerics or its figure, which cannot be settled without its code.

**Round eight, dessert (patch `dessert-dyt4-exact-2026-12-09`, for the owner):** `critical.dyt4` set to the exact four-loop term (−0.001175); the four-loop critical top mass moves from 171.151 to 171.175 GeV. One pinned test (sealed row E14's centre) then fails: keep the old formula for E14 or move the pin, the owner's decision; Λ still does not use dyt4.

**Corrections it forced:** JUNCTION's one-loop "about 40 %" for M_N is a factor 2.6 (corrected there); DESERT.md's fixed M_N is superseded; the dessert audit's reading that the engine's soundness "points to a definition" is overruled by I1 (note appended to the audit); the "about 1.6 GeV of top mass" for the gap is 0.61 to 0.69 GeV (rounds 2 and 3); round two's "SMASH's other sections give about 10¹¹ GeV" compared two top masses (round 3).

## 4. The next studies, in order

1. The engine–SMASH offset (I), now about −0.0023 in y_t after exact four-loop QCD (rounds 6, 7): no consistent reading of SMASH's prescription produces it, so it needs SMASH's code or its authors. Until then the engine's value is the lab's.
2. dessert, the owner's: apply the day's patches in the order of `physics/dessert/suppl/ORDER-2026-12-09.md`; decide E14 (old four-loop formula or a moved pin) and whether Λ uses the four-loop term; then restate P10's window with it (+0.3 decade).
3. AVED: version 0.10 recorded the definition result (C-0051); carry rounds 2 to 7 into claim 50 (issue 12); read #15's account of μ* and r together with W4a.
4. A sealed row for world B: the meter cannot kill B (round 3), so only the joint row proposed in SEED can single it out; sealing it is the author's.
5. The two-field potential (P), now that the forward model's limits along the Yukawas are known.
6. The author's: O4 as tangency (SPECIAL-THEORY-OF-OBJECTIVITY) and the document's title, dessert P14 to P20, MATTER's criterion 4, mass-confusion #4 (a rounding test).

## 5. Where the weight goes now (2026-12-09, after the run)

The observations now split exactly where AVED's two inflationary branches split. AVED's chain gives, for α = 0 (Jordan frame), n_s 0.970 to 0.986 and r 0.029 to 0.035; for α = 1 (Einstein frame), n_s 0.9644 to 0.9653 and r 0.004 to 0.021. Planck with ACT DR6 and DESI gives n_s = 0.9743 ± 0.0034 (arXiv 2503.14454), which favours α = 0 and puts α = 1 at about 2.5 to 3σ; the CMB alone (Planck, ACT, SPT) gives 0.9684 ± 0.0030 (arXiv 2512.05108), which admits α = 1; the difference is DESI's BAO. Planck with BICEP/Keck bounds r < 0.036 (95 %), just above α = 0's range, so the next B-mode results can kill or confirm that branch. And the choice of α is a change of description (Jordan or Einstein frame), which is the question of SPECIAL-THEORY-OF-OBJECTIVITY: if observables cannot depend on the description, two values of n_s are a convention leak, and the theory must say which prescription is physical.

So, in order: (1) AVED seals its n_s and r predictions for both α with kill lines before new data; (2) SPECIAL-THEORY-OF-OBJECTIVITY decides whether α is physical; (3) c₀ is derived (0.0204 read against 0.0222 derived moves n_s at the level of today's errors), which needs the two-field potential (P). Node I is closed for the lab (the engine's value stands; the rest needs SMASH's code); MATTER waits for the author's criterion 4; dessert waits for its owner (thirteen patches, E14).

## 6. AVED 0.14 synchronization (2026-12-11)

AVED I-0014/C-0059 computes alpha_run from -0.00064 to -0.00037 across the wedge; the frame branches differ by no more than 0.00024 at the same xi, and ACT DR6 is 1.26 to 1.32 sigma above the predictions. This updates W4: running is a consistency test of the full chain, not a discriminator between the frame readings, while r remains the discriminator. Q-0005 stays proposed; the axion-side and LiteBIRD rows remain open. The second seal addendum records the running falsifier.
