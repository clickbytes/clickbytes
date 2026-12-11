# T03 — local analytic cone rigidity (verification protocol)

Date: 2026-12-11. Parent: the previously documented candidate in [UNIVERSAL-CLOCK-NO-GO.md](../UNIVERSAL-CLOCK-NO-GO.md); upstream D1-074, D1-082, D1-127 at time-matters commit d5a13735bbb0a6959e480645c4eba931214e0908. This is a new bounded mathematical verification proposal, not a released claim. The analytic idea was identified in the exploratory session; the symbolic checks below are fixed before execution.

Question: can the global complex-mass analyticity assumption be removed? Consider a real-analytic u on a connected real strip R × (-a,a), periodic in k, with u(0,0)=1, zero first derivative and quadratic term -x^T A x/2 for a symmetric positive-definite 2×2 matrix A. On a regular real open patch where |u|<1 let cos ω=u. Hypothesis: Hω cannot vanish identically on any such patch. Mixed quadratic terms are permitted. No entire continuation of u in complex m is assumed.

Method:
1. Recompute the D1-082 numerator N=(1-u²)det Hess u+u grad(u)^T adj(Hess u) grad(u); verify it equals (1-u²)² det Hess ω on a regular branch.
2. Independently multiply the two split-step matrices of D1-127 in Laurent variable z=exp(ik), with symbolic sine/cosine factors; check the z²,z⁻² and z,z⁻¹ coefficients, and rest normalization by the group law. Verify the quadratic cone from the trace or the factors. Do not equate this with running upstream full pytest.
3. For u0=cos sqrt(x^T A x), compare the leading homogeneous term of N[u0+h]-N[u0] for a first nonzero homogeneous h of degree d≥3. Prediction: the coefficient is -det(A)(d-1)(d-2)h. Check the general 2×2 adjugate identity and exact polynomial controls at d=3,4,5,6. The proof must use Euler identities for arbitrary d, not finite tests as a substitute.
4. If rigidity holds, real-analytic identity implies u=u0 on the connected strip. Test the periodicity contradiction by fixing a nonzero real m and extending only the entire comparator u0 in k. The complex root k*=(-A12+i sqrt(det A))m/A11 gives Q=0; shifting it by 2π gives nonzero Im Q. cos sqrt(Q)=1 only for Q=(2π n)². No physical complex mass is invoked.
5. Controls: continuum cone (nonperiodic), cos m (degenerate quadratic form), regular one-step lattice u=cos k cos m (fails N=0; leading deviation check). Report actual symbolic equalities and failures; no numerical fitting. Search the literature for periodic dispersion, developability, Dirac QCA and universal clock rates. An independent reviewer not involved in this derivation and full upstream gate remain mandatory for registry adoption.
6. Stop/narrow if the coefficient identity fails, convergence/analyticity assumptions are insufficient, or controls contradict the claim. This cannot settle all finite-range walks, arbitrary smooth mass dependence, disconnected domains, multiple bands or approximate clock universality.

Run locally with Python/SymPy; exact identities only, no randomness. Log environment and commands. No upstream change if its required pytest/build gate cannot be run. Record outcome as provisional, not as T03 closure, until independent review.

Owner instruction: work on main/default mainline rather than temporary branches. Preserve upstream validation gates and existing author decisions. SEED's current default is master; do not rename branches as part of this campaign.
