# THEORY-OF-OBJECTIVITY, run of 2026-12-09
Node: F1 (do two residents still fix a mass under tangency?)

Prediction (committed at 93b7689, `analysis/l11-tangency/PLAN.md`, branch research/l11-tangency): under tangency (TAN) no y_N is fixed. TAN is one condition on two couplings (kappa, y_N), so it leaves a one-parameter family. The touching point mu* rises with y_N, and reaches the end point exactly at the F1+F2 value (0.27), so L11 is the edge of the family. Above that value the minimum sits at the end point with beta_lambda < 0. For F1+F2 at other end scales I expected y_N to go roughly as beta_lambda(end)^(1/4): about 0.27 at M_Pl/sqrt(2) and about 0.23 at the reduced Planck mass.

Result (all numbers are in `analysis/l11-tangency/output.txt` of THEORY-OF-OBJECTIVITY, PR #7, produced by `run.py`, which imports `archive/handover/seed_lambda/seed_lambda.py` unchanged):
- Inputs: SEED's flow (three-loop SM, one-loop S and N, step thresholds); m_t = 172.60 GeV; singlet with a vacuum value, lambda_S = 0.1, M_S = 1e9 GeV (also 1e3 GeV); m_nu = 0.05 eV.
- Gate (F1+F2 at M_Pl = 1.22e19 GeV): kappa = 0.0695, y_N = 0.2729, M_N = 4.516e13 GeV. PASS (L11: 0.273, 4.5e13).
- TAN (min over M_t <= mu <= mu_end of lambda = 0), M_S = 1e9 GeV, end point M_Pl: for every y_N from 0 to 0.27, one kappa gives tangency (kappa from 0.0669 to 0.0694). The minimum is **strictly inside** the range: mu* = 1.64e18 GeV at y_N = 0, 3.16e18 GeV at 0.20, 1.12e19 GeV at 0.27. At mu*, |beta_lambda| <= 1e-6, which is the grid's resolution. From y_N = 0.28 up, the minimum is **at the end point** with beta_lambda < 0 (-8.5e-6 at 0.28, -1.3e-4 at 0.35). **No y_N is selected.** L11's 0.273 is the point where the interior touching point reaches M_Pl. M_S = 1e3 GeV gives the same picture: kappa from 0.0552 to 0.0572, mu* from 1.58e18 to 1.07e19 GeV.
- The interior part of the family is the same at all three end scales (same kappa and mu* wherever mu* < mu_end). Only its edge moves: the touching point becomes an end point at y_N ≈ 0.26 for M_Pl/sqrt(2) and at y_N ≈ 0.15 to 0.20 for the reduced M_Pl.
- F1+F2 at the end point, M_S = 1e9 (1e3) GeV:
  - M_Pl: y_N = 0.2729 (0.2747), M_N = 4.52e13 GeV.
  - M_Pl/sqrt(2) = 8.63e18 GeV: y_N = 0.2597 (0.2616), M_N = 4.09e13 GeV.
  - reduced M_Pl = 2.43e18 GeV: y_N = 0.1707 (0.1759), M_N = 1.77e13 GeV.
  - So M_N changes by a factor 2.6 between M_Pl and the reduced Planck mass. JUNCTION's one-loop scaling estimated about 40 %.
- Side note: with y_N = 0, the singlet alone touches at 1.6e18 GeV, not at the SM's 4.8e17 GeV (JUNCTION), because the portal term kappa^2/2 adds to beta_lambda.

Prediction held: partly.
- Held: under TAN no y_N is fixed; the touching point is interior and rises with y_N; L11 is the edge of the family.
- Failed: the end-scale magnitude. I predicted 0.23 at the reduced M_Pl; the result is 0.171, so the shift is larger than the beta^(1/4) scaling gives. The value at M_Pl/sqrt(2) (0.260 against about 0.27) was close.

What it changes in the tree: F1 → against. "Two residents fix a mass" does not survive the objective form. Under tangency the pair predicts no M_N. It only gives an upper bound, y_N <= 0.27 (M_N <= 4.5e13 GeV at 0.05 eV), if the touching point must lie below M_Pl, and that bound depends on the end-scale convention (0.17 at the reduced Planck mass). Per RUN-PLAN section 6, this is outcome 2: "F1 and F2 predict no mass" holds in every objective form, and L11 was an artefact of the end scale. Leaf 5 of the plan (a sealed prediction of M_N from tangency) is not reached.

For facts.toml: if the lab records L11, record it as "conditional on F2 at the end point; no mass under TAN". Proposed values: L11 y_N = 0.273 (M_Pl), 0.260 (M_Pl/sqrt(2)), 0.171 (2.43e18 GeV), owner THEORY-OF-OBJECTIVITY, `analysis/l11-tangency/output.txt`, status computed. I did not edit facts.toml.

For other repositories:
- clickbytes `physics/JUNCTION.md` section 2 should replace its "about 40 %" estimate for M_N with the computed factor 2.6, and confirm "not fixed by FOUNDATION" (section 3).
- DESERT.md: "M_N ≈ 4.5e13 GeV is fixed" becomes "not fixed under tangency; at most 4.5e13 GeV if mu* <= M_Pl".
- dessert's proposed P13 (the two-resident study), if run, should be run under TAN as well.
- proposal-tangency.md in THEORY-OF-OBJECTIVITY: the item "L11 must be redone" is now done.

Pull requests: https://github.com/clickbytes/THEORY-OF-OBJECTIVITY/pull/7 (research/l11-tangency; pytest -q: 117 passed)

Not done, and why:
- The README summary (item 5) and the consistency table row 6 in theory-space.md still describe L11 without the tangency result. I left them for the author, because the change concerns how O4 is stated (proposal-tangency is the author's decision).
- There is no test for the new result in tests/. The run takes about 3 minutes, and it is an analysis, not a proof.
- Limits of the tangency search: y_N is sampled on a grid of 12 values. Where the minimum sits at the singlet threshold, the scan keeps the grid value, because lambda jumps there; this did not affect any of the reported points.
