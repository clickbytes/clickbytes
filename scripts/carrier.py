#!/usr/bin/env python3
"""The carrier (model C) with its own dynamics: what it predicts and how much room it has.

    python scripts/carrier.py        derive and check the equations, print the bounds, draw physics/figures/carrier-bounds.{svg,png}

Model C of scripts/models_abc.py had a universal coupling kappa and nothing else: indistinguishable from general
relativity with a changed G. Here the scale field phi gets an action, a source and a coupling, so that kappa becomes an
observable. Einstein frame (units G = c = 1, signature -+++):

    S = (1/16 pi) Int sqrt(-g) [ R - 2 (d phi)^2 ] + S_matter[ A(phi)^2 g ],        A(phi) = exp(alpha_u phi)

Matter of kind A has mass m_A(phi) = m_A0 exp(alpha_A phi), alpha_A = alpha_u + delta q_A (q_A the Higgs-made charge of
ToO N1). The field is sourced by matter: laplacian(phi) = 4 pi alpha_S rho, so around a static mass M, phi = -alpha_S U
with U = M/r. The sum of the sources' couplings alpha_S is a body's scalar charge.

    kappa   = alpha_S alpha_u          (the universal part, model C)
    epsilon = alpha_S delta            (the composition-dependent part, model A; ToO O6)

This is the Brans-Dicke / Damour-Esposito-Farese class with alpha_S = alpha_u = alpha_0: kappa = alpha_0^2 = 1/(2 omega + 3).
The formulas for gamma are derived below, not quoted.

Sources used. Cassini: Bertotti, Iess and Tortora 2003, Nature 425, 374: gamma = 1 + (2.1 +- 2.3) e-5 [abstract read
2026-12-08]. MICROSCOPE as in ToO N2 (Touboul et al. 2022). Not read, from memory, marked as such in the output:
the lunar-laser-ranging bound on G-dot/G, and the Planck matter density used for the cosmological run.
"""

import math
import os
import sys

import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import models_abc as M  # noqa: E402  the charges and the MICROSCOPE bound

AU, R_EARTH_ORBIT = 1.496e11, 7.08e6      # m: Earth's orbit radius; MICROSCOPE's orbit (radius of the Earth + 710 km)
GAMMA_CASSINI, SIGMA_CASSINI = 2.1e-5, 2.3e-5
# kappa > 0 for one universal coupling (alpha_S and alpha_u have one sign), which gives gamma - 1 = -2 kappa/(1 + kappa) < 0,
# so only the lower edge of the measurement bounds it: gamma - 1 >= (2.1 - 2 * 2.3) e-5 at two sigma.
GAMMA_LOWER_2SIGMA = GAMMA_CASSINI - 2 * SIGMA_CASSINI
KAPPA_MAX = -GAMMA_LOWER_2SIGMA / (2 + GAMMA_LOWER_2SIGMA)          # solves -2 k/(1+k) = lower edge
KAPPA_MAX_TOO_CONVENTION = (abs(GAMMA_CASSINI) + 2 * SIGMA_CASSINI) / (2 - (abs(GAMMA_CASSINI) + 2 * SIGMA_CASSINI))


def derive():
    """Symbolic: the weak-field solution, the matter metric, gamma, free fall, clocks, light, and the mapping to kappa, eps."""
    U, aS, au, dl, qA, r, Mm = sp.symbols("U alpha_S alpha_u delta q_A r M", real=True)
    k = aS * au
    # (1) the field: phi = -alpha_S M / r has flux 4 pi alpha_S M through any sphere and is harmonic outside, so
    #     laplacian(phi) = 4 pi alpha_S rho for a point mass.
    phi_r = -aS * Mm / r
    assert sp.simplify(sp.diff(r ** 2 * sp.diff(phi_r, r), r)) == 0                       # harmonic for r > 0
    assert sp.simplify(4 * sp.pi * r ** 2 * sp.diff(phi_r, r) - 4 * sp.pi * aS * Mm) == 0  # flux = 4 pi alpha_S M
    # (2) the metric matter feels: g = A^2 g~, with the Einstein-frame metric g~ = diag(-(1-2U), (1+2U)) to first order
    phi = -aS * U
    A2 = sp.series(sp.exp(2 * au * phi), U, 0, 2).removeO()
    g00 = sp.expand(sp.series(-A2 * (1 - 2 * U), U, 0, 2).removeO())
    gij = sp.expand(sp.series(A2 * (1 + 2 * U), U, 0, 2).removeO())
    assert sp.simplify(g00 - (-1 + 2 * (1 + k) * U)) == 0
    assert sp.simplify(gij - (1 + 2 * (1 - k) * U)) == 0
    # (3) gamma: g_ij = (1 + 2 gamma Ug) , g_00 = -(1 - 2 Ug), with Ug the potential matter feels
    Ug = (1 + k) * U
    gamma = sp.simplify((gij - 1) / (2 * Ug))
    assert sp.simplify(gamma - (1 - k) / (1 + k)) == 0
    assert sp.simplify(gamma - 1 + 2 * k / (1 + k)) == 0                                  # gamma - 1 = -2 kappa/(1 + kappa)
    # Brans-Dicke: alpha_S = alpha_u = alpha, kappa = alpha^2 = 1/(2 omega + 3), gamma = (1+omega)/(2+omega)
    om = sp.symbols("omega", positive=True)
    assert sp.simplify((1 - 1 / (2 * om + 3)) / (1 + 1 / (2 * om + 3)) - (1 + om) / (2 + om)) == 0
    # (4) what matter does: free fall, clock, orbit mass
    assert sp.simplify(sp.diff(Ug, U) - (1 + k)) == 0                                        # a = c^2 (1+kappa) grad U
    clock = sp.series(sp.sqrt(-g00), U, 0, 2).removeO()
    assert sp.simplify(clock - (1 - (1 + k) * U)) == 0
    model_c = sp.series((1 - U) * sp.exp(-k * U), U, 0, 2).removeO()
    assert sp.simplify(clock - model_c) == 0                                                 # the clock of models_abc.py
    # (5) what light does: null geodesics are the same for g and g~ (conformal invariance), so light feels U, not (1+kappa) U.
    #     Deflection = (1+gamma)/2 * 4 G_eff M / b with G_eff = G (1 + kappa) equals the bare 4 G M / b.
    b = sp.symbols("b", positive=True)
    deflection = (1 + gamma) / 2 * 4 * (1 + k) * Mm / b
    assert sp.simplify(deflection - 4 * Mm / b) == 0
    # so: orbits measure G (1+kappa) M, light measures G M. Their ratio is the one number kappa. This is what C adds to B.
    # (6) the mapping to model A: ln m_A = alpha_A phi = -alpha_S (alpha_u + delta q_A) U = -(kappa + eps q_A) U
    kappa, eps = sp.symbols("kappa epsilon")
    lnm = (au + dl * qA) * phi
    assert sp.simplify(lnm + (aS * au + aS * dl * qA) * U) == 0
    return True


def universality():
    """The two bounds together: how universal the carrier's coupling must be."""
    eps_max = M.EPS_BOUND
    ratio = eps_max / KAPPA_MAX                       # eps/kappa = delta/alpha_u
    return ratio, ratio * abs(M.DQ_TI_PT)


# ---- a massive carrier: Yukawa range ---------------------------------------------------------------------
def log_force_factor(r, lam):
    """ln of the factor by which a massive carrier weakens what a test body at distance r feels, against a massless one.
    Free fall follows the gradient of ln m, which brings (1 + r/lam) from d/dr [e^{-r/lam}/r]."""
    return -r / lam + math.log1p(r / lam) if math.isfinite(lam) else 0.0


def loosened(bound, r, lam):
    """The bound on a coupling when the carrier has range lam: the massless bound divided by the factor (huge, capped)."""
    return bound * math.exp(min(-log_force_factor(r, lam), 700.0))


def room_vs_range(lams):
    out = []
    for lam in lams:
        k = loosened(KAPPA_MAX, AU, lam)                    # orbits at 1 au against light at the Sun (Cassini)
        e = loosened(M.EPS_BOUND, R_EARTH_ORBIT, lam)       # Ti against Pt around the Earth (MICROSCOPE)
        out.append((lam, k, e))
    return out


# ---- the cosmological run: G-dot/G ------------------------------------------------------------------------
def cosmology(kappa, omega_m=0.315, h0_per_year=6.9e-11, n_start=-7.0):
    """phi'' + (3 + H'/H^2) phi' = -(3/2) alpha Omega_m(N), N = ln a, flat LCDM, phi(start) = phi'(start) = 0.
    G_eff = G A^2(phi)(1 + alpha^2), so d ln G_eff / dN = 2 alpha phi'. Returns G-dot/G today per year (alpha = sqrt(kappa))."""
    import numpy as np
    from scipy.integrate import solve_ivp
    alpha = math.sqrt(kappa)

    def om(N):
        m = omega_m * math.exp(-3 * N)
        return m / (m + 1 - omega_m)

    def rhs(N, y):
        o = om(N)
        return [y[1], -(3 - 1.5 * o) * y[1] - 1.5 * alpha * o]

    sol = solve_ivp(rhs, [n_start, 0.0], [0.0, 0.0], rtol=1e-10, atol=1e-14)
    phi_N = sol.y[1, -1]
    return 2 * alpha * phi_N * h0_per_year, phi_N / alpha


# ---- the figure -----------------------------------------------------------------------------------------
def draw():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    INK, MUTED, RED, AMBER, BLUE = M.INK, M.MUTED, "#c0392b", "#e9a03b", "#5b6bd6"
    plt.rcParams.update({"font.size": 9.5, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "text.color": INK,
                         "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False})
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.4, 5.4), gridspec_kw={"wspace": 0.28})
    # panel 1: the (kappa, epsilon) plane, massless carrier
    a1.set_xscale("log"), a1.set_yscale("log")
    a1.set_xlim(1e-10, 1e0), a1.set_ylim(1e-20, 1e0)
    a1.axvspan(KAPPA_MAX, 1, color=RED, alpha=0.09)
    a1.axhspan(M.EPS_BOUND, 1, color=RED, alpha=0.09)
    a1.axvline(KAPPA_MAX, color=RED, lw=1.6), a1.axhline(M.EPS_BOUND, color=RED, lw=1.6)
    a1.text(KAPPA_MAX * 1.5, 3e-19, "Cassini:\nκ < %.2g" % KAPPA_MAX, color=RED, fontsize=8.5)
    a1.text(2e-10, M.EPS_BOUND * 2.2, "MICROSCOPE: ε < %.2g" % M.EPS_BOUND, color=RED, fontsize=8.5)
    kk = np.logspace(-10, 0, 100)
    for frac, ls, lab in ((1.0, "-", "δ = α_u (no universality at all)"), (1e-3, "--", "δ = 10⁻³ α_u"), (2e-7, ":", "δ = 2·10⁻⁷ α_u (the corner)")):
        a1.plot(kk, kk * frac, color=BLUE, ls=ls, lw=1.6, label=lab)
    a1.plot([1e-10, KAPPA_MAX], [1e-19, 1e-19], color=AMBER, lw=4, solid_capstyle="butt", label="C: ε = 0, any κ below the bound")
    a1.scatter([KAPPA_MAX], [M.EPS_BOUND], color=INK, zorder=5, s=24)
    a1.annotate("the corner: δ/α_u = %.1e" % (M.EPS_BOUND / KAPPA_MAX), (KAPPA_MAX, M.EPS_BOUND), xytext=(3e-9, 1e-9), fontsize=8.5,
                arrowprops={"arrowstyle": "-", "color": MUTED})
    a1.set_xlabel("κ = α_S α_u   (universal part; model C)"), a1.set_ylabel("ε = α_S δ   (composition part; model A)")
    a1.set_title("A massless carrier: the allowed region", loc="left", fontweight="bold")
    a1.legend(frameon=False, fontsize=8, loc="upper left")
    # panel 2: range
    lam = np.logspace(5, 14, 200)
    rows = room_vs_range(lam)
    a2.loglog(lam, [r[1] for r in rows], color=AMBER, lw=2.4, label="κ allowed (Cassini; orbits at 1 au against light)")
    a2.loglog(lam, [r[2] for r in rows], color=BLUE, lw=2.4, label="ε allowed (MICROSCOPE; Ti against Pt at 7080 km)")
    a2.axhline(KAPPA_MAX, color=AMBER, ls=":", lw=1), a2.axhline(M.EPS_BOUND, color=BLUE, ls=":", lw=1)
    for x, t in ((R_EARTH_ORBIT, "orbit of\nMICROSCOPE"), (AU, "1 au")):
        a2.axvline(x, color=MUTED, lw=0.8)
        a2.text(x * 1.15, 1e-2 if x < AU else 3e-9, t, fontsize=8, color=MUTED)
    a2.set_ylim(1e-14, 1e6)
    a2.set_xlabel("range of the carrier λ  [m]   (λ = ∞: massless)"), a2.set_ylabel("largest coupling allowed")
    a2.set_title("A massive carrier: the bounds loosen below its range", loc="left", fontweight="bold")
    a2.legend(frameon=False, fontsize=8, loc="upper right")
    os.makedirs(M.FIG, exist_ok=True)
    for ext in ("svg", "png"):
        fig.savefig(os.path.join(M.FIG, "carrier-bounds." + ext), dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    derive()
    print("derivation checked symbolically: field, matter metric, gamma - 1 = -2k/(1+k), free fall, clock, light, mapping to (kappa, eps)")
    print()
    print("Cassini: gamma = 1 + (2.1 +- 2.3) e-5 [abstract].  kappa > 0 gives gamma < 1, so the lower edge bounds it:")
    print("  gamma - 1 >= %.2e at 2 sigma  ->  kappa < %.4e   (alpha_0 < %.2e if source and test couplings are equal)" % (
        GAMMA_LOWER_2SIGMA, KAPPA_MAX, math.sqrt(KAPPA_MAX)))
    print("  with ToO N2's convention |central| + 2 sigma the bound would be %.2e" % KAPPA_MAX_TOO_CONVENTION)
    print("  Brans-Dicke: omega > %.3g   (the well-known figure is 4e4)" % ((1 / KAPPA_MAX - 3) / 2))
    print("MICROSCOPE: eps < %.3e (from M.EPS_BOUND, ToO N2)" % M.EPS_BOUND)
    ratio, share = universality()
    print("universality: eps/kappa = delta/alpha_u < %.2e;  and eps*|dq|/kappa < %.2e" % (ratio, share))
    print("  i.e. the carrier couples alike to every kind to %d decimal digits (delta/alpha_u), and the composition part of a" % round(-math.log10(ratio)))
    print("  clock's rate change is below %.1e of the universal part, if kappa sits at its bound" % share)
    print("beta - 1 = (1/2) beta_0 kappa^2/(1+kappa)^2 = %.1e * beta_0 at the bound (beta_0 is free: not a bound on its own)" % (0.5 * KAPPA_MAX ** 2))
    print()
    print("range (Yukawa, point sources; free fall carries the factor (1 + r/lambda)):")
    print("   lambda [m]      kappa max     eps max")
    for lam_, k, e in room_vs_range([1e6, 1e7, 1e8, 1e9, 1e10, 1e11, 1e12, float("inf")]):
        show = lambda v: "no bound" if v > 1e30 else "%.3e" % v
        print("  %10.0e   %12s   %12s" % (lam_, show(k), show(e)))
    gd, f = cosmology(KAPPA_MAX)
    print()
    print("cosmology (flat LCDM, Omega_m = 0.315 [memory], H0 = 6.9e-11 /yr [memory]): phi' / alpha today = %.3f; G-dot/G = %.1e per year at the Cassini bound" % (f, gd))
    print("  lunar laser ranging limits |G-dot/G| to about 1e-13 per year [memory, not read]: the carrier is not tested by it")
    draw()
    print("wrote physics/figures/carrier-bounds.svg and .png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
