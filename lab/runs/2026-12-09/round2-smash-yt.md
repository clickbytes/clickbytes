# SMASH y_t matching (round 2), run of 2026-12-09
Node: I (next study 1: SMASH's matching of y_t)

Prediction (written here before any computation, after reading SMASH's text; no repository commit by instruction):
- SMASH 1610.01639 §5.4 states its y_t comes from the top pole mass with one-loop electroweak and three-loop QCD corrections at μ = m_t. This differs from Buttazzo et al.'s (two-loop electroweak, four-loop QCD) by only a few 10^-3 in y_t. That is at most about 0.5 GeV of top mass and 0.5 decades. It cannot close 1.64 decades alone.
- "Simpler" matchings (tree-level y_t = √2 m_t / v, or one-loop QCD only) give a larger y_t, because the higher QCD orders are negative. They therefore move Λ_I down, not up. No simpler y_t matching reproduces 6.5e12 GeV.
- Reproducing 6.5e12 at SMASH's inputs needs y_t(m_t) lower by about 0.009, about 1.6 GeV of top mass. That is larger than the whole O(α) electroweak correction to y_t. If such a shift exists in SMASH, it comes from something other than a loop order: a top-mass scheme, an input slip, or their λ matching. The most likely is a different input point, given that SMASH's own §1 and §3.4.1 and both companion papers print Λ_I ~ 10^11 at the central values.

Readings (reading level: SMASH 1610.01639 full text of §1 to §5.4 and §6.1 to §7.1 from the arXiv HTML. The PDF did not decode. Appendix B (two-loop betas) and the reference list were not read, so references [17], [152], [153, 154] are unidentified. Companion papers 1610.05040 (full text) and 1608.05414 (body, partial references)):
- 1610.01639 §5.4: y_t comes from the top mass with "one-loop electroweak corrections [152]" and "three-loop strong coupling corrections at the scale m_t [153, 154]". Gauge couplings come from the PDG; α_s(m_Z) = 0.1185 (§5). The running is two-loop, and the Fig. 5 caption says "tree-level potential, improved by two-loop RGEs". §5.4 says "m_t was fixed at 172.38 GeV, which corresponds to Λ_I ≃ 6.5 × 10^12 GeV". No initial y_t or g_i values are printed. λ_H(m_h) = 0.132 is printed (§5.3).
- The same paper's §1 and §3.4.1, and both companions (1608.05414 §IV, "for the measured central values ... [PDG 2016]"; 1610.05040), print Λ_I ~ 10^11 GeV. §3.4.1 cites a plateau at m_t ≈ 171.75 GeV [113].

Result (all numbers in `D:\work\run\smash-yt\output.txt`, from `smash_yt.py` and `lam_mh.py` there. Engine: dessert `src/dessert` at clone HEAD, `matching.start` plus `sm.beta`, RK4, 200 steps per decade):
- Check: no shift, three loops, λ = 0 at 10^11.171. Two loops: 10^10.986. Both are the values of claim 50 of AVED.
- The engine's y_t(M_t) at SMASH inputs is 0.93150 (Buttazzo eq. 57); α_s(M_t) = 0.10847.
- Simpler matchings (y_t = √2 M_t/v × the QCD series m(M_t)/M_t in α_s(M_t) with coefficients 0.4244, 0.9246, 2.593, 8.949; the coefficients are from memory, so treat them as pointers; no electroweak part):

  | Matching | y_t | Δy_t | log10 Λ(λ=0) |
  |---|---|---|---|
  | tree | 0.99010 | +0.0586 | 5.61 |
  | 1-loop QCD | 0.94452 | +0.0130 | 8.59 |
  | 2-loop QCD | 0.93375 | +0.0023 | 10.53 |
  | 3-loop QCD | 0.93048 | −0.0010 | 11.52 |
  | 4-loop QCD | 0.92925 | −0.0023 | 11.99 |

  So the electroweak part of Buttazzo's y_t is net +0.0023. SMASH's stated matching (3-loop QCD + 1-loop EW) differs from Buttazzo's by the missing 4-loop QCD (+0.0012 in y_t, which lowers Λ) and by the 2-loop EW terms (not computed here, size ~10^-3). Even dropping the electroweak correction entirely (QCD-only) reaches at most 10^11.5 to 10^12.0.
- What 6.5e12 (10^12.813) requires: Δy_t(M_t) = −0.00396 at three loops (−0.00458 at two loops), or M_t = 171.692 GeV (−0.69 GeV) at three loops (171.585 at two loops), or Δλ(M_t) ≈ +0.0026 (scan: +0.002 gives 12.33, +0.003 gives 13.10).
- λ check: the engine gives λ(μ = m_h) = 0.13249, which matches SMASH's printed λ_H(m_h) = 0.132. A shift of +0.0026 would print as 0.135, so the λ matching is excluded at the printed precision.
- SMASH's "10^11 at central values": the engine gives 10^10.08 at M_t 173.1 and 10^9.79 at 173.34, so SMASH's ~10^11 also sits about one decade above the engine.

Prediction held: partly.
- Held: the stated SMASH matching is not simpler than Buttazzo's by enough. Tree-level and 1-loop or 2-loop QCD matchings move Λ_I down (to 10^5.6, 10^8.6 and 10^10.5), not up. No y_t matching order reproduces 6.5e12.
- Failed: the size of the required shift. It is Δy_t = −0.0040, equal to 0.69 GeV of M_t, not 0.009 or 1.6 GeV. Near M_t ≈ 172 the slope is about 2.4 decades per GeV, not eq. (67)'s 1.0, so the "1.6 GeV" of the CONCLUSIONS node I entry is an overestimate by a factor of 2.3.
- Partly held: "a different input point" is not settled. 171.69 GeV is close to the plateau value 171.75 GeV that SMASH itself cites (§3.4.1). This may be a coincidence; it was not tested.

What it changes in the tree: I stays open, narrowed. SMASH's number is equivalent to y_t(M_t) 0.0040 lower (0.4 %) or M_t 0.69 GeV lower, not 1.6 GeV. The 2-loop EW plus 4-loop QCD differences in y_t matching are ~10^-3 each, so they could explain up to about half of it only if both had the right sign. The 4-loop omission has the wrong sign. A known matching-order difference does not explain it. The λ matching agrees (0.132). The remaining candidates are on SMASH's side: their 1-loop EW y_t correction ([152], sign or scheme, unread), the identity of the top mass used in the Fig. 9 scan, or a plotting/reading inconsistency (their own text also gives ~10^11 elsewhere).

For facts.toml: instability scale (Λ_I): status of SMASH's 6.5e12 is "same definition; equivalent to Δy_t(M_t) = −0.0040 or ΔM_t = −0.69 GeV in the engine; not reproduced by any y_t matching order (tree to 4-loop QCD); λ(m_h) agrees with SMASH's 0.132". Owner record: claim 50 of AVED (to be extended by its owner). The slope near SMASH inputs is ~2.4 decades/GeV, not 1.

For other repositories: AVED (owner of claim 50): replace "about 1.6 GeV of top mass" by 0.69 GeV / Δy_t −0.0040, with this file as the source. dessert (I2): the scenario "Λ_I shifted by 1.6 decades" corresponds to only 0.7 GeV of M_t, about 1σ of the current world average. It is a plausible input variation, not an exotic one.

Pull requests: none (by instruction: no repository changes; AVED is in use by another session). Not done, and why:
- SMASH's Appendix B and references [17], [152]–[154] were not read (the PDF did not decode and the HTML tail was truncated), so the exact 1-loop EW y_t formula and its sign are unchecked.
- The 2-loop EW terms of Buttazzo's y_t were not separated: the QCD series coefficients are from memory (pointers), and the net EW +0.0023 is inferred as the remainder.
- The 20-minute limit was reached.
