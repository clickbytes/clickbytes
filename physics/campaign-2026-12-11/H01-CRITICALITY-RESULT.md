# H01 — criticality definition and identifiability preflight

2026-12-11. **Lab-side mathematical audit and controls, not a new scalar theory or upstream claim.** [Frozen protocol](CAMPAIGN-003-PROTOCOL.md), prior [alignment](../ALIGNMENT.md) and [queue](../QUEUE.md). H01 is not closed; numerical RG/matching and empirical predictions remain in their owners.

## Exact source context and non-duplication

- [SEED FOUNDATION](https://github.com/clickbytes/SEED/blob/69425004d1baec92c87928e0598b3451e6bcff36/docs/foundation.md): F1/F2 at fixed endpoint, tangency, V2, explicit convention dependence of the endpoint. Sealed rows use their recorded definitions. Do not change them.
- [DESSERT charter](https://github.com/clickbytes/dessert/blob/531ad8e064572b3763bff2b9efa262b9f31e762a/CHARTER.md): threshold-transfer meter conditional on fixed-endpoint F1 and a matched SM reference, not a direct observation of new physics.
- [AVED H-001 v1](https://github.com/clickbytes/AVED/blob/d17643a4955079bcaeb43b0497193840912726e8/HYPOTHESIS.md): one tangency, V3 conjecture; [T-0022](https://github.com/clickbytes/AVED/blob/d17643a4955079bcaeb43b0497193840912726e8/tasks/T-0022.md) records work on the 2/L exponent. Crucially, after freezing the lab protocol we read the existing [C-0058 proof](https://github.com/clickbytes/AVED/blob/d17643a4955079bcaeb43b0497193840912726e8/proofs/C-0058.md), [claim](https://github.com/clickbytes/AVED/blob/d17643a4955079bcaeb43b0497193840912726e8/claims/C-0058.md) and [tests](https://github.com/clickbytes/AVED/blob/d17643a4955079bcaeb43b0497193840912726e8/tests/test_v13_v3.py). They already restrict exponent 2 to a nondegenerate minimum and fixed face and explicitly discuss quartic zeros and higher-order corrections. The examples below do not refute C-0058 as stated with its assumptions. They are additional concrete matrix and identifiability controls for the broader V3 conjecture; no novelty priority asserted. T-0022's physical triplet test remains open; no new RG solver available or run. Do not rerun or close its completed items a/b.

## 1. Two equations do not automatically eliminate two physical parameters

Let t=ln(mu/mu_ref) and p be model parameters. At a fixed endpoint t0, lambda(t0,p)=0 and partial_t lambda(t0,p)=0 can impose two independent constraints, if their Jacobian in p has rank two. If the critical scale t* is unknown and interior, suppose partial_tt lambda>0, smoothness and an isolated stationary branch. The implicit function theorem solves partial_t lambda(t*,p)=0 for t*=t*(p). The remaining condition is the single scalar envelope M(p)=lambda(t*(p),p)=0. Its gradient is partial_p lambda at t*, since partial_t lambda=0. If this gradient is nonzero, the local physical parameter locus has codimension one, not two. A singular envelope may have different codimension. This is a standard implicit-function argument consistent with SEED's known distinction. Test lambda=(t-p)^2+q: at fixed t=0 the constraint pair has Jacobian determinant 2 in (p,q); the free critical scale gives only q=0. No claim that all FOUNDATION rows have either rank.

## 2. A V3 matrix criterion for nondegenerate tangency

Let f(t,a)=a^T Lambda(t)a on the normalized squared-field simplex. On an interior minimizing branch use independent simplex coordinates y, stationarity f_y=0 and positive definite tangent Hessian H_yy. Differentiating stationarity gives y*'=-H_yy^(-1) f_yt. The envelope M(t)=f(t,y*(t)) obeys M'=f_t and
$$
M''=f_{tt}-f_{ty}H_{yy}^{-1}f_{yt}.
$$
The second term is nonnegative. Angular minimization can erase positive fixed-direction scale curvature. This Schur complement, restricted to the active tangent space and a regular fixed face, gives an actionable check for AVED before applying the existing C-0058 nondegeneracy premise. At a degenerate angular Hessian or face transition, use constrained minimization, not this inverse formula.

Explicit smooth two-field matrix control on t in [-1,1], a=(x,1-x):
$$
q(t)=1/2+t/5,\quad w(t)=(1-q,-q)^T,\quad
\Lambda_n=ww^T+t^n {\bf1}{\bf1}^T,\quad n=2,4.
$$
Then f_n=(x-q)^2+t^n, minimizing x*=q stays between .3 and .7, and both M_n=t^n have one zero at t=0. The quartic-matrix family is positive semidefinite throughout the declared interval. Fixed-direction f_tt at (0,1/2) is 52/25 for n=2 and 2/25 for n=4. After minimizing, M''=2 and 0, respectively. Their logarithmic tilts are 2/t and 4/t. Thus V3 and positive fixed-direction curvature alone do not ensure exponent 2; C-0058's explicit envelope nondegeneracy assumption is essential. The n=4 matrix is an abstract smooth running quartic, NOT shown to satisfy beta functions, particle spectrum, stability outside the interval, HHSI or a physically admissible resident. Do not use it as an exclusion of SMASH or physical V3.

## 3. Local coefficients do not fix a whole inflationary trajectory

For t≠0, f=t² exp(-c0 t+d t²) has the same zero, order and local constant c0 for every d, but d ln f/dt=2/t-c0+2dt. For illustration d=.001 adds .002,.006,.010 at t=1,3,5. This demonstrates dependence on higher-order shape, consistent with the C-0058 part (iii) restriction and C-0057. It is not a calculation of n_s or r. For a finite inflationary interval one needs a bound on the omitted log-derivative terms, the canonical field metric, multi-field trajectory, prescription and matching. If merely C³ regularity is assumed in the Taylor proof, the next log-derivative remainder generally is o(1), not necessarily O(t); smoothness sufficient for the fourth-order remainder resolves this minor regularity wording issue. Do not claim a failure of the existing smooth-beta-function model.

## 4. Representation changes and physical criticality

For a smooth invertible finite coordinate change in coupling space, lambda' = lambda + eps g^4 and g'=g, the beta-vector transforms by the chain rule, beta_lambda'=beta_lambda+4 eps g³ beta_g. At lambda=beta_lambda=0 the new coordinates need not vanish. A physical boundary specified in one scheme must be transported, not reset to the same numerical coordinates in another scheme. This is a standard coordinate-covariance control, not a new calculation of gauge or scheme uncertainty. A full fixed point beta=0 is different from one beta component vanishing.

In the known effective-potential literature, Nielsen identities preserve stationary values under admissible gauge changes when computed consistently. See Di Luzio & Mihaila, [JHEP 06 (2014) 079](https://doi.org/10.1007/JHEP06%282014%29079), abstract; [Consistent Use of the Standard Model Effective Potential](https://doi.org/10.1103/PhysRevLett.113.241801), abstract; [Gauge-independent scales related to the standard model vacuum instability](https://doi.org/10.1103/PhysRevD.95.056004), section II excerpt. The background field coordinate where a potential becomes negative can be gauge dependent; it is not automatically the same as the running MS-bar coupling's zero scale. No gauge-dependence calculation of the existing DESSERT meter has been done here. Objectivity should keep gauge, units, renormalization scheme, field coordinate and physical observable distinct.

## 5. Handoff and next work

The [executed script](verify_campaign003.py) and [actual stdout](campaign003-output.json) contain 27 passed assertions across both tracks, 14 for criticality. Python 3.13.5, NumPy 2.3.5, SymPy 1.14.0, deterministic. Run from this directory: OPENBLAS_NUM_THREADS=1 python verify_campaign003.py. Code Git blob b52c2c632ff293eecc5f0b305be933b824bb5f0c; stdout c3640f8b6f7abe51a4c087df64491494f89d94c8. No empirical inference or full upstream suite. The three-way alignment needs a common definition ledger that records scheme, endpoint, free variables, and rank of the independent constraints, then matches inputs/thresholds. For AVED T-0022 c use the real beta functions of a specified physical resident, compute the active-face envelope curvature with uncertainty, and compare the entire relevant inflationary range against the local approximation. Do not alter the seal or force exponent 2. For PRISM use the rank/Schur-complement checks as a structural benchmark, not another independent confirmation of physical criticality.

H01 remains preparation; H02/H03/H05 require actual matching and independently reviewed physical solver work. No new release or status promotion.