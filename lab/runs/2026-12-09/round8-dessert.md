# dessert, run of 2026-12-09 (round 8: the exact four-loop term in critical.dyt4)
Node: I (the four-loop term in the engine's y_t; the critical top mass)

Prediction (committed alone at a0565f9, `notes/dyt4-exact/PREDICTION.md`, before the change was run): dyt4 goes from −0.001036 to −0.00118 ± 0.00003 at M_t 172.5, α_s 0.1180; the critical pole mass with `four=True` (M_h 125.20, α_s 0.1180, M_W 80.3692) rises from 171.151 to 171.175 ± 0.005 GeV, the four-loop MS-bar critical mass from 161.435 to about 161.457 GeV; the three-loop mass and Λ do not move; the pinned SEED iteration 164 test fails.

Result (numbers in `notes/dyt4-exact/NOTE.md` of patch 0002; computed on branch `fix/dyt4-exact`, CPU float64, 800 steps, 24 bisection steps):
- Rules: CLAUDE.md and FRAMEWORK.md do not forbid changing `critical.py` outside a study (only `sm.py` formulas, sealed and generated files). A formula entering code must be at L3: z_m^(4)(n_l = 5, μ = M) = −859.96 ± 21.5 was read in the arXiv source (`D:\work\run\smash-yt\r6\src\marquard\mass4l_arXiv_2.tex` 397-404, definition z_m = m(μ)/M at 178-188), and V = 246.21971 GeV in `D:\work\run\smash-yt\r6\src\buttazzo\artv2.tex` 547. `literature/1502.01030.md` raised to L3 for those parts, title checked (tex 38).
- `critical.dyt4(M, a3)` = √2 M / V × (−859.96) × (α_s(M)/π)^4, α_s from `qcd.alpha6`. Values: −0.0011746 at (172.5, 0.1180), −0.0011749 at (172.6, 0.1180), −0.0011924 at (172.38, 0.1185); these match round 6's `r6_output.txt` (−0.001175, −0.001175, −0.001192).
- Critical pole mass, `four=True`: 171.151 → 171.175 GeV (+0.024). MS-bar four-loop critical mass: 161.435 → 161.458 GeV. Three-loop critical mass: 170.972 GeV, unchanged.
- New test `tests/test_engine.py::test_dyt4_is_the_exact_four_loop_term` pins dyt4(172.5, 0.1180) to −0.00118 ± 0.00003; it passes.
- `python tools/dessert.py check`: audit clean. `python -m pytest -q`: 1 failed, 25 passed, 2 skipped. The failure is `test_critical_masses_of_seed_iteration_164` (M4 171.175 vs pinned 171.151, tolerance 0.002; the MS-bar value 161.435 it pins is the centre of sealed row E14). Not fixed, as instructed.

Prediction held: yes. 171.175 predicted ± 0.005, 171.1747 found; MS-bar 161.457 predicted, 161.458 found; the pinned test failed as predicted.

What it changes in the tree: I narrows. The engine's four-loop y_t term is now the exact μ = M_t term (−0.00118). The critical top mass at four loops moves by +0.024 GeV, which is small against DYT_TH's effect. Λ_I is unchanged because `mu_cross` does not use dyt4. Round 6's interpolated 10^11.57 at SMASH's inputs would apply only if the owner lets Λ use it.

For facts.toml: instability-scale, note: "engine critical.dyt4 = exact four-loop term (Marquard z_m^(4) = −859.96, × y_tree): −0.00118 at M_t 172.5, α_s 0.1180 (dessert patch dessert-dyt4-exact-2026-12-09, not yet applied); critical pole mass at four loops 171.175 GeV (was 171.151); Λ does not use it". Owner record: dessert `notes/dyt4-exact/NOTE.md` once applied.

For other repositories:
- dessert (owner decisions): (1) sealed row E14 is centred on 161.435 from the old chain. Either keep the old form as a separate function that reproduces SEED iteration 164 and E14, or move the pin to 171.175 / 161.458 with a decision. (2) Whether Λ (`mu_cross`) should use dyt4. Doing so changes sealed numbers.
- AVED (claim 50): the four-loop candidate is −0.00118 (unchanged from round 6).

Pull requests: none (dessert accepts patches only). Patches in `D:\Git\physics\dessert\suppl\dessert-dyt4-exact-2026-12-09\`: 0001 is the prediction alone, 0002 is the change, test, literature note, INDEX and NOTE.md, plus APPLY.md. Base origin/main 531ad8e. Branch `fix/dyt4-exact` in `D:\work\run\dessert3`, not pushed.

Not done, and why:
- The failing pinned test (SEED iteration 164 / sealed row E14) was not changed. That is the owner's decision.
- Λ was not made to use dyt4 (instruction; it changes sealed numbers).
- The docstring of `pole_mass` still says "(the chain of SEED iteration 164)". With this patch that is no longer exactly true; left for the owner along with the E14 decision.
- `qcd.py`'s citation "eq. 14" for the c_k was not corrected (round 6: the source labels it `eq::mt`, tex 459-471). Outside the minimal change.
