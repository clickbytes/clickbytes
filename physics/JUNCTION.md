# Where the desert, objectivity and relativity meet

Coordination note of the physics domain, 2026-12-08, late evening. It reads together [DESERT.md](DESERT.md), [MODELS-ABC.md](MODELS-ABC.md) (PR #8), [BETS.md](BETS.md), and the dessert studies **P14 and P15 that exist only as patches** in `physics/foundation/dessert-P14-P15.zip` (prepared by another session while the connector was read-only; not yet in clickbytes/dessert). Numbers marked **[exploratory]** were computed here with SEED's three-loop engine (`experiments/2026-12-07-iter134/rge134.py`) **without a frozen plan**: by dessert's rules they are a reason to write a plan, not a result.


> **Correction 2026-12-09 (run of agents, SPECIAL-THEORY-OF-OBJECTIVITY `analysis/l11-tangency/`).** The one-loop estimate below that M_N moves by about 40 % across end scales is superseded: computed, y_N falls from 0.273 (M_Pl) to 0.171 (reduced Planck mass), and M_N by a factor 2.6. Under tangency two residents fix no mass at all (a family, y_N from 0 to 0.27).
## 1. The one question that joins the three

FOUNDATION is imposed "at the Planck scale". **Relativity supplies that scale** (through G), but only up to factors of order one: the Planck mass M_Pl = 1.22 × 10¹⁹ GeV, the reduced one M_Pl/√(8π) = 2.43 × 10¹⁸ GeV (the scale of 8πG), or the point where the Compton and Schwarzschild lengths meet, M_Pl/√2 = 8.63 × 10¹⁸ GeV (SEED §3). **Objectivity** (change 2, units; change 5, the renormalisation scale) says that a statement which depends on that choice is not objective. **The desert** is what the statement is about: the running of λ_H from the top quark to that scale.

So the joint question is: **which form of FOUNDATION survives a change of the Planck scale by a factor of order one, and what does that form require of the desert?**

## 2. What the numbers say [exploratory]

Standard Model, three loops, M_h = 125.20 GeV, α_s = 0.1180:

| Form of FOUNDATION | at M_Pl (1.22e19) | at M_Pl/√2 (8.63e18) | at reduced M_Pl (2.43e18) | spread |
|---|---|---|---|---|
| F1, λ(μ_end) = 0: top mass needed | 170.813 GeV | 170.805 GeV | 170.785 GeV | 0.03 GeV, a tenth of the measurement error (0.29 GeV) |
| F2, β_λ(μ_end) on that trajectory | +1.33 × 10⁻⁴ | +1.20 × 10⁻⁴ | +7.0 × 10⁻⁵ | a factor 1.9, about 6σ_β (σ_β = 0.96 × 10⁻⁵, dessert P10) |
| **tangency**, min over μ ≤ M_Pl of λ = 0 (P14) | M_t = 170.776 GeV, touching at μ* = 4.8 × 10¹⁷ GeV, where β_λ = 0 automatically | the same | the same | none: the end scale does not enter |

At the measured top mass (172.57 GeV) the trajectory has its minimum λ = −0.0109 at 3.5 × 10¹⁷ GeV, as in P14 and P15; λ(M_Pl) = −0.0106 and β_λ(M_Pl) = +1.66 × 10⁻⁴, as in SEED's gate and dessert P10.

Reading:
- **F1 is objective in practice**: moving the end scale by the whole order-one ambiguity moves the top mass by 0.03 GeV.
- **F2 at an end point is not**: it changes by a factor 1.9 between M_Pl and the reduced Planck mass. Any number derived from it inherits that. ToO L11 takes y_N from the size of the F2 miss (y_N⁴ ∝ β_λ), so M_N ∝ y_N² ∝ β_λ^½: **the "first mass fixed inside the desert" (M_N ≈ 4.5 × 10¹³ GeV) moves by about 40 % with the choice of G or 8πG** [exploratory, one-loop scaling on top of the three-loop β].
- **Tangency is the objective form**, and it contains F1 and F2 together: at an interior minimum λ = 0 and β_λ = 0 hold at the same scale μ*, which the data fix rather than the convention. It is one condition, not two.

## 3. What this does to the desert (DESERT.md)

| DESERT.md said | Under the objective (tangency) form |
|---|---|
| F2 cannot be met by one resident; two are needed (ToO L11) | F2 is met at μ* by any trajectory that touches zero; **one push suffices** |
| M_N ≈ 4.5 × 10¹³ GeV is fixed | **not fixed** by FOUNDATION; the seesaw N is allowed, not required; above 4 × 10¹⁰ GeV its push is negative, so the filler must compensate it (P14) |
| fork (a): a light axion, 0.02–0.3 µeV | **conditional** on demanding F2 at a chosen end scale; it loses its premise under tangency |
| fork (d): the top read-out | unchanged: P14 S1 can supply ≲ 0.5 GeV of the 1.8 GeV; a threshold scan decides |
| the residents | P14 and P15: **one positive scalar threshold below the instability scale, 4 × 10¹⁰ GeV**. Singlet from 191 GeV (witness: Higgs couplings, \|sin θ\| = 0.031 at 1 TeV), triplets from about 1 TeV (witness: the W mass, opposite signs); SMASH's ρ below 4 × 10¹⁰ GeV is in the window |

## 4. What this does to relativity and the carrier (MODELS-ABC.md)

- Every resident in the window is heavier than 191 GeV, so its range is below 10⁻¹⁸ m. **None of them can be the long-range carrier** of §7 in MODELS-ABC; the long-range sector stays general relativity to κ < 1.25 × 10⁻⁵ (Cassini) and ε < 2.5 × 10⁻¹² (MICROSCOPE).
- The carrier of the rate is the Higgs value v itself (ToO O3); the desert is the running of its quartic. Objectivity's testable content therefore splits in two:
  - **along μ** (the desert): the tangency form, the residents' window, the top read-out;
  - **along ε** (the clocks): O6, the ²²⁹Th clock.
- Relativity enters the desert at one point only, the end scale, and the objective form removes even that dependence (μ* ≤ M_Pl is the only place G appears, and the minimum is interior).

**In one sentence:** relativity fixes where the desert ends only up to a factor of order one; objectivity says that only what survives that factor counts; what survives is tangency, which needs one push below 4 × 10¹⁰ GeV and fixes nothing else.

## 5. The next hour (proposed; superseded, see §6)

| Minutes | Step | Repository | Output | Kill or decision criterion |
|---|---|---|---|---|
| 0–10 | Land the computed P14 and P15 (apply the package as written in its APPLY.md, run `python tools/dessert.py check` and the tests) | dessert | PR; the facts §3 rests on become citable | the check or a gate fails: stop and report |
| 10–15 | Fix the numbering clash: my issue dessert#4 called the two-resident study "P14"; it becomes **P16** | dessert | issue edited | — |
| 15–35 | **P16, "Is FOUNDATION objective?"**: plan frozen first, then the run. End-scale sensitivity of F1, F2 and tangency over {M_Pl, M_Pl/√2, M_Pl/√(8π)} for the Standard Model, one resident (P15 singlet at 10³, 10⁸, 3 × 10¹⁰ GeV) and the L11 pair; L11's y_N and M_N at each end scale | dessert (P2 instrument) | REPORT with the table of §2 made official | if F2 at the end point changes by less than σ_β across the three scales, F2 is objective and L11's chain stands; otherwise tangency replaces it |
| 35–50 | Propagate: DESERT.md §3–4 revised (forks), MODELS-ABC §8 (residents are short-ranged), comments on ToO#3 (R28 against L11: settled by tangency), SEED#189 (state the tangency form in `foundation.md`), AVED#1 (fork (a) conditional), time-will-tell#2 (4–77 MHz no longer first) | clickbytes + four issues | one PR, four comments | only after P16's verdict |
| 50–60 | ToO: propose the proposition "the objective form of FOUNDATION is tangency" (change 2 + change 5), with P16 as its evidence; LOG | SPECIAL-THEORY-OF-OBJECTIVITY, clickbytes | PR | the author decides whether it enters `theory.md` |

**Also noted:**
- `physics/big-unknown` (long-shot) searches the window 10¹⁷ to 1.22 × 10¹⁹ GeV for a second relation. That window contains μ*, and β_λ = 0 there is a relation outside its two-term grammar. It could serve as a second positive control.
- The decisions waiting on the owner are unchanged: merge PR #8 (MODELS-ABC), and whether the carrier gets its own repository.

## 6. Correction, same evening: set against the master prompt of the labs

The owner supplied a master prompt (2026-12-08, 23:45) that records work this note had not seen: dessert P16 to P20 (patches in `dessert-P16-P20.zip`, not in this workspace) and a SMASH branch with its own local repository (`nowe-repo-S0.zip`, studies S0 and S0b). Against it:

- **Already known:** F1's end-scale insensitivity (dessert P6: the end scale times 5 moves M_t by 0.03 GeV) and tangency as the invariant form (P14, P15). What this note adds is only that **F2 at an end point is not objective** (factor 1.9) and that L11's M_N inherits it.
- **Wrong in §5:** P16 is taken (the seed map); dessert receives **patches only**, because the owner works on it locally, so nothing is pushed there; and "one push suffices" is incomplete, because P17 to P19 kill a scale-free resident, so the resident needs a **second dimensionful input**.
- **Superseded:** fork (a) of DESERT.md (axion at 0.02 to 0.3 µeV). The live candidate is SMASH with FOUNDATION read on the flattest valley (V2), with the axion at 50 to 200 µeV.
- **The junction itself:** the question "where on the axis does time sit" is the **renormalisation prescription during inflation**: μ = φ (I, the clock of matter) or μ = φ/Ω (II, the clock of gravity). Prescription II divides by Ω, the conformal factor that is the carrier C of MODELS-ABC. I: n_s 0.971 to 0.976 and r ≈ 0.03. II: n_s ≈ 0.965, 2.8σ from ACT. The computation that decides it is **S2** of the SMASH repository (the full two-field effective potential).
- **New project:** none is needed for this junction. It is S2 of the SMASH repository, which is already planned and whose name waits on the owner, plus a note in ToO. A separate repository for the carrier is not recommended: its open question is the same S2.
