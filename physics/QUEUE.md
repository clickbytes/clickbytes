# The physics queue

Coordination note of the physics domain, kept by the lab manager. Started 2026-12-08 (late). **Not a result of its own**: each row names the record or file that carries it. It replaces the `LABS.md` the master prompt of 2026-12-08 asked for: the register of the labs is [STATUS.md](STATUS.md) (generated), and this file is only the order of work. Rule of the order: expected bits per cost (dessert's witness-matrix study, branch `big-unknown`), then what can kill the most.

## Where things are put

| work | home | why |
|---|---|---|
| managing the labs: register, queue, cross-lab notes | this folder (`physics/`), [LOG.md](../LOG.md) | the register already exists as `STATUS.md`; notes like [DESERT.md](DESERT.md) and [BETS.md](BETS.md) are this kind of file |
| SMASH × FOUNDATION V2 (S0 to S8 of the master prompt) | **AVED** (proposed; the owner agreed on 2026-12-08) | AVED's three meters (top mass → D, axion mass → v_σ, CMB → λ_σ) are the inputs of SMASH-V2; a new repository would duplicate it |
| point conditions near the Planck scale (space A) | `big-unknown` / long-shot (local, not yet in `domains.json`) | a search over formulas, not a question about the desert |
| the desert meter and its residents | dessert (the owner works on it locally; deliver patches) | — |

## The queue

| # | item | home | cost | what it can kill | state |
|---|---|---|---|---|---|
| 1 | S1 novelty and S2 the two-field effective potential (prescription I or II) | AVED | days | SMASH-V2 if prescription II holds (n_s ≈ 0.965, 2.8σ from ACT) or if V2 is already published | **no longer blocked (2026-12-09)**: AVED did the novelty check in 0.5 (the mathematics of the chain is published; V2 on the SMASH valley, the shift constant and the forward chain are its own) and the valley in two fields remains (its task 7); the order of work is now `lab/PLAN.md` |
| 2 | S4 reading: reheating and PQ restoration for λ_Hσ ~ 10⁻⁶ (1610.01639 §6 to 7 at L3) | AVED | hours | the SMASH branch, if PQ is not restored (isocurvature) | **read 2026-12-08: does not kill** (preheating restores PQ for f_A ≲ 4 × 10¹⁶ GeV whatever the sign of λ_Hσ); [hand-off to AVED](handoff-AVED-S-0002-2026-12-08.md) |
| 3 | dessert P19b (gate tied to the published relic curve; grid to m_h/2 in 1 MeV steps) | dessert | hours | the last scale-free resident (N = 4 at m_h/2) | the owner's |
| 4 | deliver the `big-unknown` branch of dessert as patches, renumbered after the owner's P16 to P20 | dessert → patches | hours | — | **done**: five patches and `APPLY.md` in `dessert/suppl/dessert-big-unknown-P16-P18/`; renumbered to P21, P22, P23 (patch 0013) |
| 5 | P13: a target condition for the gauge meter | dessert | days | triplets and coloured scalars through a second meter | **done** (P13, patches 0006 and 0007): under asymptotic safety the gauge couplings fix M_t = 182.25 ± 0.56 GeV, 15σ above the measurement; charged residents move it 0.3 to 4.3 GeV, none closes the gap; needs a computed gravity sector |
| 6 | literature to L3: 1711.10391 appendix D, 2607.09861 §2.4, 2211.07505 | dessert | hours | the windows of the class T residents | 2607.09861 §2.4 at L3 (S, T, U eq. 13; patch 0008); **done 2026-12-09**: 1711.10391 appendix D.4.1 from the TeX source (Ξ and Ξ₁ enter C_ϕD with opposite signs, so the sign of T separates them); 2211.07505 (1080 GeV only for v_Δ < 10⁻⁸ GeV) |
| 7 | space A, two terms (top mass hidden, coverage as null) | big-unknown | hours | a second condition beside λ = 0 | **done** (dessert branch `big-unknown`, study P18): the 822 distinct predictions cover every top mass from 160 to 185 GeV; 475 hits, none informative (best −4.6 bits after trials). Closed; three terms not run |
| 9 | α_s as the lever of the meter (P17: with α_s 0.1204 the gap falls to 2.2σ): read the current world average and the lattice value at L3, then a plan | dessert | hours | the gap itself, if α_s moves up | **closed by arithmetic** (K5.9): closing the gap needs α_s ≈ 0.1226, 5σ above PDG 2025 (0.1180 ± 0.0009) |
| 8 | where is the owner's 7D/8D matter model? | owner | — | input to S2 (moduli as the clock) | **probably found** 2026-12-09: SEED `docs/iterations/iter-157.md` §1, "an eight-dimensional description of matter: (Z, N, T, ρ, Y_e, s, B, τ)" (the owner's "DNA of the Universe", "matter as a history"). It is a state vector of matter, not extra dimensions: it has no moduli and cannot be the clock of prescription I or II, so AVED T-0009 takes option (b). To confirm with the owner |

## Corrections to the master prompt of 2026-12-08 (files win)

- §5.2 and §14: 2603.28865 is no longer "abstract only". It was read in full (dessert, branch `big-unknown`, note `literature/2603.28865.md`, L3): 172.81 ± 0.26 GeV, by Ball, ter Hoeve and Stegeman with the public NNPDF framework; no direct mass as input. On the meter: D = +0.0118 ± 0.0030, z = 3.96; with the α_s of the same fit (0.1204), z = 2.2.
- §13: `inverse-ceremony` is in the workspace as `physics/foundation/` (untracked). `dessert-P16-P20.zip`, `nowe-repo-S0.zip`, `galaz-czego-szukamy.zip` and the P16 to P20 and S0 reports were not found.
- §3: the dessert audit is clean on the local branch (the submodule `upstream/seed` is populated there).
- Study numbers: the local dessert branch `big-unknown` holds studies numbered P16 to P18 that are **not** the owner's P16 to P20; they are renumbered before delivery (queue item 4).
