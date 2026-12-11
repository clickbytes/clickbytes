# T03 — analytic cone rigidity and periodic two-band dispersion

Date: 2026-12-11. **Provisional mathematical result; not an independently reviewed or released upstream claim.** Protocol committed before symbolic execution in [22fcf8a](https://github.com/clickbytes/clickbytes/commit/22fcf8ac6adc01d8cf1913e63da21c51d6cf3baa). This strengthens the [earlier entire-function candidate](../UNIVERSAL-CLOCK-NO-GO.md) and addresses a restricted part of [D1-077](https://github.com/clickbytes/time-matters/issues/16), not the full question.

## Statement

Let $u$ be real analytic on a connected real strip $\mathbb R\times(-a,a)$ containing the origin, periodic in $k$ with period $L>0$, with

$$
u(x)=1-\tfrac12x^TAx+O(|x|^3),\quad x=(k,m)^T,
$$

where $A$ is a real symmetric positive-definite $2\times2$ matrix. Let $\omega$ be a regular real branch of $\cos\omega=u$ on a nonempty two-dimensional real open patch where $|u|<1$.

**Candidate theorem:** $\det\operatorname{Hess}\omega$ cannot vanish identically on such a patch. In particular no common continuously differentiable rate law $\omega_m=F(\omega_k)$ exists there. No global holomorphy in complex mass is required, no separate rest-axis normalization $u(0,m)=\cos m$ is required, and a mixed quadratic term is allowed.

Physical interpretation: the two-band half-trace is the scalar $u$ and $m$ is the rest-phase coordinate that internal energy shifts, as in D1-074. The theorem is about this rate prescription; it is not a theorem about every conceivable clock or exact Lorentz symmetry of nature.

## Proof candidate

From D1-074 and D1-082, a common rate implies zero Hessian determinant, and on a regular patch

$$
N[u]=(1-u^2)\det H+u\,g^T\operatorname{adj}(H)g=(1-u^2)^2\det\operatorname{Hess}\omega,
$$

where $g=\nabla u$, $H=\operatorname{Hess}u$. Hence if the determinant vanishes on an open patch, the real-analytic identity theorem gives $N[u]=0$ throughout the connected strip, including the origin. This continuation is of the analytic numerator, not of a real eigenphase through a collision.

Put $Q=x^TAx$, $u_0=\cos\sqrt Q$, interpreted by its entire power series in $Q$. For real $x\ne0$ sufficiently near the origin, $\sqrt Q$ has rank-one Hessian by homogeneity of degree one; therefore $N[u_0]=0$ there and, by analyticity, everywhere. The two functions agree through degree two.

Suppose they differ in their Taylor series. Let $h=h_d$ be the first nonzero homogeneous Taylor difference, of degree $d\ge3$. At degree $d$ the difference of numerators receives only linear terms in $h$ from the quadratic background $1-Q/2$. Terms of higher degree in that background add at least one degree; higher Taylor differences do not contribute at degree $d$; quadratic or higher terms in $h$ have degree at least $2d-2>d$ because the background has no linear term.

Writing $K=\operatorname{Hess}h$ and using linearity of the adjugate for two-by-two matrices gives the degree-$d$ part explicitly:

$$
\delta N_d=-2(\det A)h-Q\operatorname{tr}(\operatorname{adj}A\,K)
+2(\det A)x\cdot\nabla h+(Ax)^T\operatorname{adj}(K)(Ax).
$$

The exact symmetric two-by-two identity is

$$
(Ax)^T\operatorname{adj}(K)(Ax)=Q\operatorname{tr}(\operatorname{adj}A\,K)-(\det A)x^TKx.
$$

It follows either by entrywise expansion or from the two-dimensional adjugate identities. Euler's homogeneous-function identities give $x\cdot\nabla h=dh$ and $x^TKx=d(d-1)h$. Thus

$$
\delta N_d=-(\det A)(d-1)(d-2)h.
$$

As both numerators vanish identically, this is zero. Positive definiteness gives $\det A>0$; $d\ge3$ then implies $h=0$, a contradiction. No first nonzero Taylor difference exists. Real analyticity gives $u=u_0$ near the origin, and on the whole connected strip by the identity theorem.

It remains to show that $u_0$ cannot be periodic in $k$. Write $A_{11}=a_1>0$, $A_{12}=b_1$, $A_{22}=c_1$, $\Delta=\det A>0$. Fix a nonzero **real** $m$ in the strip. Since equality holds for all real $k$, the entire function $k\mapsto u_0(k,m)$ would be periodic on the real axis and hence periodic in complex $k$ by the one-variable identity theorem.

At $k_*=(-b_1+i\sqrt\Delta)m/a_1$, $Q(k_*,m)=0$ and $u_0(k_*,m)=1$. But

$$
Q(k_*+L,m)=a_1L^2+2i L\sqrt\Delta\,m
$$

is not real. For any complex $q$, $\cos\sqrt q=1$ implies $q=(2\pi n)^2$ for some integer $n$ (the square-root choice is immaterial). Thus $u_0(k_*+L,m)\ne1$, contradicting periodicity. This uses complex continuation of the **known comparator in momentum only**, not of the unknown model in mass.

## Scope and comparison

- D1-127's explicit half-trace is a special case, with $A=\operatorname{diag}(4,1)$, $L=2\pi$.
- The previous entire-mass candidate used an affine complex root and a complex-mass periodicity witness. The new proof uses local Taylor rigidity and only the comparator's complex momentum. It includes real-analytic mass dependence with singularities away from the real strip.
- Finite range in space alone is not enough: smooth but nonanalytic mass families, domains disconnected from the cone, degenerate/indefinite quadratic forms, multiple bands, other rate prescriptions, and approximate universality are outside this statement. D1-077 remains open.
- No positive numerical lower bound on clock-law deviation follows. Arbitrarily small violations or an accurate low-energy continuum limit are not excluded.
- $u_0$ itself is an allowed nonperiodic continuum control. $u=\cos m$ is a periodic degenerate control, so dropping positive definiteness is not justified.

## Executed symbolic checks

Command: python verify.py. Python 3.13.5; SymPy 1.14.0; no random seeds. [Source](verify.py). The script was run in the current execution container after the protocol commit. All ten grouped assertions passed, including arbitrary symbolic symmetric 2x2 adjugate and Hessian composition identities; exact Laurent trace of the two-split-step product (independent matrix multiplication); zero-mass axis; four homogeneous perturbation controls of degrees 3, 4, 5, 6 with $Q=2k^2+2km+3m^2$; lattice and degenerate controls; complex momentum shift.

For $u=\cos k\cos m$, the first difference from $\cos\sqrt{k^2+m^2}$ is $h_4=k^2m^2/6$. The derived coefficient gives $N_4=-k^2m^2$, confirmed by exact symbolic expansion. This recovers the failure of exact developability without evaluating a single floating-point mass.

Finite polynomial checks are not a proof for arbitrary degree; the Euler-identity derivation above supplies that step. We have not run the upstream full test suite or a genuinely independent agent review. The container could not resolve github.com, so git checkout and the repository's required uv test/build gate were unavailable. Do not write a released result or change registry/hypothesis status on that basis.

## Literature scope

Limited search of abstracts and index results (2026-12-11), not a full priority review: "quantum walk exact Lorentz dispersion periodic analytic no go universal proper time mass eigenphase developable dispersion"; "quantum cellular automata exact relativistic dispersion no go lattice quantum walk mass proper time Apadula Bisio D'Ariano Perinotti"; "periodic analytic dispersion relativistic lattice exact Lorentz invariance no-go finite range quantum walk". Nearby work includes Bisio, D'Ariano & Tosini, [arXiv:1212.2839](https://arxiv.org/abs/1212.2839), D'Ariano & Perinotti [arXiv:1608.02004](https://arxiv.org/abs/1608.02004), and Bibeau-Delisle et al. [arXiv:1310.6760](https://arxiv.org/abs/1310.6760), which study relativistic limits/deformed symmetries; these do not by themselves establish or contradict the precise common-rate restriction. Search the real-analytic rigidity of conical solutions of the homogeneous Monge–Ampère equation as mathematical prior art as well as quantum walks. No novelty priority asserted.

## Decision and next steps

T01: independent symbolic reproduction of D1-127 premises passed locally; full upstream gate blocked. T03: stronger proof candidate and ten exact symbolic controls completed in lab; await independent review, priority audit and upstream validation. The master task remains in review, not closed. A bounded follow-up in Time Matters should verify the degree bookkeeping and identity theorem; check whether existing D1-077 families satisfy the hypotheses; only then adopt a registry claim and release using the upstream workflow.
