# The term worth −0.0035 in SMASH's y_t (round 4), run of 2026-12-09
Node: I (next study 1: the term in SMASH's top-Yukawa matching)

Prediction (written here at 13:32 CEST, before reading Hempfling and Kniehl or Buttazzo et al.'s breakdown and before any computation; no repository commit by instruction):
- (a) Tadpoles: excluded as the source. Hempfling and Kniehl relate the pole mass to the MS-bar Yukawa coupling with v from G_F, which is the gauge-independent, tadpole-including definition; Buttazzo et al.'s y_t is the same quantity. Dropping or adding tadpoles moves y_t by several percent (the tadpole part of m_t(MS-bar) is of order +10 GeV), ten times too large.
- (b) v: same reason. With v = (√2 G_F)^(-1/2) = 246.22 GeV in both and the one-loop EW correction expressed through G_F in both, (b) is not a separate effect; using an MS-bar v(M_t) with a tree-level relation instead would move y_t by about 0.2 % to 1 %, wrong size or sign is open.
- (c) QCD order: −0.0012 (three against four loops) has the sign that raises SMASH's y_t, so it widens, not explains (already found in round 2).
- (d) The scale: the most likely single term. If SMASH sets y_t at μ = m_t meaning the MS-bar m_t(m_t) ≈ 163 GeV (or evaluates its α_s and the series there) and then runs from there, y_t at M_t comes out lower by about β_yt × ln(172.4/163) ≈ −0.048 × 0.056 ≈ −0.003.
- Second candidate: the two-loop EW terms O(α α_s) and O(α²) present in Buttazzo et al. and absent in SMASH. I expect them to be of order −0.001 to −0.002 in y_t, i.e. their omission raises SMASH's y_t, wrong sign.
- Overall: (d) or a residual scale/α_s-scheme choice, not the tadpoles or v.

Readings (reading levels):
- Buttazzo et al. 1307.3536: full TeX source (`arxiv.org/e-print/1307.3536`, unpacked to `D:\work\run\smash-yt\dl\buttazzo\artv2.tex`), read §2.3 (tex 972-1066), table of LO/NLO/NNLO values (tex 1129-1136) and the y_t fit (tex 1190-1196). Their y_t is the MS-bar Lagrangian parameter, y_t = 2(G_μ/√2)^½ M_t + y^(1) + y^(2), with V = (√2 G_μ)^-½ = 246.21971 GeV; the tadpoles are cancelled by the vev counterterm, and the text says a gauge-independent MS-bar *mass* would need tadpoles "(Hempfling:1994ar)" and would carry a very large EW correction, while the Yukawa coupling "does not suffer of these problems" (tex 1033-1047). Table (μ = M_t, M_t = 173.34): y_t LO 0.99561, NLO 0.95113, NNLO 0.94018; eq. fit 0.93690 includes **three**-loop QCD; "would shift to 0.93446 if the estimated 4-loop QCD correction were added" (tex 1196). The two-loop pieces are printed (tex 1056-1066): pure EW, mixed QCD-EW, pure QCD.
- Hempfling and Kniehl hep-ph/9408313: full TeX text (`D:\work\run\smash-yt\dl\hk\9408313.tex`): abstract, §1, §2 (tadpoles, eqs. defymsbar, defmtpole, defmtms, defgmu, delf, dtop, appr and its Table), §3 numerics, §4 conclusions. Figures (embedded PostScript, no text labels) were not rendered. The relation is h̄_f(μ) = 2^¾ G_F^½ m_f [1 + δ_f(μ)] (pole mass to MS-bar Yukawa, v from G_F); "the tadpole contributions have cancelled" in δ_f, which is "finite and gauge independent" (tex 446). Tadpoles enter only their gauge-independent MS-bar *mass* m̄_f(μ) (eq. defmtms), not the Yukawa coupling. So HK and Buttazzo define the same quantity at one loop. HK give δ_t^w + δ^QED(m_t) as eq. (dtop) plus d_t = a + b ln(M_H/300) + c ln(m_t/175), (a, b, c) = (6.90, 1.73, −5.82) × 10^-3; their inputs were m_t = 175 ± 25 GeV, M_W = 80.24.

Result (all numbers in `D:\work\run\smash-yt\r4\r4_output.txt`, from `r4\r4.py`; engine = dessert `matching.start` + `sm.beta`, three loops, as in rounds 2-3):
1. Buttazzo's y_t, split by term at their central point (M_t 173.34, α_s(M_t) 0.10830): tree 0.99561; one-loop QCD −0.04576, one-loop EW **+0.00128** (+0.13 %, the remainder of NLO−LO); two-loop pure EW +0.00026, mixed QCD-EW −0.00041, pure QCD −0.01080 (sum −0.01095, equal to the table's NNLO−NLO); three-loop QCD −0.00328; four-loop QCD (Kataev estimate) −0.00244. Round two's QCD coefficients (pointers) reproduce Buttazzo's two- and three-loop QCD pieces to 10^-5, so they are now checked.
2. The engine uses eq. 57 = **three**-loop QCD, the same order SMASH states. Round two's assumption that the engine has four loops was wrong.
3. Candidates at M_t = 172.38 (engine y_t 0.93150, λ = 0 at 10^11.171; SMASH Fig. 5 10^12.6, text 10^12.81):

   | Candidate | Δy_t(M_t) | log10 Λ |
   |---|---|---|
   | needed (round 3, Fig. 5 offset) | −0.0035 | ~12.6 |
   | (a) tadpoles: tadpole-including MS-bar m_t over V (via Buttazzo's MS-bar v = m/√(2λ) = 262.0 GeV) | ±0.056 to 0.060 | off scale |
   | (a') drop the one-loop EW term altogether (Buttazzo's +0.13 %) | −0.0012 | (round 2: QCD-only 3-loop 11.52) |
   | (b) v = tree MS-bar v(M_t) = 262.0 GeV in place of 246.22 | −0.056 | off scale |
   | (b') v = 247.15 GeV (what −0.0035 needs: v 0.93 GeV, 0.38 % above V) | −0.0035 | 12.57 |
   | (c) three → two-loop QCD | +0.0033 | 10.28 |
   | (c) three → four-loop QCD (Buttazzo's printed estimate) | −0.0024 | 12.07 |
   | (d) y_t(M_t) value used as the coupling at μ = m̄_t(m̄_t) = 162.0 GeV (1-loop β_yt −0.048) | −0.0030 | 12.31 |
   | (d) the reverse | +0.0030 | 10.35 |
   | (e) drop Buttazzo's two-loop EW (pure + mixed) | +0.00015 | 11.12 |
   | SMASH as stated, literal: tree × (3-loop QCD + HK δ_t^w+QED) | **+0.0137** | 8.51 |

4. Hempfling-Kniehl's one-loop EW term, evaluated from their own formula (dtop + d_t) at m_t 172.38, M_H 125.09: δ_t^w + δ^QED = **+1.48 %** (+0.0094 leading, +0.0055 from d_t); at Buttazzo's point +1.49 %. Buttazzo's full one-loop EW is +0.13 %. The two disagree by 1.35 % (0.0134 in y_t), with HK larger. If SMASH used HK's term literally, its y_t would be 0.0137 *above* the engine and Λ_I would be 10^8.5, not 10^12.6. So the HK term, as printed, cannot be the source of the −0.0035; it goes the wrong way by four times the size. Either SMASH did not use HK's number as printed, or my evaluation of HK's approximation differs from their full result (figures not rendered; the HK conclusions say the EW threshold corrections are "below 1 % in the low-M_H region", which sits uneasily with +1.5 % at M_H = 125 for the top and is not resolved here).
5. Single terms of the right sign and size: (b') a vev 0.4 % above G_F's (247.15 GeV) gives exactly −0.0035; (d) a scale mix-up between M_t and m̄_t gives −0.0030 (10^12.31); four-loop QCD gives −0.0024 (10^12.07); no candidate is identified as SMASH's actual choice, since SMASH's code and its numerical y_t are not published (rounds 2-3).

Prediction held: partly.
- Held: (a) tadpoles are excluded: HK and Buttazzo both define a tadpole-free (cancelled) Yukawa coupling with v from G_F, and a tadpole mix-up is worth ~6 %, 16 times too much. (b) as a choice between tree-level v and tadpole-including MS-bar v is excluded for the same reason. (d) a μ = M_t vs m̄_t mix-up is the right sign and size (−0.0030, 10^12.31).
- Failed: (c): the engine has three-loop QCD, like SMASH, so the order is not a difference; and four-loop QCD would move the engine *toward* SMASH (−0.0024, 10^12.07), not away. The two-loop EW terms are −0.00015 net, not −0.001 to −0.002. Not foreseen: HK's printed one-loop EW correction for the top is +1.5 %, ten times Buttazzo's +0.13 %, and of the sign that would make SMASH's Λ_I much *lower*.

What it changes in the tree: I stays explained in kind, still not in detail. The stated ingredients of SMASH's matching (HK one-loop EW, three-loop QCD, G_F vev) do not produce the offset: taken literally they give y_t +0.0137 (10^8.5), and the one-loop EW term is the one that disagrees with Buttazzo, by +1.35 %. The constant −0.0035 is reproduced by a vev 0.4 % above V (247.15 GeV), by setting y_t at m̄_t instead of M_t (−0.0030), or by four-loop QCD (−0.0024); which one SMASH did cannot be decided from the paper. The lab's next-study line "the offset is in SMASH's top-Yukawa matching (one-loop electroweak, Hempfling and Kniehl)" should drop "one-loop electroweak, Hempfling and Kniehl" as the located term.

For facts.toml: instability scale (Λ_I), SMASH entry: "offset Δy_t ≈ −0.0035 not located; candidates of the right size: v 0.4 % above (√2 G_F)^-½, y_t set at m̄_t instead of M_t (−0.0030), four-loop QCD (−0.0024); excluded: tadpoles (≈6 %), two-loop EW (−0.00015), QCD order (both three-loop); HK one-loop EW as printed gives +1.5 % vs Buttazzo +0.13 %". Also: the engine's y_t (Buttazzo eq. 57) is three-loop QCD; with Buttazzo's four-loop estimate (0.93446 at 173.34) the engine's Λ_I at 172.38 is 10^12.07, not 10^11.17. Owner record: claim 50 of AVED.

For other repositories: dessert (engine owner): `matching.yt` is three-loop QCD (docstring says so); the four-loop alternative (Buttazzo tex 1196, −0.00244) moves Λ_I up by 0.9 decade and should be named as a theory variation next to DYT_TH = 0.00050, which is five times smaller than that shift. AVED (claim 50): round two's "the 4-loop omission has the wrong sign" is withdrawn: the engine has no 4-loop term.

Pull requests: none (by instruction). Not done, and why:
- HK's figures (PostScript, no labels) were not rendered (no Ghostscript), so the +1.48 % from their approximation formula is not checked against their full curve; the tension with their "below 1 %" sentence is open.
- Buttazzo's one-loop EW is taken as the remainder NLO − LO − (one-loop QCD), not from their appendix formula.
- The MS-bar (effective-potential minimum) vev v(M_t), which candidate (b') would need to be 247.15 GeV, was not computed.
