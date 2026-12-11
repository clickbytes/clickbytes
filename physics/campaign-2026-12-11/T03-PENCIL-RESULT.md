# T03 — characteristic rigidity and Hermitian-pencil obstruction

2026-12-11. **Candidate, unreviewed**, not an upstream claim or release. [Campaign 003 protocol](CAMPAIGN-003-PROTOCOL.md) frozen in 43b0be7c8d7cd44ce075a921cf792cdc3bb6095b. This strengthens the [conical-radial candidate](T03-MULTIBAND-RESULT.md) by replacing its convergent radial expansion with explicit scaled derivative limits, and its quadratic cone with a nonaffine homogeneous leading eigenvalue of a finite Hermitian pencil. T01 upstream gate remains outstanding.

## Lemma 1: smooth characteristic rigidity on a wedge

Let omega be C² on k=mt, 0<m<m0, t in an open interval I. Suppose locally uniformly in t,
$$
\omega(mt,m)=\omega_0+m e(t)+o(m),\quad
\omega_k(mt,m)\to e'(t),\quad
m\omega_{kk}(mt,m)\to e''(t),
$$
with e C² and e'' nonzero at some t in I. Suppose det Hess omega vanishes on the wedge. Then on a smaller open wedge approaching the origin, omega equals omega0+m e(k/m) exactly. No analytic continuation in m is needed. The assumptions are limits of the phase and its derivatives, not a result of a small-energy fit.

Proof: choose a compact t interval with e'' bounded away from zero and constant sign. By the uniform derivative limits, v=omega_k is strictly monotone in t for each sufficiently small positive m, and its image contains one fixed open interval J of velocities in the interior of e'(I). Invert to k=k(v,m), a C¹ function on J times (0,m1), with k/m converging to the inverse t0(v) of e'. R=omega_m then satisfies
$$
\left.\partial_m R\right|_v=\omega_{mm}-\omega_{mk}^2/\omega_{kk}=0.
$$
Thus R=F(v) on the rectangle for a C¹ function F. At fixed v,
$$
\partial_m k=-v_m/v_k=-R_k/v_k=-F'(v).
$$
Hence k(v,m) is affine in m; since k lies in the wedge, k→0 as m→0, its intercept is zero. Its slope is t0(v) by the limit of k/m. Thus exactly v=e'(k/m) there. Integrating in k on the smaller wedge gives omega=m e(k/m)+C(m). Direct differentiation gives
$$
\det\operatorname{Hess}\omega=\frac{e''(k/m)}{m}C''(m).
$$
It follows C''=0. The phase limit implies C=omega0+o(m), so the affine C equals omega0. This proves the lemma on the smaller wedge. A common differentiable rate law implies the Hessian condition by D1-074. The lemma does not claim regularity at the collision or that a branch elsewhere reaches the wedge.

## Lemma 2: finite periodic spectrum cannot contain a nonaffine pencil eigenbranch

Let U(k,m) be finite-dimensional unitary for real inputs, periodic in k with period L>0, real analytic in k along the whole real axis at fixed m. Suppose the e(t) in Lemma 1 is a nonaffine real-analytic eigenvalue branch of t A+B on the chosen interval, where A,B are finite Hermitian matrices. By the one-parameter Rellich theorem such a branch can be analytically continued along the real t axis, with analytic labels through crossings. Choose a fixed small real m>0. The reference phase phi(k)=omega0+m e(k/m) is globally real analytic. By Lemma 1 it is an eigenphase of U on an open k interval. The analytic function det(exp(-i phi(k)) I-U(k,m)) therefore vanishes for all real k. The characteristic equation, not an eigenvector of U, is continued.

For large positive k, the eigenvalues of k A+m B are k times the analytic eigenvalues of A+(m/k)B near 1/k=0. Rellich again gives convergent expansions; the fixed analytic branch must agree with one of these analytic labels for large k (finite labels, analytic identity). Therefore
$$
\phi(k)=a k+b+g(1/k),\qquad g(0)=0
$$
with g analytic at zero (omega0 included in b). If e is nonaffine, g is not identically zero, by real-analytic uniqueness on the reference branch.

At k_n=k0+nL, all U spectra are the same finite set. The ratios exp(-i[phi(k_n+L)-phi(k_n)]) therefore belong to one finite set. The phase increments converge to aL, so the ratios are eventually constant; real increments must eventually equal aL, since they converge to aL and are eventually within a shorter-than-2pi interval. Put z_n=1/k_n. Then the analytic function
$$
g(z/(1+Lz))-g(z)
$$
vanishes on all sufficiently large n, which accumulate at z=0. If the first nonzero coefficient of g is g_j z^j (j>=1), its difference has leading term -jL g_j z^(j+1), impossible for an identically zero function. Thus e must be affine, contradicting nonaffinity. Unlike the preceding conical proof, strict monotonicity of increments is not needed for this general pencil argument.

**Scope:** only a branch reaching the regular nonaffine leading sector with the specified scaled derivative limits, finite spectrum and global real-analytic k dependence. No exclusion for all smooth or finite-range walks, arbitrary dispersion, infinite spectrum, disconnected branches, or approximate clock agreement. D1-077 remains open.

## Corollary (known matrix result used, not a novelty claim)

If every leading eigenbranch of a common Hermitian pencil is covered by the assumptions whenever nonaffine, exact common rate on all those sectors would require all its eigenvalues to be affine functions of the pencil coordinates. In this case the pencil has property L, and the classical Motzkin–Taussky theorem for Hermitian matrices implies AB=BA. Conversely commuting matrices have affine leading eigenvalues; this does not by itself ensure a common nonconstant physical rate law. This conditional application is not a classification of microscopic interactions.

## Controls

[Code](verify_campaign003.py) and [stdout JSON](campaign003-output.json) contain 27 passed checks for both tracks, 13 pertaining to the time track. Three-band example A=diag(-1,0,2), B=[[0,1,0],[1,0,2],[0,2,0]] has characteristic polynomial y³-t y²-(2t²+5)y-2t. Largest branch at t→+infinity has 2t+2/t+O(t^-2), consistent with second-order nondegenerate perturbation theory and exact coefficient check. The sampled increments at k0=.23, L=2pi, m=1 run from 10.908473775 to 12.565443730, toward 4pi=12.566370614. This is a deterministic check, not an interacting lattice simulation or proof of the general lemma.

Escape controls: scalar U=exp[-i(k+m)], L=2pi, gives omega=k+m and R=1, with no nonaffine leading sector. Also choose a smooth periodic scalar q(k) equal to k² for |k|≤.5 in the principal cell, smoothly switched to constant 1 for |k|≥1. For m>0 the finite unitary exp[-i sqrt(m²+q(k))] matches the exact relativistic phase locally, but is not globally real analytic in k and is not asserted finite-range. Its local common rate is sqrt(1-v²). The checks verify values of the smooth escape; the construction specifies the exact cutoff property.

## Prior art and review

Rellich's theorem is classical; see [Perturbation Theory for Eigenvalues and Curves Inside the Numerical Range](https://link.springer.com/article/10.1007/s00365-026-09765-4), theorem 4, excerpt; [What Do You Mean by “Nonlinear Eigenvalue Problems”?](https://www.mdpi.com/2075-1680/7/2/39), theorem 6. The Motzkin–Taussky theorem is stated in Kopáček, *On pairs of matrices with property L* (1967), https://www.dml.cz/handle/10338.dmlcz/105126 (search extract). Developable surface classification and conical singularities are established: https://doi.org/10.1016/j.jde.2016.08.046 (abstract). No full novelty search, referee or upstream test/build run. Review uniform inversion, C² regularity, the reference branch continuation and property-L scope independently. Do not mark the earlier T03 or D1-077 complete.