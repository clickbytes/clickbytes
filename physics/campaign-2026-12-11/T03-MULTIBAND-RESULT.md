# T03 — finite-spectrum periodicity obstruction (campaign 002)

2026-12-11. **Provisional mathematical extension candidate, not independently reviewed or released.** Frozen [protocol](T03-MULTIBAND-PROTOCOL.md) at a7e3d9dce50be3f3a0039c0d031bf7f51a3de08d before checks. Follows the [two-band proof candidate](T03-RESULT.md) and Time Matters [#45](https://github.com/clickbytes/time-matters/issues/45), [#16](https://github.com/clickbytes/time-matters/issues/16). No change to source theorem status or hypothesis; the T01 upstream test gate is not met.

## Statement

Let U(k,m) be finite-dimensional unitary for real k,m, periodic in k with period L>0 and real analytic in k along the whole real momentum line at each fixed m in an interval. Suppose a real eigenphase on an open angular sector approaching x=(k,m)=(0,0) has a convergent radial expansion

$$\omega(x)=\omega_*+\ell(x)+s\sqrt{x^TAx}+\sum_{d\ge2}h_d(x),\qquad s\in\{-1,1\},$$

where A is symmetric positive definite, ℓ is real linear, and h_d is homogeneous of degree d, with analytic angular coefficients and radial convergence locally sufficient for twice differentiating termwise (e.g. joint analytic angular/radial expansion on compact subsectors). The determinant of its Hessian cannot vanish identically on this sector. Nor on a regular connected real-analytic branch that continues to this sector. This conclusion concerns this eigenphase, not unrelated eigenphases of the same operator. A sufficient local source of the expansion is analytic U near an identity collision, an analytic Hermitian logarithm there, and a simple conical eigenvalue of the first-order homogeneous generator on the sector; isolate it by analytic perturbation after factoring out the radial coordinate.

## Proof candidate

1. A common rate law omega_m=F(omega_k) with continuously differentiable F implies zero Hessian determinant by differentiating in k,m, as in D1-074. The following argument assumes just zero determinant. Propagation from a different patch requires a regular connected analytic branch reaching the conical sector.
2. Write q=sqrt(x^T A x), Δ=det A. Hess q=A/q−(Ax)(Ax)^T/q³, has rank one, and its two-dimensional adjugate is Δ xx^T/q³. The linear tilt and constant do not affect the Hessian. Suppose h_d is the first nonzero homogeneous higher-order term. The lowest-degree contribution to det Hess omega is

$$s\,\operatorname{tr}(\operatorname{adj}(\operatorname{Hess}q)\operatorname{Hess}h_d)=s\,\Delta\,d(d-1)h_d/q^3.$$

Euler's homogeneous-function identity gives x^T Hess(h_d) x=d(d-1)h_d. This term has radial degree d−3. The quadratic perturbation determinant has degree 2d−4>d−3 for d≥2, and all later cross terms have higher degree. The convergent differentiable radial expansion makes this a lowest-degree contradiction on the sector: h_d must vanish. Therefore every higher term vanishes and the branch equals the tilted cone exactly there.
3. Pick a sufficiently small fixed real m≠0 with a nonempty open k interval inside the sector. Let phi(k)=omega_*+ℓ(k,m)+s q(k,m). Positive definiteness makes phi real analytic on the entire real k line. The characteristic polynomial det(exp(−i phi(k)) I−U(k,m)) is real analytic in k, vanishes on an interval and therefore vanishes for all real k. This continues the characteristic equation, not a particular eigenvector or physical branch through collisions.
4. By periodicity the spectrum at k0+nL is the same finite set for all integers n. Consequently exp(−i [phi(k0+(n+1)L)−phi(k0+nL)]) belongs to a finite set of ratios. With a=A11>0, the phase increments tend to L(ell_k+s sqrt(a)) as n tends to positive infinity. Moreover q''(k)=Δ m²/q³>0: increments of q over L strictly increase with k, so those of phi are strictly monotone (decreasing for s=−1). A convergent sequence in the finite set of ratios is eventually constant. Because real phase increments converge, they eventually lie in an interval of length less than 2π; constant exponentiated values would then imply equal real increments. Strict monotonicity contradicts this. No complex mass is used; no trace-specific two-band form is used.

The proof is conditional on the convergence/regularity hypotheses. It is not a classification of all finite-range walks.

## Controls actually executed

OPENBLAS_NUM_THREADS=1 python verify_multiband.py. Python 3.13.5, SymPy 1.14.0, NumPy 2.3.5. [Script](verify_multiband.py), [stdout](multiband-output.txt). Ten grouped checks passed. Exact adjugate identity with mixed term, four Euler contractions d=2…5, exact Taylor difference for cos(v k)cos(w m), leading determinant for the two branches of a periodic four-band direct-sum example (−0.25 and −4 along k=m with v=w=1 or 2), both signs of illustrative increment sequence, degenerate/continuum controls. The direct sum is a mathematical example, not a numerical simulation of an interacting four-band system. The finite Taylor and floating-point examples support premises; the all-degree Euler and finite-spectrum arguments supply the proposed general reasoning. Code blob fee9ad9b3911d20a114ab957519e66f5b0364d56; stdout blob 578d5a3e9b7f465b6db62031531c4b16bc64b17f.

## Prior art and limits

A limited source search identified [Entire solutions of the degenerate Monge–Ampère equation with a finite number of singularities](https://doi.org/10.1016/j.jde.2016.08.046) (2016; abstract only; global conical/cylindrical classification for analytic solutions under its own hypotheses). [Quantum Electrodynamics from Quantum Cellular Automata, and the Tension Between Symmetry, Locality, and Positive Energy](https://pmc.ncbi.nlm.nih.gov/articles/PMC12111358/) (section 3 excerpt) explicitly discusses recovery of Lorentz invariance at long wavelengths rather than exact finite-lattice invariance. Compare also [arXiv:2006.08927](https://arxiv.org/abs/2006.08927) (identified abstract; different higher-dimensional QCA obstruction). No claim that developability, conical rigidity, or exact lattice restrictions are new to mathematics or physics. Establish whether the specific conditional finite-spectrum argument is already known before any priority assertion.

Does not exclude nonsimple leading branches without verified expansions, nonanalytic radial dependence, infinite-dimensional spectra, nonperiodic momentum, degenerate cones, a branch disconnected from the conical sector, other clock prescriptions, or approximate common rates. It yields no positive numerical lower bound on Lorentz violation. D1-077 remains open. Independent review, scope comparison with D1-079/082/127, and the complete upstream test/build gate remain required before adoption.

## Decision and handoff

The conical-radial argument removes the scalar half-trace/two-band restriction, subject to the explicitly stronger eigenbranch hypothesis. It may be a useful general obstruction for finite-dimensional analytic quantum walks. Review the proof rather than increasing numerical samples. Next: determine whether the physically relevant D1-077 multiband families have the required conical branch and regularity, and construct an escape/control for excluded assumptions. Keep the candidate in review, not confirmed or released. No experiment on physical matter performed.
