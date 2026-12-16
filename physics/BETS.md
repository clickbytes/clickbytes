# The open inputs as bets

Coordination note of the physics domain, 2026-12-08. It holds no result of its own: every row cites the record that carries it. It follows a working rule the owner proposed: **first solve a small problem where the new principle gives a simpler answer with a number, then go into the unknown.** Einstein's theory, for example, was first trusted for the perihelion of Mercury.

## 1. Where objectivity says it more simply than GR plus the Standard Model

| Problem | GR + Standard Model | Theory of objectivity | Number to check | Record |
|---|---|---|---|---|
| Vacuum energy | it gravitates; it must be cancelled by hand to about 120 orders | a constant vacuum energy drops out exactly (sequestering, Kaloper and Padilla) | global form: closed space and a transient dark energy | ToO C2, H5, H8; `docs/decision-o5.md` |
| Do constants vary? | G, c and e are asked about one by one | only ratios have meaning; one observable | drift of v/Λ_QCD, ²²⁹Th clock | ToO O6, N2 to N12 |
| Time in quantum gravity | Wheeler–DeWitt has no time | time is a relation between clocks | none yet: O2 is proved for dust only | ToO O2; time-matters (HRCM) |
| Black-hole lifetime | t ∝ G²M³/(ħc⁴) | 3840π (M/m_Pl)⁴ Compton ticks | same physics in a simpler form | ToO E5 to E5c |

**First target: vacuum energy (the Λ field of the inventory).** Limits:
- The mechanism is Kaloper and Padilla's. ToO adds that closure requires closed space (H5, H6) and the bound H8.
- It explains why vacuum energy is not huge. It does not explain the value of Λ: the residual has the opposite sign to the observed dark energy (C3).
- It holds only in the global form of O5, and that choice is the author's (`decision-o5.md`).

**State of the bet, 2026-12-08** (worked in [ToO `docs/discharge-plan.md`](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/main/docs/discharge-plan.md)):
- **Curvature.** DESI DR2 + CMB with a cosmological constant gives Ω_K = (2.3 ± 1.1) × 10⁻³, 2.1σ toward open space. This is corrected: with w₀, w_a free, as the global form requires, 10³Ω_K = 0.6 to 1.1 ± 1.3, within 1σ of flat. DESI DR2 does not refute the global form. H8 stays at 0.4 %.
- **Transient.** w₀ > −1 at 2.8 to 4.2σ leans toward it. A negative constant plus fields with w ≥ −1 never crosses −1 (ToO `docs/discharge-plan.md` H13, proved symbolically in `proofs/discharge.py`, `h13_*`; this is not the H13 row of `docs/theory.md`; the idea is known: Gómez-Valent and González-Fuentes, arXiv:2508.00621, read at abstract level, ToO `docs/discharge-literature.md` L7).
- **Electron and the crossing (2026-12-16, ToO `docs/decision-o5.md`; SIRA K173, R178).** DESI-era fits prefer an electron mass 1 to 2 % larger at recombination (2 to 3.6σ; Smith et al. arXiv:2510.21931, Schöneberg and Vacher arXiv:2407.16845), which in the theory is a shift of v/Λ_QCD (O6) and, for a quadratic coupling, needs no hidden sector (N12, window 4·10⁻³⁰ to 10⁻²⁸ eV). It is not yet a bet that can be lost: BBN and recombination differ by about 1σ (electron or Higgs), and a ²²⁹Th/⁸⁷Sr trend near 10⁻¹² per year would test the Higgs case (about 12 to 17 months of the same series, own estimate: the 10-month series of arXiv:2602.16804 is 1.4 to 2.3 times above the window). For the global form of O5: the data do not require w to cross −1 at 3σ, but flat non-crossing fits trail CPL by 4 to 15 in χ², and the curved thawing fits that match CPL appear to use open curvature (Dinda and Maartens Figure 5: Ω_K0 ≈ +3.4·10⁻³, open, about 2σ, our conversion), the sign the global form forbids. A varying electron mass closes most of the thawing gap (Smith et al.). Nothing here is decided.
- **Can the transient be a held vacuum that steps down (discharge)?** A full step needs B ≈ 555 and a membrane tension of about (2.5 meV)³, the scale of ρ_Λ^(1/4); bubbles nucleate 0.4 mm wide. But one large step makes the transition redshift direction-dependent by a factor of about 3 (estimate), and many small steps are a smooth w ≥ −1 fluid. So discharge adds a mechanism, not an observable. Whether nucleation changes the sequestering constant ΔΛ is open.
- Data (BAO + Planck 2018 distance priors + three supernova samples, flat): CPL Δχ² = 7.2 (Pantheon+), 10.4 (DES-Dovekie), 13.3 (Union3) over ΛCDM; a late step-down 3.6, 6.2, 8.5 (δ 8 to 16 %, z_s at the lower bound; with the bound lowered it moves to z_s 0.03 to 0.08). Allowed, 50 to 64 % as good as CPL. Only a single small step can act today in the Kaloper–Westphal framework (|q| < 1 discharges are frozen). Checked against the Planck likelihoods (low-ℓ TT and EE, plik-lite, lensing; Cobaya native, CAMB): the compressed priors understated both gains, CPL to about 9.1 and the step to about 6.0 (Pantheon+), ranking unchanged. **With the unbinned Planck NPIPE CamSpec likelihood (all parameters free) the preference shrinks to Δχ² ≈ 1.8 for CPL and ≈ 0 for the step: the CMB likelihood choice matters at the level of the whole effect, and the step is allowed, not demanded.** A converged four-chain MCMC for CPL (R̂ ≤ 1.05) gives w = −0.86 ± 0.05, w_a = −0.47 ± 0.19, a mild volume-limited preference for w_a < 0 (the earlier single-chain reading of ΛCDM-centred was burn-in and is corrected). Direction test (Pantheon+, z < 0.1): the dipole in H₀ is 4 % before the 2M++ peculiar-velocity correction (about 6σ) and 1.8 % after it (about 2.3σ): the correction removes about 60 %, the remainder is not significant and does not separate a nearby wall from reconstruction error.
- **Where it lives in O5:** a discharge changes the flux Q (Kaloper 2018), which is the local form. It cannot be the transient of the global form.

## 2. Each open field as a bet: which invariance would fix it, and what would it require

The method is Pauli's question, and the lab has already used it once: the axion is what Peccei–Quinn symmetry requires in order to explain why θ_QCD is nearly zero.

| Field | Invariance that could fix it | What it requires | Status | Record |
|---|---|---|---|---|
| θ_QCD | Peccei–Quinn | an axion; about 0.1 µeV if σ also gives N its mass | not found | AVED; DESERT.md §4 |
| neutrino masses | broken lepton number (seesaw) | heavy N; M_N ≈ 4.5 × 10¹³ GeV under F1 and F2 | not confirmed | ToO L11; dessert P14 |
| mixing angles, fermion masses | flavour symmetry, e.g. modular | specific angles, the neutrino ordering | sealed in SEED (E6 to E8); JUNO, DUNE | SEED `predictions.md` |
| α_s (no unification) | unification | residents of the desert | fails in the Standard Model alone | dessert |
| m_H | scale invariance at M_Pl (FOUNDATION) | m_t = 170.97 ± 0.48 GeV | 2.1σ (SEED E1); 2.4σ with the top-mass definition (dessert P7) | SEED `foundation.md` |
| Λ | invariance under a shift of the vacuum energy | closed space, transient dark energy | alive: Ω_K within 1σ of flat when the dark energy is free; w₀ > −1 leans toward the transient | ToO H5, H8; ToO `discharge-plan.md` H13; §1 |

None of these bets is won yet. Each has a measurement that can lose it.
