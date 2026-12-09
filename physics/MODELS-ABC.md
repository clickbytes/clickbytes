# The objectivist model against the relativistic one, and a model in the middle

Coordination note of the physics domain, 2026-12-08. The two ends are the repositories' own: **B** is general relativity (the sector of objectivity with changes 2 to 5 frozen, SPECIAL-THEORY-OF-OBJECTIVITY E7), **A** is objectivity with its one observable, O6. **C**, the carrier (*nośnik*) of time between space and matter, is **this note's construction** and is marked [inference]. Every number is cited or recomputed by [`scripts/models_abc.py`](../scripts/models_abc.py), which also checks the equations symbolically.

![Three models of time and mass](figures/models-abc.svg)

## 1. One family, two knobs

In a weak static potential U = GM/(rc²), every kind of matter A has a rest mass

  **m_A(U) = m_A(0) · exp[ −(κ + ε q_A) U ]**

- **κ**: a coupling the same for every body. A common change of units (Dicke 1962; ToO E2: a mass varying alike for all matter is a metric Ω²g, invisible to every comparison between bodies).
- **ε = −d ln(v/Λ)/dU**: the coupling that depends on composition through q_A, the Higgs-made part of the mass (ToO S2, N1; Damour and Donoghue 2010, eqs. 73 to 75). This is O6. Only differences of q are physical; what the kinds share is absorbed in κ, so q is measured from a reference kind (Pt in the figure).

| | B: relativistic | C: the carrier [inference] | A: objectivist |
|---|:-:|:-:|:-:|
| κ | 0 | ≠ 0 | ≠ 0 (a gauge) |
| ε | 0 | 0 | ≠ 0 |
| what carries time | the metric: dτ² = −g_μν dx^μ dx^ν / c² | the scale field (the vacuum's broken scale), read alike by every kind: ν = m c²/ħ, with m varying alike | matter, kind by kind: ∫(−T) d⁴x = Σ mᵢτᵢ (P1, P2) |
| masses | constants | vary in space with U, alike for all | vary with U, differently for each kind |
| units | fixed | a matter of description (E1) | a matter of description (E1) |
| the kinds share one time | always | always | only if q is equal or ε = 0 (S4) |

## 2. What each model predicts (proved in the script, for any U(x))

| Observable | B | C | A |
|---|---|---|---|
| rate of clock A seen from far away | ν_A(0)(1 − U) | ν_A(0)(1 − U) e^{−κU} | ν_A(0)(1 − U) e^{−(κ+εq_A)U} |
| ratio of two kinds' clocks, ν_A/ν_B | constant | constant, for every κ | **exp[−ε(q_A − q_B)U]**, exact |
| free fall of kind A | a = a_GR | a = (1 + κ) a_GR, the same for every body | a = (1 + κ + ε q_A) a_GR |
| Eötvös parameter η_AB | 0 | **0 for every κ** | ε(q_A − q_B) / (1 + κ + ε q̄), so to first order **ε(q_A − q_B)/(1 + κ)** |

As long as the carrier has no dynamics of its own, B and C cannot be told apart by any comparison of clocks or of falling bodies, except through the value of Newton's constant: both carry the same factor (1 + κ), so C is then general relativity with G_eff = (1 + κ)G (a statement of E2). **This is true only for matter-only comparisons.** Once the carrier has a field equation (§7), light and matter disagree about G and C becomes distinguishable from B by one number, γ.

## 3. How large A may be

MICROSCOPE: η(Ti, Pt) = [−1.5 ± 2.3 ± 1.5] × 10⁻¹⁵ (Touboul et al. 2022). With q_Ti − q_Pt = −2.83 × 10⁻³ (ToO N1, reproduced by the script) and the bound taken at |central| + 2σ as in ToO N2:

| | value |
|---|---|
| bound on \|η\| | 6.99 × 10⁻¹⁵ |
| **bound on \|ε\|** | **2.47 × 10⁻¹²** (ToO N2: 2.5 × 10⁻¹²) |
| largest ln(ν_Ti/ν_Pt) that A can show at the Earth (U = 7 × 10⁻¹⁰) | 4.9 × 10⁻²⁴ |
| the same at a white dwarf's surface (U ≈ 2.5 × 10⁻⁴) | 1.8 × 10⁻¹⁸ |
| the same at a neutron star's surface (U ≈ 0.2) | 1.4 × 10⁻¹⁵ |
| η that ε = 1 would give | 2.6 × 10⁻³, which is 3.7 × 10¹¹ times the bound |

So the objectivist model in the form the repository uses (Model B of its own naming: the field is sourced by gravity, L8) is squeezed against the relativistic one. **Every model between A and B is a point on the segment 0 ≤ ε ≤ 2.5 × 10⁻¹²**: the middle has no room of its own along ε. What fills the middle is κ: C is the model where the objectivist ontology (time carried by mass, units as description) holds and the observables are relativistic.

## 4. What this note does and does not show

- It shows the three models as one family with two parameters and the observables as functions of them; the equations are checked, and the numbers reproduce ToO's.
- It does **not** show that C is a different physical theory from B. By E2 it is B in another description with a renormalised G. If a model that is neither (for instance one in which the clock of matter is not Compton-like) is wanted for the middle, it needs another definition of time.
- The family assumes a weak static field and a field sourced by gravity (ToO Model B, L8). A free field (ToO Model A′) is not bounded by MICROSCOPE in this way, and there the clocks can compete (ToO, theory space).
- The figure's top row and the free-fall panel use κ = 0.3 and ε = 30, about 10¹³ times the bound. This is the only way to show the fan in A; the lower panels use the real bound.
- Charges are DD's, for the nuclei of the test masses; clock transitions of atoms (Cs, Yb⁺, ²²⁹Th) have their own sensitivities, not used here.

## 5. Where time would have to sit to lie between space and matter [inference]

The repository's own split (ToO O1 to O3) already gives three places, not two:

| Place | What it carries | Where it is in the record |
|---|---|---|
| **space**: the causal class (light cones, the conformal class of the metric) | order, no duration | O1: matter does not carry it; where T = 0 there is order but no duration (O2) |
| **the vacuum scale**: the conformal factor Ω, the Higgs value v, the strong scale Λ_QCD, and the curvature Λ | the **rate** | O3: scale is broken by v and Λ_QCD (classically) and by running (quantum). C3 and O5: Λ counts the Compton phase of all matter per 4-volume |
| **matter**: m_A = a_A Λ_QCD + b_A v | the **count** of ticks N = m_A c² τ / ħ (L5) | P1, P2: ∫(−T) d⁴x = Σ mᵢτᵢ |

So what lies between space and matter, the **carrier (C)**, is **the vacuum's broken scale**, the field on which both depend: a field that lives everywhere (it is of space), that gives matter its mass (it is of matter), and that matter sources in turn (φ ∝ U, L8). Time is the scale-breaking accumulated along a history (O2), read by matter and written into the vacuum.

In the notation of this note, B puts the whole rate into the metric (Ω is part of g, so every kind reads the same Ω), C puts a universal part in the scale field (κ), and A also lets kinds read the scale field differently (ε q_A). The share of a clock's rate change that is composition-specific is ε(q_A − q_B)/(1 + κ), which is the Eötvös parameter to first order: **at most 7 × 10⁻¹⁵** for Ti against Pt. To fourteen digits, time sits in the universal scale; what is left for the part that only matter reads is below that.

What this requires of a model that wants time truly in the middle: a dynamical scale field with its own source, coupled to the trace T (L8), whose coupling is not universal. The price is N2 and N4.

## 6. For the other repositories

| Repository | Use |
|---|---|
| **SPECIAL-THEORY-OF-OBJECTIVITY** | decide whether C belongs in the correspondence dictionary as "objectivity with ε = 0"; the sentence "GR is the sector with changes 2 to 5 frozen" would then read "…with ε = 0 and κ absorbed into G" |
| **time-matters** | HRCM's "clock rates belong to matter" is the C row if every kind shares one rate law, and the A row if kinds differ; this note does not decide which |
| **mass-confusion** | its C-0011 (a few percent shift of the electron at recombination) needs a field; ToO N4 states the price, a universal coupling tuned to zero to about 7 × 10⁻⁸ |
| **time-will-tell** | none from this note |

## 7. The carrier with its own dynamics (iteration 1) [inference; derived in [`scripts/carrier.py`](../scripts/carrier.py)]

![The carrier's allowed region](figures/carrier-bounds.svg)

**Model.** Einstein frame (G = c = 1): S = (1/16π)∫√−g [R − 2(∂φ)²] + S_matter[A(φ)² g], with A = e^{α_u φ} and a mass m_A(φ) = m_A0 e^{α_A φ}, α_A = α_u + δ q_A. The field is sourced by matter, ∇²φ = 4π α_S ρ, so around a static mass φ = −α_S U. Then **κ = α_S α_u** and **ε = α_S δ**, which makes the two knobs of §1 products of a source charge and a test charge. With α_S = α_u = α₀ this is the Brans–Dicke class: κ = α₀² = 1/(2ω + 3).

**What matter sees and what light sees** (derived, checked symbolically; not quoted):

| | formula |
|---|---|
| metric of matter, g = A² g̃ | g₀₀ = −1 + 2(1 + κ)U, g_ij = (1 + 2(1 − κ)U) δ_ij |
| PPN γ | **(1 − κ)/(1 + κ)**, so γ − 1 = −2κ/(1 + κ) (Brans–Dicke: γ = (1 + ω)/(2 + ω)) |
| clock rate | 1 − (1 + κ)U: the clock of §2 |
| free fall | a = (1 + κ) a_GR: orbits measure G(1 + κ)M |
| light | follows the null cones of g̃ (conformal invariance): deflection 4GM/b with the **bare** G |

So orbits and light disagree about the mass of the Sun by the factor (1 + κ). **That ratio is what C adds to B**, and C is no longer "B with another G".

**Bounds.**
- Cassini: γ = 1 + (2.1 ± 2.3) × 10⁻⁵ (Bertotti, Iess and Tortora 2003, Nature 425, 374; **[abstract]**). A universal coupling has κ ≥ 0, so γ < 1 and the lower edge bounds it: γ − 1 ≥ −2.5 × 10⁻⁵ at 2σ, hence **κ < 1.25 × 10⁻⁵** (α₀ < 3.5 × 10⁻³; Brans–Dicke ω > 4 × 10⁴). With ToO N2's |central| + 2σ convention it would be 3.4 × 10⁻⁵.
- MICROSCOPE: ε < 2.47 × 10⁻¹² (§3).
- Together (the corner of the figure): **δ/α_u < 2.0 × 10⁻⁷**. If the carrier's universal part saturates Cassini, its coupling is the same for every kind to seven decimal digits, and the composition-dependent part of a clock's rate change is below 5.6 × 10⁻¹⁰ of the universal part. These are not independent of κ: if α_u → 0 (a carrier that couples to composition only) the ratio is not bounded, and only ε is.
- β − 1 = ½ β₀ κ²/(1 + κ)² is 7.8 × 10⁻¹¹ β₀ at the bound: weak-field tests leave β₀ free.

**A massive carrier** (range λ, Yukawa; free fall carries (1 + r/λ)e^{−r/λ} from the gradient of e^{−r/λ}/r). Computed for point sources and two tests only:

| λ [m] | κ allowed (Cassini, orbits at 1 au) | ε allowed (MICROSCOPE, 7080 km) |
|---|---|---|
| 10⁷ | none | 2.9 × 10⁻¹² |
| 10⁹ | none | 2.5 × 10⁻¹² |
| 10¹⁰ | 2.5 | 2.5 × 10⁻¹² |
| 10¹¹ | 2.2 × 10⁻⁵ | 2.5 × 10⁻¹² |
| 10¹² | 1.3 × 10⁻⁵ | 2.5 × 10⁻¹² |
| ∞ | 1.25 × 10⁻⁵ | 2.47 × 10⁻¹² |

A carrier shorter than about 10¹⁰ m escapes Cassini. These two tests do not close that window: the Earth–Moon orbit (4 × 10⁸ m) and laboratory torsion balances (not used here) would.

**Cosmology.** In flat ΛCDM (Ω_m = 0.315 and H₀ = 6.9 × 10⁻¹¹ per year, both from memory) the field equation φ″ + (3 + H′/H²)φ′ = −(3/2) α Ω_m gives φ′ = −0.45 α today and **Ġ/G = −7.8 × 10⁻¹⁶ per year** at the Cassini bound. Lunar laser ranging limits |Ġ/G| to about 10⁻¹³ per year (from memory, not read), so it does not test the carrier.

**What this changes in the note.**
- C is a model with one new observable (γ, or equivalently the ratio of the Sun's mass from orbits to its mass from light) and a bound, not a name.
- The universal part of the carrier is **below 1.25 × 10⁻⁵**, and if it saturates that, the composition part is below 2 × 10⁻⁷ of it: along both axes of the family the room is small. The objectivist model A and the carrier C are both squeezed against B, A by MICROSCOPE and C by Cassini.
- Time can sit in the carrier at full strength only if the carrier is short-ranged (below about 10¹⁰ m), which makes it a local field and not the cosmic scale.

**Not done.** Screening mechanisms (chameleon, symmetron), photon couplings (α variation), a potential for φ, extended bodies, the lunar and torsion tests, and the full-text reading of the Cassini paper.
