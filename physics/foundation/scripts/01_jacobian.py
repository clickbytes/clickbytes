"""Iteration 1: Jacobian of the SM RG map M_Pl <-> m_t (3 loops, g1,g2,g3,yt,lambda).
Prints singular values, condition number, the top-Yukawa quasi-fixed point and the dessert meter sensitivity.
Expected (2026-12-08): singular values 38.17 3.207 2.352 0.656 0.318; cond 120; d lam_UV/d yt = -1.13."""
import math, numpy as np
from _seed import load, x0, MU0, MPL
r = load(); xi = x0(r); xP = r.run(xi, MU0, MPL)
def jac(f, x, rel=1e-5):
    J = np.zeros((5, 5))
    for j in range(5):
        h = rel*max(abs(x[j]), 1e-3); e = np.zeros(5); e[j] = h
        J[:, j] = (f(x+e) - f(x-e))/(2*h)
    return J
Jd = jac(lambda u: r.run(u, MPL, MU0), xP); Ju = jac(lambda i: r.run(i, MU0, MPL), xi)
np.set_printoptions(precision=4, suppress=True)
print("lambda(M_Pl) =", round(xP[4], 5))
print("max |Jd Ju - I| =", np.abs(Jd@Ju - np.eye(5)).max())
s = np.linalg.svd(Jd, compute_uv=False); print("singular values (UV->IR):", s, " cond:", round(s[0]/s[-1], 1), " det:", round(np.linalg.det(Jd), 2))
print("J_down (rows IR, cols UV; x = g1^2,g2^2,g3^2,yt^2,lam):\n", Jd)
dl_dyt = Ju[4, 3]*2*math.sqrt(xi[3]); per_GeV = dl_dyt*math.sqrt(xi[3])/172.57
print(f"d lam(M_Pl)/d yt(m_t) = {dl_dyt:.3f};  ~{per_GeV:.4f} per GeV of M_t (yt ~ M_t);  sigma(M_t)=0.29 GeV -> {abs(per_GeV)*0.29:.4f}")
for yU in (0.2, 0.38, 0.6, 1.0, 2.0):
    u = xP.copy(); u[3] = yU**2; print(f"yt(M_Pl)={yU:4} -> yt(m_t)={math.sqrt(r.run(u, MPL, MU0)[3]):.4f}")
# Iteration 2: a dimension-6 operator c6|H|^6/M^2 shifts low-energy lambda by ~ c6 v^2/M^2
v = 246.22; print(f"dim-6 singular value ~ v^2/M_Pl^2 = {(v/MPL)**2:.2e}  -> condition number ~ {s[0]/((v/MPL)**2):.1e}")
