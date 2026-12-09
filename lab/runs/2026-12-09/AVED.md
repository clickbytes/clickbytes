# AVED, run of 2026-12-09
Node: I1 (is the gap of claim 11 of AVED a difference of definition?)

Form and sense: no form of FOUNDATION is involved; this is the Standard Model alone (no residents), so "empty" in the literal sense up to the instability scale.

Prediction (committed at 16aee90, `analysis/v09/PLAN.md` on branch `research/instability-scale`, before any script): SMASH's text (read before the plan) defines Λ_I as λ = 0 with two-loop running, the engine's own definition. The engine's λ_eff = 0 crossing lies 0.6 to 1.0 decades above its λ = 0 crossing (Buttazzo's ratio 13/2 = 0.81 decades), so a change of definition closes about half of the 1.64 decades and the gap is **not** a definition. Two-loop running moves λ = 0 by less than 0.2 decades.

Readings (sources, with the passage):
- Buttazzo et al. 1307.3536v4 §4.3 (arXiv PDF): eq. (67) log10(Λ_V/GeV) = 9.5 + 0.7(M_h − 125.15) − 1.0(M_t − 173.34) + 0.3(α3 − 0.1184)/0.0007, with Λ_V = (max V_eff)^(1/4), the top of the barrier; "Λ_λ ≈ 2Λ_V" (λ = 0, MS-bar); "Λ_I ≈ 13Λ_V" (λ_eff = 0, Landau gauge). So the gap between the two definitions in the hypothesis is a factor 6.5, 0.81 decades, not more. Recorded in AVED `sources/S-0011.md` (reading level raised to extract). dessert's note `literature/1307.3536.md` does not hold these numbers.
- SMASH 1610.01639v2 §5, Fig. 5 (arXiv PDF, full text read for this passage): "the instability scale Λ_I at which the SM Higgs quartic coupling crosses zero"; caption: "tree-level potential, improved by two-loop RGEs"; §5.4: "m_t was fixed at 172.38 GeV, which corresponds to Λ_I ≃ 6.5 × 10^12 GeV". SMASH uses λ = 0.

Result (all in `analysis/v09/output.txt` of AVED, branch `research/instability-scale`, script `analysis/v09/instability.py`):
- Gate G1 (λ = 0 at Buttazzo's point M_t 173.34, M_h 125.15, α_s 0.1184, tolerance ±0.3 decades): 10^9.792 against 2 × 10^9.5 = 10^9.801. Passed.
- Gate G2 (one-loop Landau λ_eff = 0 there): 10^10.519 against 13 × 10^9.5 = 10^10.614. Passed. The engine's ratio is 0.73 decades against Buttazzo's 0.81.
- SMASH's inputs, three loops: λ = 0 at 10^11.171 (= 1.48e11, claim 11 reproduced), λ_eff = 0 at 10^11.959 (9.1e11). Definition closes 0.79 of 1.64 decades; 0.85 decades remain below 6.5e12 (10^12.813).
- SMASH's inputs, two loops (SMASH's order): λ = 0 at 10^10.986, λ_eff = 0 at 10^11.765: the gap widens by 0.19.
- Side finding: eq. (67) extrapolated linearly to SMASH's inputs gives Λ_λ ≈ 10^10.76, 0.4 decades below the engine; the linear formula is not exact one GeV away from its point (not investigated).
- Recorded as claim 50 of AVED (`claims/C-0050.md`, computation, computed); question 17 answered (no); iteration 9 filled.

Prediction held: yes (all three parts; the two-loop shift −0.185 was just inside the 0.2 bound).

What it changes in the tree: I1 → against (the gap is not a definition: SMASH and the engine both use λ = 0, and even the λ_eff definition leaves 0.85 decades). Per RUN-PLAN §6 the engine would be "suspected", but the engine reproduces Buttazzo et al.'s printed Λ_λ to 0.01 decades and Λ_I to 0.1, so the evidence points at SMASH's side (their matching of y_t from m_t, or their two-loop running), not at the engine. The remaining 1.64 decades correspond to about 1.6 GeV of top mass at eq. (67)'s slope. I stays open: next step is SMASH's y_t matching at m_t. AVED's seal stands; I2's list still matters only if SMASH's number were right.

For facts.toml: the instability scale fact (Λ_I): value at SMASH inputs 1.48e11 GeV (λ = 0, engine, three loops) confirmed; add the definition explicitly ("λ(μ) = 0, MS-bar, three-loop running, Buttazzo matching") and note λ_eff = 0 at 9.1e11 GeV; status of the SMASH 6.5e12: "same definition, unexplained, not a convention" (owner record: claim 50 of AVED). dessert's Λ_I = 4.0e10 GeV is at different inputs; not checked here.

For other repositories: dessert: its note `literature/1307.3536.md` should add §4.3, eq. (67) and the ratios Λ_λ ≈ 2Λ_V, Λ_I ≈ 13Λ_V (title check still open). dessert (I2): the definition is not the explanation, so a shift of Λ_I by 1.6 decades remains a live scenario only if SMASH's matching is right.

Pull requests: https://github.com/clickbytes/AVED/pull/13 (I-0009, from `research/instability-scale`), https://github.com/clickbytes/AVED/pull/14 (T-0020, from `research/ci-analyses`, unmodified; it had no PR and is 0 commits behind main).

Not done, and why:
- `python tools/release.py --open 0.9 --question Q-0017` was refused: the new question cannot be committed on `main` first ("Q-0017 is not an open or proposed question"), and no existing open question fits. Worked on `research/instability-scale` instead. Both PRs target `main` because no `version/0.Y` is open; by AGENTS.md they should enter `version/0.9`: the manager should open it (with Q-0017, now answered, or decide how) and retarget. The iteration record I-0009 carries `version: 0.8` because the validator refuses a version newer than the current; set it to 0.9 then. No version closed or released.
- λ_eff is one loop without the Higgs/Goldstone terms and the wave-function factor (G2 is 0.1 decades low); SMASH's y_t matching not read.
- `python build.py --check` and `python build.py --test` (every suite, including analyses) passed locally; CI on the PRs not watched.
