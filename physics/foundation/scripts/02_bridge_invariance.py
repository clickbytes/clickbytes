"""Iteration 2: one-loop RG drift L_beta B of candidate bridges, in units of 1/(16 pi^2), on the iter-134 profile.
d ln y_f / d ln mu = [T - c3 g3^2 - c2 g2^2 - c1 g1^2 + Yukawa-specific]/16pi^2, g1 in SU(5) normalisation.
A bridge can be part of a generator only if its drift vanishes (Zimmermann reduction)."""
import math
from _seed import load, x0, MU0, MPL
r = load(); xi = x0(r)
K = 16*math.pi**2
for mu in (MU0, 1e10, MPL):
    G1, G2, G3, Y, L = r.run(xi, MU0, mu) if mu != MU0 else xi
    b_tau = (-1.5*Y - 8*G3 + 2*G1)/K          # d ln(m_b/m_tau)
    gj = (-8*G3 + 2*G1)/K                     # d ln(m_s/m_mu)
    gst = 0.0                                 # d ln(m_d/m_s): same gauge charges; Yukawa terms O(y_s^2) ~ 1e-9
    koide = 0.0                               # lepton ratios: same charges; O(y_tau^2)/16pi^2 ~ 1e-6
    g12 = (41/10*G1**2 - (-19/6)*G2**2)/(8*math.pi**2)  # d(g1^2-g2^2)/d ln mu, one loop, b1=41/10, b2=-19/6
    print(f"mu={mu:9.3g}  b-tau {b_tau:+.4f}  GJ {gj:+.4f}  g1^2-g2^2 {g12:+.4f}  GST ~0  Koide ~0")
