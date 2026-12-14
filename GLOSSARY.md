# Glossary of the physics and mathematics projects

One meaning per term. A project that uses a term in another sense says so where it uses it. Relations between the projects: [RELATIONS.md](RELATIONS.md). Known differences and how each is settled: [CONSISTENCY.md](CONSISTENCY.md).

## Names

| Term | Meaning | Where it is defined |
|---|---|---|
| **SEED** | Research into minimal generative structures for physical parameters (I), laws (II), and admissible states and histories (III). Single and multiple roots remain competing outcomes. | [SEED universal research](https://github.com/clickbytes/SEED/blob/master/docs/universal-research.md) |
| **SEED-G** | Typed dependency and provenance instrument; separates physical derivation, calibration, evidence and research priority. | [SEED-G](https://github.com/clickbytes/SEED-G) |
| **the seed** (λ in `seed-function.md`) | Initialising parameter in the historical SEED-I inverse problem; a special case, not a required form of a universal generator. Distinct from the Higgs quartic λ_H. | [SEED](https://github.com/clickbytes/SEED), `docs/seed-function.md` |
| **FOUNDATION** | The condition on the Higgs sector at the Planck scale: λ_H(M_Pl) = 0 (F1) and β_λ(M_Pl) = 0 (F2). A postulate (O4 of SPECIAL-THEORY-OF-OBJECTIVITY), known from Shaposhnikov and Wetterich 2009 and, for λ, Froggatt and Nielsen 1995. In the Standard Model alone F1 fixes the top mass (SEED rows E1 and E14) and F2 then fails by a small amount. With a resident that meets F1, F2 is still not met and adds no condition, so F1 and F2 together predict no mass (DESSERT P9, P10). It is an optional boundary hypothesis in the broader SEED programme; neither a universal premise nor a generic consequence of a UV fixed point. The one-page statement, with what follows and what does not, is SEED's `docs/foundation.md`. | [SEED](https://github.com/clickbytes/SEED), `docs/foundation.md`; [SPECIAL-THEORY-OF-OBJECTIVITY](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY), `docs/theory.md` O4 |
| **the desert** | The range of energies between the top quark (173 GeV) and the Planck scale (about 10¹⁹ GeV) in which no particle beyond the Standard Model has been found. "Empty" means that the total transfer D of everything in it to λ_H is smaller than the budget B = 0.0019. | [DESSERT](https://github.com/clickbytes/dessert), `CHARTER.md` |
| **DESSERT** | The repository that studies the desert. The spelling differs on purpose: *dessert* is the repository, *desert* is what it looks for. | [DESSERT](https://github.com/clickbytes/dessert), `README.md` |
| **the meter** | The reading of D from the top mass, if the FOUNDATION holds: D = −λ_SM(M_Pl). The current reading and its error budget are computed in DESSERT study P7 (with the 2026 PDG average of the Monte Carlo mass: about +0.010, five budgets); the charter's first estimate was +0.009 ± 0.005. The number depends on which top mass is used. | DESSERT `studies/P7-meter/REPORT.md`; `CHARTER.md` section 3 |
| **admissible filler** | A resident of the desert that meets F1 and does not contradict a measurement. The axion of SMASH is one; so is a singlet with a vacuum value. "Admissible" does not mean "indicated": the data do not choose between them. | DESSERT P3, P9, P10; SEED `docs/foundation.md` |
| **sealed row** (E1 to E14) | A numerical prediction written into SEED's `docs/predictions.md` before its measurement. Rows are added, never changed. DESSERT copies E1 and E14 and seals them again by hash. | [SEED](https://github.com/clickbytes/SEED), `docs/predictions.md` |

## Symbols and conventions

| Term | Meaning |
|---|---|
| λ_H | The Higgs quartic coupling, V = λ_H|H|⁴, so that m_h² = 2λ_H v² with v = 246 GeV. Most documents write plain λ for it; SEED's `seed-function.md` uses λ for the seed and λ_H for the quartic. |
| M_Pl | 1.22 × 10¹⁹ GeV (the non-reduced Planck mass) in every project that quotes SEED's rows. A condition placed at the reduced Planck mass shifts E14 by 0.02 GeV (SEED iteration 140). |
| top mass | Three different quantities: the Monte Carlo mass (SEED's rows were sealed with 172.57 ± 0.29 GeV; DESSERT's P7 uses the PDG 2026 average 172.60 ± 0.27), the pole mass from the cross-section (172.4 ± 0.7) and the short-distance mass m_t(m_t) (E14: 161.44 ± 0.29 at the condition). Always say which, and which year's average. |
| critical top mass | The top mass at which λ_H(M_Pl) = 0: pole mass 170.97 GeV at three loops (E1), 171.15 GeV with the four-loop QCD term (SEED iteration 164); m_t(m_t) = 161.44 GeV (E14). |
| bits | The score of SEED's iteration 155: log₂ of the sharpness of a prediction, less the cost of the number of sealed rows. |

## Identifier namespaces

The same letters mean different things in different projects. Always write the project when it is not obvious.

| Form | Meaning | Where |
|---|---|---|
| E1 to E14 | SEED's sealed prediction rows | SEED |
| E15 | the neutrino-sector row, reserved in SEED's plan and sealed in DESSERT (`sealed/E15.md`, study P5); not listed in SEED's `docs/predictions.md` | DESSERT |
| F001 to F008 | SEED's findings | SEED |
| P1 to P12 | DESSERT's studies (P1 to P8 are the work packages of the charter; later ones were added by decisions) | DESSERT |
| F1, F2 | the two conditions of the FOUNDATION | SPECIAL-THEORY-OF-OBJECTIVITY, DESSERT |
| D1 to D4, E1 to E7, S1 to S4, … | propositions proved in `proofs/`; **not** SEED's rows and **not** decision records | SPECIAL-THEORY-OF-OBJECTIVITY |
| C-NNNN, Q-NNNN, D-NNNN, S-NNNN, I-NNNN, T-NNNN | claim, question, decision, source, iteration, task records | every compendium built on research-boilerplate |
| O1 to O6 | postulates of SPECIAL-THEORY-OF-OBJECTIVITY | SPECIAL-THEORY-OF-OBJECTIVITY |

## Reading levels

SEED, DESSERT and the compendia grade a reading differently. The mapping, from weakest to strongest:

| Compendia (`sources/`) | DESSERT (`literature/`) | What it may support |
|---|---|---|
| not read | none | nothing |
| abstract | L1 | a pointer; "an abstract supports its own words and nothing more" |
| extract / secondary | L2 | a statement marked as partial |
| fulltext (by an agent) | L3 | a gate, a sealed prediction |
| fulltext (own reading, equations compared with the PDF) | L4 | anything |

## Words that mean one thing here

- **Imports** (in RELATIONS.md): takes settled results from another project and does not repeat them. It is not a claim that the imported result is right.
- **Declared / proposed** (an edge): declared edges are printed in both READMEs; proposed ones are suggestions for the author.
- **A fork** (DESSERT, SEED): a repository that shares git history up to a named commit. GitHub does not allow an account to fork its own repository, so no "forked from" label exists.
