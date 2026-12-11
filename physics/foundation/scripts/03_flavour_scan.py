"""Iteration 3: look-elsewhere scan of RG-invariant flavour bridges  mixing = (mass ratio)^p.
Inputs: FLAG (m_s/m_ud=27.23, m_u/m_d=0.465, m_c/m_s=11.768, m_b/m_c=4.577), PDG 2024 CKM and lepton masses,
NuFIT 6.0 normal ordering; m_c/m_t at m_t approximated as 0.62/162.5.
Expected: 630 candidates; 2 within 0.5% (GST R=0.998; m_c/m_t=|V_ub| R=0.999); 0.66 expected by chance."""
import itertools, math
ms_md = 27.23*(1+0.465)/2; mu_md = 0.465; mc_ms = 11.768; mb_mc = 4.577; mc_mt = 0.62/162.5
r = {"u/c": mu_md/ms_md/mc_ms, "c/t": mc_mt, "u/t": mu_md/ms_md/mc_ms*mc_mt,
     "d/s": 1/ms_md, "s/b": 1/(mc_ms*mb_mc), "d/b": 1/ms_md/(mc_ms*mb_mc),
     "e/mu": 0.51099895/105.6583755, "mu/tau": 105.6583755/1776.86, "e/tau": 0.51099895/1776.86}
lam, rb, eb = 0.22501, 0.1591, 0.3523
t = {"Vus": 0.2243, "Vcb": 0.0408, "Vub": 0.00382, "Vtd": 0.00860, "Vts": 0.0415,
     "Vub/Vcb": 0.00382/0.0408, "Vtd/Vts": lam*math.hypot(1-rb, eb),
     "s12": math.sqrt(0.307), "s13": math.sqrt(0.02195), "s23": math.sqrt(0.561)}
P = [1/4, 1/3, 1/2, 2/3, 1, 3/2, 2]
rows = sorted((abs(math.log(rv**p/tv)), rn, p, tn, rv**p/tv) for (rn, rv), (tn, tv), p in itertools.product(r.items(), t.items(), P))
N = len(rows); print("candidates:", N)
for eps in (0.005, 0.01, 0.02, 0.05): print(f"|R-1| < {eps:.1%}: {sum(x[0] < eps for x in rows)}")
for x in rows[:6]: print(f"  ({x[1]})^{x[2]:.3g} = {x[3]}   R = {x[4]:.4f}")
dens = sum(abs(math.log(x[4])) < 0.25 for x in rows)/N/0.5
lam_ch = N*dens*0.01; p2 = 1 - math.exp(-lam_ch)*(1 + lam_ch)
print(f"expected by chance within 0.5%: {lam_ch:.2f};  P(>=2) = {p2:.2f}")
print("known models: U(2) Vub/Vcb=sqrt(u/c) R =", round(math.sqrt(r['u/c'])/t['Vub/Vcb'], 3),
      "; Vtd/Vts=sqrt(d/s) R =", round(math.sqrt(r['d/s'])/t['Vtd/Vts'], 3),
      "; Fritzsch Vcb >=", round(abs(math.sqrt(r['s/b']) - math.sqrt(r['c/t']))/t['Vcb'], 2))
