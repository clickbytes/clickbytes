# Candidate analytic no-go theorem for universal clock rates in periodic two-band models

**Date:** 2026-12-11. **Status:** candidate extension of an existing Time Matters theorem, not an accepted upstream claim, independently refereed proof or claim of priority. This note records the argument for review; it does not close D1-077.

## 1. Origin and scope

The existing [D1-127 proof](https://github.com/clickbytes/time-matters/blob/d5a13735bbb0a6959e480645c4eba931214e0908/proofs/D1-127.md) excludes a continuous family of mass-linear two-split-step quantum walks, including simplex boundaries. Its final analytic obstruction uses periodicity, rest normalization and a simple complex branch point. The observation here is that the obstruction can be stated independently of the explicit coin product.

Prerequisites are [D1-074](https://github.com/clickbytes/time-matters/blob/d5a13735bbb0a6959e480645c4eba931214e0908/proofs/D1-074.md) (developability of dispersion for a common rate) and [D1-082](https://github.com/clickbytes/time-matters/blob/d5a13735bbb0a6959e480645c4eba931214e0908/proofs/D1-082.md) (branch-point obstruction). The proof below explicitly includes the analytic continuation in the mass parameter rather than silently extending a local real branch.

## 2. Candidate theorem

Let $u:\mathbb C^2\to\mathbb C$ be jointly entire, real on real inputs. Suppose:

1. $u(k+2\pi,m)=u(k,m)$.
2. $u(0,m)=\cos m$.
3. At the origin, for a real constant $v_0>0$,

$$
u(k,m)=1-\frac{v_0^2k^2+m^2}{2}+O((|k|+|m|)^3).
$$

Consider a smooth real eigenphase branch $\cos\omega=u$ on a nonempty two-dimensional real open patch where $|u|<1$. Define group velocity $v=\omega_k$ and normalized carried-process rate $R=\omega_m$.

**Claim:** no such patch admits $R=F(v)$ with a single continuously differentiable function $F$. More strongly, the Hessian determinant of $\omega$ cannot vanish identically on that patch.

The phase parameter $m$ is a dimensionless rest eigenphase, not an arbitrary physical mass coordinate. The interpretation of $\omega_m$ as a clock rate assumes internal energy enters through that parameter. A period other than $2\pi$ can be treated by rescaling $k$; no specific number of walk steps is required.

## 3. Derivation

### Lemma A — common rate implies developability

If $\omega_m=F(\omega_k)$, then

$$
\omega_{km}=F'(\omega_k)\omega_{kk},\qquad
\omega_{mm}=F'(\omega_k)\omega_{km}.
$$

Thus

$$
H_\omega=\omega_{kk}\omega_{mm}-\omega_{km}^2=0.
$$

This is a necessary condition, not a derivation of the Lorentz law.

### Lemma B — analytic continuation of the numerator

Set

$$
H_u=u_{kk}u_{mm}-u_{km}^2,\quad
Q=u_{kk}u_m^2-2u_{km}u_ku_m+u_{mm}u_k^2.
$$

On a regular branch, differentiating $\cos\omega=u$ gives

$$
N=(1-u^2)H_u+uQ=(1-u^2)^2H_\omega.
$$

The numerator $N$ is entire. If $H_\omega=0$ on the real open patch, $N$ vanishes there. A real open rectangle in that patch is enough: apply the one-variable identity theorem first in $k$ at fixed real $m$, then in $m$ at fixed complex $k$. Hence $N\equiv0$ on $\mathbb C^2$. No physical eigenphase is analytically continued through a collision.

### Lemma C — the local complex root must be affine

Define $G(y,m)=[u(my,m)-1]/m^2$. The Taylor hypothesis makes the singularity at $m=0$ removable, locally in $y$, and

$$
G(y,0)=-\frac{v_0^2y^2+1}{2}.
$$

The root $y_0=i/v_0$ is simple because $G_y(y_0,0)=-iv_0\ne0$. The holomorphic implicit function theorem supplies a local holomorphic $y(m)$ with $G(y(m),m)=0$. Write $k_*(m)=m y(m)$. Then $u(k_*(m),m)=1$, $k_*(0)=0$, $k_*'(0)=i/v_0$ and $u_k=mG_y\ne0$ sufficiently near, but not at, zero.

Differentiate the root equation twice on this punctured neighborhood:

$$
u_k k_*'+u_m=0,\qquad
Q+u_k^3 k_*''=0.
$$

At $u=1$, the identity $N=0$ gives $Q=0$. Consequently $k_*''=0$ there. Holomorphy extends the result to zero; the initial slope and intercept fix $k_*(m)=im/v_0$ locally.

### Contradiction

The one-variable entire function $h(m)=u(im/v_0,m)-1$ vanishes near zero, so it vanishes everywhere. At the purely complex witness $m=2\pi i v_0$,

$$
1=u(-2\pi,2\pi i v_0)
=u(0,2\pi i v_0)
=\cosh(2\pi v_0)>1.
$$

This is impossible. The argument uses the complex parameter only as an analytic witness, never as a physical state. The local branch point need not continue globally.

## 4. What this would establish, if accepted

The obstruction extends beyond two mass-linear split steps to any scalar two-band half-trace meeting the stated hypotheses, including finite products with analytic-entire coin dependence when rest normalization and the nondegenerate quadratic cone are actually verified. The same method may apply to some non-finite-range models, but only if their full analytic assumptions hold. Finite spatial range alone does not imply entire dependence on the rest phase.

It does **not** exclude arbitrary finite-range walks, multiple bands, non-entire mass dependence, nonstandard normalization, nonconical or mixed quadratic terms, momentum-dependent internal clock coupling, discrete admissible masses, continuum models, nonperiodic momentum, or approximate universal time. It does not derive emergent spacetime or prove Lorentz violation in nature. A universal limiting speed, a common clock law and the Lorentz law are distinct requirements.

## 5. Controls and independent review

- Reproduce D1-127 exactly: its half-trace has $v_0=2$. Verify each of the three hypotheses and its existing periodicity contradiction.
- Positive control for an allowed common rate outside the class: $\omega=\sqrt{m^2+c^2k^2}$ has zero Hessian determinant away from the origin and $R=m/\omega$ on the positive branch. Its half-trace is entire but not periodic in $k$.
- Degenerate escape control: $u(k,m)=\cos m$ has the required normalization and periodicity, but $v_0=0$; its rate is constant. Do not remove the cone assumption.
- Try mixed quadratic terms, complex singularities before the witness, and determinant phases; do not extend the theorem to those cases without a separate proof.
- Search for equivalent analytic obstructions in discrete-time quantum walks, Dirac quantum cellular automata, developable band surfaces, complex band structure and periodic dispersion relations. Compare directly with the earlier D1-079 and D1-082 rather than claiming rediscovery as novelty.
- Have a reviewer who did not write the argument check the Taylor remainder, identity theorem on a real open set, removable singularity, root derivative signs, analytic domains, and physical interpretation of $R$.
- Only after that review should Time Matters reserve a new claim ID, preregister the exact statement, add symbolic controls and decide its status. The lab note is not that claim.

Relevant starting literature (not a completed novelty search): Apadula, Bisio, D'Ariano and Perinotti, J. Math. Phys. 61, 082202 (2020), discussed by D1-081; the existing D1-074/082/127 sources and their stated reading levels. A citation search that finds no exact formulation would not prove priority.
