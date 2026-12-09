# The vev and the starting scale in SMASH's y_t (round 7), run of 2026-12-09
Node: I (the unlocated −0.0023 of SMASH's −0.0035 in y_t(M_t), after exact four-loop QCD)

Prediction (written 13:51 CEST, before reading HK's vev relation again or computing; no repository commit by instruction; numbers are pointers):
- (b) The vev: SMASH's sentence "the Higgs VEV is determined from the Fermi constant using the one-loop electroweak matching relations of HK" most plausibly means a tadpole-free MS-bar v(μ) = (√2 G_F)^-½ (1 + Δ̂/2) with a one-loop Δ̂ of a few per mille, larger than V. If SMASH then sets y_t = √2 m_t(QCD)/v(μ) *and* adds HK's top δ_t^w, the vev correction is counted twice or not at all; I expect one reading to give a v 0.2 % to 0.5 % above V, i.e. Δy_t between −0.002 and −0.005, the right sign and size.
- (d) The scale: SMASH sets the QCD corrections "at the scale m_t"; running from M_Z with a one-loop-matched y_t at M_Z (no QCD log resummation) is worth of order 1 % in y_t(M_t), too large; a M_t vs m̄_t mix-up stays at −0.0030 (round 4).
- Overall: (b) is the more likely single source; neither is provable from the paper.

Readings (sources read as data):
- SMASH, arXiv 1610.01639, `D:\work\run\smash-yt\src\SMASHJCAP_re3vised.tex`:
  - tex 1245-1246: "The remaining couplings are determined by matching relations with the SM at the scale $f_A$. On the SM side, we impose $m_h=125.09$ GeV ... $m_t=173.34$ GeV ... or $m_t=172.38$ ... The gauge and Yukawa couplings are fixed using the latest Particle Data Group listings. In the determination of the top Yukawa from the top mass we include one-loop electroweak corrections [Hempfling:1994ar] as well as three-loop strong coupling corrections at the scale $m_t$ [Chetyrkin:1999qi, Melnikov:2000qh]."
  - tex 1247-1248: "The Higgs VEV is determined from the Fermi constant using the one-loop electroweak matching relations of reference [Hempfling:1994ar], while the Higgs quartic and quadratic couplings are determined by using the two-loop effective potential, requiring it to be minimised at the Higgs VEV [footnote: This is equivalent to setting the Higgs tadpole diagrams to zero], and demanding that one gets the correct pole Higgs mass from the self-energy. The latter is obtained from the second derivative of the effective potential supplemented by a one-loop finite momentum correction ... [Degrassi:2012ry]."
  - tex 1265: "Once the SM parameters are known, they are run with two-loop RG equations up to the scale $m_\rho$". tex 921 (caption of the Λ_I figure): "obtained using the tree-level potential, improved by two-loop RGEs". tex 912: α_s(m_Z) = 0.1185 ± 0.0006 (PDG 2014).
  - Where the running starts is not stated. "At the scale m_t" (tex 1246) is the only scale named for y_t; the vev is "minimised at the Higgs VEV" (tex 1248), i.e. a tadpole-free MS-bar v. Reading: the run starts at μ = m_t with y_t(m_t), λ(m_t), and v is the tadpole-free MS-bar vev from G_F.
- Hempfling and Kniehl, hep-ph/9408313, `D:\work\run\smash-yt\dl\hk\9408313.tex`: the G_F relation (tex 380-382, eq. defgmu) G_F = [1 + Π_WW(0)/M_W² − 2^{5/4} G_F^{1/2} T/M_H² + E]/(√2 v_0²); E (tex 392-393, Feynman gauge); δ_f (tex 441-443, eq. delf) = Re[Σ_V+Σ_S](m_f²) − Π_WW(0)/2M_W² − E/2 − (counterterm); Σ_V+Σ_S (tex 726-742), F (746-757), Π_WW(0) (775-784), T (789-798), Δ(m²) = Δ − ln(m²/μ²) (718); dtop (477-494). Read in full for these parts.

Result (numbers in `D:\work\run\smash-yt\r7\r7_output.txt` and `r7b_output.txt`, from `r7\r7.py` and `r7\r7b.py`; engine = dessert `matching.start` + `sm.beta`, three loops; inputs M_t 172.38, M_H 125.09, α_s(M_Z) 0.1185, M_W 80.385; MS-bar Δ → 0, Feynman gauge):
1. The vev HK's relation implies (r7_output 2-3, μ = M_t): Π_bos/M_W² −0.00450, Π_fer/M_W² −0.00934, E +0.02335, tadpole term +0.11736. The tadpole-free MS-bar vev, the one SMASH's minimum condition defines, is **v_tf(M_t) = 247.388 GeV (+0.475 % above V = 246.220)**. With tadpoles it is 261.374 GeV. That is close to the 262.0 GeV round 4 got from Buttazzo's m/√(2λ), which checks the transcription. At μ = M_Z (r7_output 4-5): v_tf = 248.908 GeV, v with tadpoles 243.248.
2. HK's full one-loop δ_t, from their appendix formulas (r7b_output 1-3): Σ_V+Σ_S +0.00595, −Π/2M_W² +0.00692, −E/2 −0.01167, so **δ_t(m_t) = +0.00119 (+0.12 %)**. It does not depend on m_b (4.78, 4.18, 1.0 GeV). This agrees with Buttazzo's one-loop EW remainder of +0.129 % (r4_output, "1-loop" line) to 0.01 %. The +1.48 % of round 4 (r7_output reproduces it: `hk` +0.01483) comes from HK's large-mass formula dtop + d_t (tex 477-494, 537-544). It is not HK's full result at M_H = 125: the formula was fit to m_t 175 ± 25 and the M_H range of 1994. **Round 4's open tension is resolved: HK and Buttazzo agree at one loop. HK's EW term, used in full, moves y_t by +0.0012, not +0.0137.**
3. y_t(M_t) under each reading (r7_output 7, 10-14; r7b_output 4-5). Engine 0.93150, needed 0.92800 (engine − 0.0035); exact four-loop −0.00119 leaves −0.0023 (r7_output 7).

   | Reading of SMASH tex 1246-1248 | y_t(M_t) | − engine | − needed | source |
   |---|---|---|---|---|
   | R0 tree × 3-loop QCD, v = V, no EW | 0.93048 | −0.00103 | +0.00247 | r7_output 10 |
   | R1 tree × (QCD + HK large-mass approx), v = V | 0.94516 | +0.01365 | +0.01715 | r7_output 11 |
   | R6 tree × (QCD + HK full δ_t), v = V (the consistent reading) | 0.93166 | +0.00016 | +0.00366 | r7b_output 5 |
   | R5 √2 M_t (QCD + Σ_t)/v_tf(M_t) (the same reading, split) | 0.93195 | +0.00044 | +0.00394 | r7b_output 4 |
   | **R2 √2 M_t × QCD / v_tf(M_t)** (EW only through the vev; top self-energy left out) | **0.92608** | **−0.00542** | **−0.00192** | r7_output 12 |
   | R3 √2 M_t (QCD + HK approx)/v_tf (vev counted twice) | 0.94069 | +0.00919 | +0.01269 | r7_output 13 |
   | R4 √2 M_t × QCD / v with tadpoles (261.4) | 0.87653 | −0.05497 | −0.05147 | r7_output 14 |
   | v needed with EW-free QCD y_t | v = 246.876 GeV | | | r7_output 22 |

   Only R2 has the right sign. It overshoots: −0.0054 against −0.0035. Interpolated in round 4's scan (r4_output 14-15: −0.0040 → 12.834, −0.0060 → 14.287), it gives log10 Λ ≈ 13.9, against SMASH's 12.6 (Fig. 5) and 12.81 (text). The consistent readings (R5, R6) reproduce the engine to +0.0002 to +0.0004.
4. The scale (r7_output 16-21):
   - y_t matched at M_Z with one-loop QCD (m̄_t(M_Z) = 171.99) and run up to M_t with the engine's three-loop β gives +0.0197 (v = V) or +0.0090 (v = v_tf(M_Z)): wrong sign, excluded.
   - The three-loop QCD series at μ = M_t but evaluated with α_s(M_Z) = 0.1185 instead of α_s(M_t) gives −0.0083: right sign, 2.4 times too large.
   - Round 4's M_t vs m̄_t mix-up (−0.0030, r4_output "(d)" row) is still the closest single scale reading.
   - The engine's run down gives α_s(M_Z) 0.11783 against the input 0.1185 (r7_output 16). That is the engine's g3 fit; I did not pursue it.
5. A further difference read in SMASH: the running is two-loop (tex 1265, 921). The engine at two loops gives 10.986 against 11.171 at three loops (r4_output 2-3), which lowers Λ: wrong direction.

Prediction held: partly.
- Held: (b) the tadpole-free MS-bar vev from HK's G_F relation is above V by a few per mille (+0.475 %, 247.39 GeV). A reading that puts the EW correction only into the vev gives the right sign, at −0.0054, just outside the predicted −0.002 to −0.005. The scale-from-M_Z reading is about 1 % and excluded, as predicted (but with sign +, not of unspecified sign).
- Failed: "(b) is the more likely single source" is not supported. R2 overshoots by 0.0019. R2 is also an inconsistent prescription: it omits the top self-energy, and the full HK δ_t is +0.12 %. And v_tf is gauge dependent: this is Feynman gauge, while SMASH's effective potential is presumably Landau gauge (not stated). Not foreseen: HK's full formula gives +0.12 %, not round 4's +1.48 %. So SMASH's stated prescription, done consistently, reproduces the engine (+0.0002) and cannot be the source of −0.0035.

What it changes in the tree: node I narrows.
- The stated ingredients (HK one-loop EW, three-loop QCD at m_t, G_F vev, two-loop running) give no −0.0035 when done consistently: +0.0002 in y_t, and two-loop running lowers Λ.
- The remaining −0.0023 (after four-loop) has three candidate readings, none confirmed: (i) the EW correction carried only by a tadpole-free vev (−0.0054, too much; gauge dependent); (ii) y_t set at m̄_t instead of M_t (−0.0030, round 4); (iii) α_s(M_Z) used in the M_t series (−0.0083, too much).
- Round 4's "HK as printed gives +1.5 %" is withdrawn: the full HK formula gives +0.12 %, the same as Buttazzo.
- Without SMASH's code the node cannot close by reading. The most economical remaining hypothesis is a numerical difference in SMASH's Λ_I or its figure, not a matching term.

For facts.toml: instability scale (Λ_I), SMASH entry, note: "HK one-loop EW δ_t(m_t) = +0.12 % from HK's full formula (hep-ph/9408313 tex 441-443, 726-798; Feynman gauge), equal to Buttazzo's +0.13 %; round 4's +1.5 % was HK's large-mass approximation and is withdrawn. SMASH's stated matching, done consistently, gives y_t = engine +0.0002. Remaining Δy_t ≈ −0.0023 after four-loop QCD not located; candidate readings: EW only via the tadpole-free vev 247.39 GeV (−0.0054), y_t at m̄_t (−0.0030), α_s(M_Z) in the M_t series (−0.0083)." Status: disputed. Owner record: claim 50 of AVED.

For other repositories: AVED (claim 50): replace "HK one-loop EW as printed gives +1.5 %" with "+0.12 % in full, as Buttazzo". dessert: nothing to change; this confirms the engine's one-loop EW against an independent source (HK).

Pull requests: none (by instruction). Not done, and why:
- The tadpole-free vev in Landau gauge (SMASH's effective potential) was not computed. HK give E only in Feynman gauge, so v_tf, and with it R2, carries an unquantified gauge dependence.
- Why HK's dtop + d_t approximation gives +1.48 % against their full +0.12 % at M_H = 125 was not traced. Their figures were not rendered, so their full curve was not read off.
- Λ_I for R2 is interpolated from round 4's scan, not rerun.
- Running from M_Z used the engine's three-loop β with gauge couplings run down from the engine's M_t start, not PDG values at M_Z.

