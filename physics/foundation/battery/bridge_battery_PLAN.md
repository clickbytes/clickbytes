# Bridge battery for SEED, pilot (sealed before any computation), 2026-12-08

Question: which known relations between Standard Model parameters ("bridges") hold at a scale fixed in
advance, how often random relations of the same form do as well, and which bridges survive the running
(THEORY-OF-OBJECTIVITY change 5: a relation that moves with the scale is not objective).

Running: SEED experiments/2026-12-07-iter134/rge134.py, three loops for g1 (SU(5) norm.), g2, g3, y_t, lambda,
from mu0 = 173.34 GeV with the inputs of 1307.3536 used in crit134.py. Light fermions: one loop above mu0
(gamma terms with T = 3 y_t^2; the bottom gets 3/2 y_t^2), two-loop QCD and one-loop QED below mu0 from the
PDG 2024 values in SEED data/pdg-2024/values.md. |V_us| = 0.2243 (recalled, not read; flagged).

Bridges (each R = 1 if the bridge holds):
 G12 g1/g2; G23 g2/g3; G13 g1/g3; PR (y_t^2/g3^2)/(2/9) (Pendleton-Ross);
 BT m_b/m_tau; GJ1 m_mu/(3 m_s); GJ2 3 m_e/m_d; GST sqrt(m_d/m_s)/|V_us|;
 GEOd m_s^2/(m_d m_b); GEOu m_c^2/(m_u m_t); KOl, KOd, KOu Koide Q/(2/3) for leptons, down and up quarks.
Scales fixed in advance: mu0 (173.34 GeV); mu12 (where g1 = g2, found from the running); M_Pl = 1.22e19 GeV.
Statistic: d = |ln R| at each scale. Also d_any = min over mu in [mu0, M_Pl] (look-elsewhere demonstration).
Controls: 20000 random relations per family, same form: c * prod q_i^p_i over the family's pool
(couplings {g1,g2,g3,y_t}; masses {u,d,s,c,b,t,e,mu,tau}), as many factors as the bridge (2 or 3),
p in {+-1/2, +-1, +-2}, c from {1,2,3,4,1/2,1/3,1/4,2/3,3/2,3/4,4/3,3/8,8/3,2/9,9/2}; Koide controls: all
84 mass triples. p-value = share of controls with d <= observed d at the same scale. Seed 20261208.
Multiplicity: Benjamini-Hochberg at q = 0.05 over the 39 tests at fixed scales; the 13 'anywhere' tests reported apart.
Invariance (change 5): s = d ln R / d ln mu at mu0 and at mu12.
What would count: a bridge that passes BH at a fixed scale AND has |s| below the median |s| of its controls.
Known caveat written now: these bridges were chosen by physicists because they roughly fit, so p-values are optimistic.
