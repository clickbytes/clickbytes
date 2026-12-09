#!/usr/bin/env python3
"""Three models of time and mass, side by side: B (relativistic), C (the carrier) and A (objectivist).

    python scripts/models_abc.py            check the equations, print the numbers, draw physics/figures/models-abc.{svg,png}

The one family. In a weak static potential U = GM/(r c^2) every kind of matter A has a rest mass

    m_A(U) = m_A(0) * exp(-(kappa + eps * q_A) * U)

kappa: a coupling the same for every body (a common change of units: Dicke 1962, ToO E2).
eps  : a coupling that depends on composition through q_A, the Higgs-made part of the mass (ToO S2, N1;
       Damour and Donoghue 2010). eps = -d ln(v/Lambda) / dU. This is the observable O6. Only differences of q are
       physical: the part of q the kinds share is absorbed in kappa (DD's d_g), so the charges below are measured
       from a reference kind (Pt).

    B  relativistic   kappa = 0,  eps = 0   masses are constants; time is the metric's proper time
    C  the carrier    kappa != 0, eps = 0   the scale field carries the clock (m varies); every kind reads it alike
    A  objectivist    kappa != 0, eps != 0  kinds do not share one time unless composition or v/Lambda is constant

Model C, the carrier, is this repository's construction (an inference, not a result of ToO): the point of the family where the
objectivist reading (time carried by mass, units a matter of description) leaves every relativistic observable
unchanged except Newton's constant.

Nothing here is fitted. q_A is DD eqs. 73 to 75 (as in SPECIAL-THEORY-OF-OBJECTIVITY proofs/core_numbers.py); the bound on
eps is MICROSCOPE's (Touboul et al. 2022), computed as in ToO N2.
"""

import math
import os
import sys

import sympy as sp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(ROOT, "physics", "figures")

# ---- charges (Damour and Donoghue 2010, eqs. 73 to 75; the composition-dependent Higgs-made fraction, ToO N1)
MATERIALS = {"Be": (9.0, 4), "Ti": (47.9, 22), "Pt": (195.1, 78)}


def q_higgs(A, Z):
    q_mhat = 0.093 - 0.036 * A ** (-1 / 3) - 0.020 * (A - 2 * Z) ** 2 / A ** 2 - 1.4e-4 * Z * (Z - 1) / A ** (4 / 3)
    return q_mhat + 0.0017 * (A - 2 * Z) / A + 5.5e-4 * Z / A


Q = {k: q_higgs(*v) for k, v in MATERIALS.items()}
DQ_TI_PT = Q["Ti"] - Q["Pt"]
QREL = {k: v - Q["Pt"] for k, v in Q.items()}      # charge from the reference kind; kappa absorbs the rest

# ---- MICROSCOPE (Touboul et al. 2022): eta(Ti, Pt) = [-1.5 +- 2.3 +- 1.5] e-15; bound at |central| + 2 sigma (ToO N2)
ETA_BOUND = 1.5e-15 + 2 * math.hypot(2.3e-15, 1.5e-15)
EPS_BOUND = ETA_BOUND / abs(DQ_TI_PT)
U_EARTH, U_SUN_1AU, U_WHITE_DWARF, U_NEUTRON_STAR = 6.96e-10, 9.87e-9, 2.5e-4, 0.2


# ---- the equations, checked symbolically ----------------------------------------------------------------
def check():
    U, kappa, eps, qA, qB, x = sp.symbols("U kappa epsilon q_A q_B x", real=True)
    m = lambda q, u: sp.exp(-(kappa + eps * q) * u)                 # m_A(U) / m_A(0)
    # (1) rate of a Compton clock seen from far away: matter's own rate times the metric's (1 - U) to first order
    rate = lambda q: (1 - U) * m(q, U)
    ratio = sp.simplify(rate(qA) / rate(qB))
    assert sp.simplify(ratio - sp.exp(-eps * (qA - qB) * U)) == 0   # exact: kappa and the metric drop out
    # (2) so two kinds share one time exactly when eps = 0 or q_A = q_B (ToO S4), for every kappa
    assert sp.simplify(ratio.subs(eps, 0) - 1) == 0 and sp.simplify(ratio.subs(qB, qA) - 1) == 0
    # (3) free fall: a = -d/dx [c^2 ln m] + a_GR, with a_GR = c^2 dU/dx (ToO S3); U(x) any function
    c = sp.symbols("c", positive=True)
    Ux = sp.Function("U")(x)
    a = lambda q: sp.simplify(-c ** 2 * sp.diff(sp.log(m(q, Ux)), x) + c ** 2 * sp.diff(Ux, x))
    assert sp.simplify(a(qA) - c ** 2 * sp.diff(Ux, x) * (1 + kappa + eps * qA)) == 0
    eta = sp.simplify(2 * (a(qA) - a(qB)) / (a(qA) + a(qB)))
    assert sp.simplify(eta - eps * (qA - qB) / (1 + kappa + eps * (qA + qB) / 2)) == 0
    # model C: eta = 0 for every kappa; to first order in eps, A's eta is eps * (q_A - q_B), independent of kappa
    assert sp.simplify(eta.subs(eps, 0)) == 0
    # first order in eps: eta = eps (q_A - q_B) / (1 + kappa)
    first = sp.series(eta, eps, 0, 2).removeO()
    assert sp.simplify(first - eps * (qA - qB) / (1 + kappa)) == 0
    # (4) C is GR with a different Newton constant: clocks and free fall both carry the factor (1 + kappa)
    assert sp.simplify(a(qA).subs(eps, 0) / (c ** 2 * sp.diff(Ux, x)) - (1 + kappa)) == 0
    return True


def eta_ti_pt(eps, kappa=0.0):
    return eps * DQ_TI_PT / (1 + kappa + eps * (Q["Ti"] + Q["Pt"]) / 2)


# ---- the figure ---------------------------------------------------------------------------------------
INK, MUTED = "#1c2430", "#6b7280"
COL = {"Be": "#2a9d8f", "Ti": "#e9a03b", "Pt": "#5b6bd6"}


def draw():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    plt.rcParams.update({"font.size": 9.5, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "text.color": INK,
                         "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False})
    fig = plt.figure(figsize=(12.2, 8.6))
    gs = fig.add_gridspec(2, 3, height_ratios=[1.1, 1], hspace=0.55, wspace=0.3, top=0.84)
    kappa, eps_ill = 0.30, 30.0
    U = np.linspace(0, 0.2, 200)

    def rate(q, k, e):  # ln of the clock rate seen from far away, to first order in U
        return -(1 + k + e * q) * U

    spec = [("B", "relativistic", 0.0, 0.0, "masses constant\ntime = proper time of the metric",
             r"$\nu_A(U)=\nu_A(0)\,(1-U)$"),
            ("C", "the carrier", kappa, 0.0, "the scale field carries the clock; every kind reads it alike\n(a common change of units)",
             r"$\nu_A(U)=\nu_A(0)\,(1-U)\,e^{-\kappa U}$"),
            ("A", "objectivist", kappa, eps_ill, "kinds of matter carry their own clocks",
             r"$\nu_A(U)=\nu_A(0)\,(1-U)\,e^{-(\kappa+\varepsilon q_A)U}$")]
    top = []
    for i, (tag, name, k, e, sub, eq) in enumerate(spec):
        ax = fig.add_subplot(gs[0, i], sharey=top[0] if top else None)
        top.append(ax)
        for kind in ("Be", "Ti", "Pt"):
            ax.plot(U, rate(QREL[kind], k, e), color=COL[kind], lw=2.2, label=kind)
        ax.text(0.0, 1.015, sub, transform=ax.transAxes, fontsize=8.4, color=MUTED, va="bottom")
        ax.set_title("%s  %s" % (tag, name), loc="left", fontweight="bold", fontsize=12, pad=34)
        ax.text(0.04, 0.06, eq, transform=ax.transAxes, fontsize=10)
        ax.set_xlabel("depth in the potential,  U = GM/(rc²)")
        if i == 0:
            ax.set_ylabel("ln(clock rate / rate at U = 0)")
            ax.legend(frameon=False, loc="upper right", title="kind of matter", title_fontsize=8.5)
    fig.text(0.5, 0.985, "Three models of time and mass", ha="center", fontsize=14, fontweight="bold")
    fig.text(0.5, 0.955, "Top row and the free-fall panel: illustration only. κ = 0.3 and ε = %d, which is about 10^%d times the bound, so that the fan in A can be seen. "
             "Bottom left and right: the real bound." % (eps_ill, round(math.log10(eps_ill / EPS_BOUND))), ha="center", fontsize=9, color="#b04a2a")

    # bottom left: the observable at the real bound
    ax = fig.add_subplot(gs[1, 0])
    for frac, ls, lab in ((1.0, "-", "ε at the bound (2.5·10⁻¹²)"), (0.1, "--", "ε at a tenth of it")):
        # ln(nu_Ti / nu_Pt) = -eps (q_Ti - q_Pt) U, from the exact ratio exp(-eps (q_A - q_B) U)
        ax.plot(U, -1e15 * EPS_BOUND * frac * DQ_TI_PT * U, color="#c0392b", ls=ls, lw=2, label="A: " + lab)
    ax.axhline(0, color=INK, lw=2.2, label="B and C: no change for any κ")
    ax.set_xlabel("U   (0.2 is the surface of a neutron star)"), ax.set_ylabel("ln(ν_Ti / ν_Pt)   [parts in 10¹⁵]")
    ax.set_title("Two kinds of clock, at the real bound", loc="left", fontweight="bold")
    ax.legend(frameon=False, fontsize=8, loc="upper left")

    # bottom middle: free fall
    ax = fig.add_subplot(gs[1, 1])
    qs = np.array([QREL["Be"], QREL["Ti"], QREL["Pt"]])
    ax.plot(qs, np.zeros(3), "o-", color=INK, lw=2.2, label="B: a = a_GR")
    ax.plot(qs, np.full(3, kappa), "o-", color="#e9a03b", lw=2.2, label="C: a = (1+κ) a_GR, the same for all")
    ax.plot(qs, kappa + eps_ill * qs, "o-", color="#c0392b", lw=2.2, label="A: a = (1+κ+ε q) a_GR")
    for kind in ("Be", "Ti", "Pt"):
        ax.annotate(kind, (QREL[kind], kappa + eps_ill * QREL[kind]), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=8.5)
    ax.set_ylim(-0.8, 0.75)
    ax.set_xlabel("composition: the Higgs-made charge q, from Pt"), ax.set_ylabel("a / a_GR − 1")
    ax.set_title("Free fall (the same illustration)", loc="left", fontweight="bold")
    ax.legend(frameon=False, fontsize=7.8, loc="lower right")

    # bottom right: the real bound
    ax = fig.add_subplot(gs[1, 2])
    e = np.logspace(-17, 1, 200)
    ax.loglog(e, np.abs(eta_ti_pt(e)), color="#c0392b", lw=2.2, label="A: |η(Ti, Pt)|")
    ax.plot([1e-17, 1e1], [1.4e-19, 1.4e-19], color=INK, lw=2.2, label="B and C: η = 0 for every κ (drawn at the floor)")
    ax.axhline(ETA_BOUND, color=MUTED, ls="--")
    ax.axvline(EPS_BOUND, color=MUTED, ls="--")
    ax.fill_betweenx([1e-19, 1e-1], EPS_BOUND, 1e1, color="#c0392b", alpha=0.08)
    ax.text(EPS_BOUND * 1.6, 3e-19, "excluded by MICROSCOPE", fontsize=8.5, color="#c0392b")
    ax.text(1.5e-17, ETA_BOUND * 1.6, "MICROSCOPE: 7·10⁻¹⁵", fontsize=8, color=MUTED)
    ax.set_xlim(1e-17, 1e1), ax.set_ylim(1e-19, 1e-1)
    ax.set_xlabel("ε  (= −d ln(v/Λ) / dU)"), ax.set_ylabel("Eötvös parameter η")
    ax.set_title("How much room is left for A", loc="left", fontweight="bold")
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    ax.annotate("ε = 1 would give %.1e" % abs(eta_ti_pt(1.0)), xy=(1.0, abs(eta_ti_pt(1.0))), xytext=(1e-8, 1e-5), fontsize=8, color=INK,
                arrowprops={"arrowstyle": "-", "color": MUTED})

    os.makedirs(FIG, exist_ok=True)
    for ext in ("svg", "png"):
        fig.savefig(os.path.join(FIG, "models-abc." + ext), dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    check()
    print("equations checked symbolically")
    print("q (Higgs-made charge): " + ", ".join("%s %.5f" % kv for kv in Q.items()))
    print("q_Ti - q_Pt = %.4e;  MICROSCOPE bound on |eta| = %.3e;  bound on |eps| = %.3e" % (DQ_TI_PT, ETA_BOUND, EPS_BOUND))
    for name, u in (("Earth", U_EARTH), ("Sun at 1 au", U_SUN_1AU), ("white dwarf", U_WHITE_DWARF), ("neutron star", U_NEUTRON_STAR)):
        print("  largest ln(nu_Ti/nu_Pt) A can show at %-13s U=%.2e: %.2e" % (name, u, EPS_BOUND * abs(DQ_TI_PT) * u))
    print("eps = 1 would give eta(Ti,Pt) = %.2e, which is %.1e times the bound" % (abs(eta_ti_pt(1.0)), abs(eta_ti_pt(1.0)) / ETA_BOUND))
    draw()
    print("wrote physics/figures/models-abc.svg and .png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
