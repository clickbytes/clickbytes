# What is in the desert: the lab's records read together

Coordination note of the physics domain, 2026-12-08. **Not a result of its own.** Every number is cited from the record that carries it. The one new step, in section 4, is marked [inference] and is assigned to the project that must check it. The point of the note is that the answer was already split across three repositories, and each one had read only its own part.

> **Update 2026-12-09 (see [ALIGNMENT.md](ALIGNMENT.md) and [JUNCTION.md](JUNCTION.md)).** Section 4 and fork (a) below are **superseded** in part. (1) The axion window 0.02 to 0.3 µeV came from F2 at an end point, which moves by a factor of 1.9 with the choice of the end scale (JUNCTION); AVED works with SMASH-V2 and 50 to 200 µeV (12 to 48 GHz). (2) "Empty" has two senses, empty by the meter (|D| < B) and literally no particles; with them the worlds are three: A literally empty (νMSM, Higgs inflation), B empty by the meter (seesaw below about 10¹³ GeV, invisible to the meter, dessert P5), C populated (SMASH-V2). (3) AVED's V2 bounds the neutrino Yukawas (AVED 0.7). (4) **Superseded 2026-12-09:** the neutrino mass of section 4 ("one heavy right-handed neutrino at about 5 × 10¹³ GeV ... the first mass inside the desert that the lab's conditions fix") is not fixed under tangency; it was the edge of a family, set by the end scale (SPECIAL-THEORY-OF-OBJECTIVITY, paragraph after L11). The note is kept as written for the record.

## 1. The question, in one line

The desert is the stretch from the top quark (173 GeV) to the Planck mass (1.22 × 10¹⁹ GeV). DESSERT writes everything in it as one number: λ_H(M_Pl) = λ_SM(M_Pl) + D. FOUNDATION asks for λ_H(M_Pl) = 0 (F1) and β_λ(M_Pl) = 0 (F2) ([SEED `docs/foundation.md`](https://github.com/clickbytes/SEED/blob/master/docs/foundation.md)).

## 2. What each repository established

| Fact | Value | Record |
|---|---|---|
| The top mass as a meter of D (assumes F1) | D ≈ +0.010, five budgets (B = 0.0019); 3.5σ from zero, **2.4σ** with half a GeV of doubt on the top-mass definition | dessert P7; SEED E1 (T = 2.12) |
| Bosons raise λ, fermions lower it | a singlet with a vacuum value fills D at λ_hS ≈ 0.06 at any mass from 1 TeV to M_Pl | dessert P3, P9 |
| The simplest dark-matter filler | Higgs-portal singlet at 702 GeV, excluded by a factor of about 21 | dessert P4, P9 |
| SMASH as filler | a jump of 0.0112 to 0.0116 at any m_ρ from 10⁸ GeV to Λ_I = 4.0 × 10¹⁰ GeV | dessert P10 |
| **F2 with one resident** | never met: β_λ(M_Pl) = +7.0 × 10⁻⁵ at every mass, 7σ from zero | dessert P9, P10; ToO theory-space L10 |
| **F2 with two residents** | met: a singlet with a vacuum value plus one seesaw neutrino give F1 and F2 at **y_N = 0.27 ± 0.01**, nearly independent of the singlet's mass | ToO `docs/theory-space.md` L11, `proofs/theory_space.py::l11_vev_singlet_plus_seesaw` |
| The neutrino's mass then follows | M_N = y_N² v² / (2 m_ν) = **4.5 × 10¹³ GeV** for a heaviest light neutrino of 0.05 eV; 2.3 × 10¹⁴ GeV for 0.01 eV; just under dessert's single-N limit of 7.5 × 10¹³ GeV | ToO L11; dessert P3 |
| Independent check of y_N (this note) | at λ = 0 a Dirac neutrino Yukawa adds −2y⁴/16π² to β_λ; cancelling +7.0 × 10⁻⁵ needs y = (7.0 × 10⁻⁵ · 16π²/2)^¼ = **0.273** | one-loop arithmetic, agrees with L11 |

## 3. Where the records disagree

- **dessert** (README, OWNER, P9, P10) and **SEED `docs/foundation.md`** say: *"F1 and F2 together predict no mass."* [superseded, see the note at the top]
- **ToO review R28** recommends the phrase *"F2 is met by none of the residents studied, so it fixes no mass."*
- **ToO L11** (`docs/theory-space.md`, section *Two residents together*) finds that two residents meet F2, and that the seesaw then turns the pair of conditions into a number: y_N, and through it M_N.

These statements do not contradict each other for **one** resident. For **two** residents, both of them independently motivated, the first two are out of date. The second resident is the heavy neutrino, which the measured neutrino masses ask for anyway.

## 4. The deduction

Assume FOUNDATION (both F1 and F2) and a seesaw origin of neutrino masses. The records then say:

1. **One boson with a vacuum value**, which gives a threshold jump of about +0.01 somewhere between 1 TeV and 4 × 10¹⁰ GeV. Its mass is not fixed (dessert P3, P9, P10).
2. **One heavy right-handed neutrino at about 5 × 10¹³ GeV**, with Yukawa coupling 0.27 (ToO L11). Its place is fixed by F2 and the measured atmospheric mass splitting. This is the first mass inside the desert that the lab's conditions fix. [superseded, see the note at the top]

[inference, to be checked by AVED] If the boson is the Peccei–Quinn field and it also gives N its Majorana mass, as in SMASH (M_N = y_σ v_σ / √2 [memory]), then v_σ = f_A ≳ √2 M_N / y_σ. That is ≳ 6 × 10¹³ GeV for y_σ ≤ 1, and ≳ 2 × 10¹³ GeV even at y_σ = √(4π). The axion mass is then m_A ≈ 57 µeV × (10¹¹ GeV / f_A) ≲ **0.1 to 0.3 µeV** for a heaviest light neutrino of 0.05 eV, and about 0.02 µeV for 0.01 eV: a thousand times below SMASH's window of 50–200 µeV. So F2 and SMASH-as-printed cannot both hold:

- **(a) F2 holds:** the axion is light (about 0.1 µeV). The Peccei–Quinn symmetry stays broken through inflation, so the CMB isocurvature limit and the dark-matter abundance decide the case [memory, to check].
- **(b) SMASH as printed holds:** F2 is not demanded, or N does not take its mass from σ.
- **(c) F1 alone holds:** one boson suffices and nothing in the desert has a fixed place.
- **(d) The desert is empty:** the top pole mass is about 171 GeV, the reading of P7 is a matter of the top-mass definition, and FOUNDATION holds with nothing in the desert.

The data choose between these. Two of the measurements already exist as instruments:

| Fork | What decides it | Who measures |
|---|---|---|
| (d) against (a, b, c) | top pole mass to about 0.1 GeV (threshold scan) | FCC-ee class; scored by the rule sealed in dessert P8 |
| (a) against (b) | axion at 0.02–0.3 µeV (f = 4–77 MHz) or at 50–200 µeV (12–48 GHz) | lumped-element haloscopes (ABRACADABRA, DMRadio class) against MADMAX class [memory]; **time-will-tell's QRNG search reaches 4–77 MHz with raw streams** | [superseded, see the note at the top]
| (a) | heaviest light neutrino mass, through M_N | Σm_ν from cosmology (dessert E15) |
| (a) | r and isocurvature | LiteBIRD, CMB-S4 |

## 5. Work assigned (one issue in each repository)

| Repository | Task | Why it comes first there |
|---|---|---|
| **dessert** | Study P14: two residents (singlet with a vacuum value + one seesaw N) under F1 and F2, reproduced with the validated P2 instrument; gates from ToO L11 (y_N = 0.273, M_N = 4.5 × 10¹³ GeV). Correct "F1 and F2 predict no mass" to "…for one resident" | L11 ran on SEED's archived flow, not on dessert's validated instrument |
| **SEED** | `docs/foundation.md`: the same correction, with the L11 row in "Who can supply it" | it is the page every project links to |
| **SPECIAL-THEORY-OF-OBJECTIVITY** | Reconcile review R28's recommended phrase with L11; state L11 under D4 | the phrase is propagating to other repositories |
| **AVED** | Add a branch to the plan of step 4: σ gives N its mass. Compute the f_A bound, PQ restoration after inflation, isocurvature and abundance: does fork (a) close? | this is exactly AVED's oasis-or-mirage question, now with a sharp input |
| **time-will-tell** | Phase 3: put 4–77 MHz (m_A 0.02–0.3 µeV) first in the frequency grid | fork (a) puts the axion inside the band raw QRNG streams reach | [superseded, see the note at the top]
| **time-matters**, **mass-confusion**, **quasars** | none from this note | the HRCM lattice bounds (10⁴ and 10⁹ GeV) have no coupling to the Higgs yet (dessert P13 pointer) |

## 6. What this note does not show

- That FOUNDATION holds, or that F2 should be demanded (open in dessert P9).
- Anything beyond one N. Three N with complex Casas–Ibarra mixing can change the masses.
- The SMASH relation M_N = y_σ v_σ/√2, the isocurvature argument or the haloscope reaches, all marked [memory]. They are AVED's to read at full text.
- That the top-mass meter is significant. At 2.4σ, fork (d) is very much alive.

## 7. In one paragraph

If the Higgs coupling and its slope both vanish at the Planck scale, the desert holds at least two things. A heavy neutrino near 5 × 10¹³ GeV, the one the measured neutrino masses already ask for, holds the slope at zero. A boson with a vacuum value, somewhere between a TeV and 4 × 10¹⁰ GeV, lifts the coupling. If that boson is the axion's field and also gives the neutrino its mass, the axion is about a thousand times lighter than SMASH says, around 0.1 µeV. That case is testable with existing kinds of instruments, including the random-number test of time-will-tell. If instead the top quark is about 1.5 GeV lighter than its Monte Carlo mass, the desert may be empty.
