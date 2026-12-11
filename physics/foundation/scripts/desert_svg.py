"""Schematic SVGs of the 'desert': cumulative transfer D(mu) to lambda_H between m_t and M_Pl.
ILLUSTRATIVE: only the target D ~ +0.010 (P7), the budget B = 0.0019 and the scales marked
come from the repo. Shapes and the noise model are schematic, seeded (20261208)."""
import math, random, sys, os
out = sys.argv[1] if len(sys.argv) > 1 else "."
X0, X1 = math.log10(173.34), math.log10(1.22e19)
N = 300
xs = [X0 + (X1 - X0) * i / (N - 1) for i in range(N)]
B, TARGET, SIG = 0.0019, 0.010, 0.010 / 3.5
sig = lambda x, c, w=0.12: 1 / (1 + math.exp(-(x - c) / w))

def step(c, h): return [h * sig(x, c) for x in xs]
def ramp(c, h):  # gradual push above c, reaching h at M_Pl
    return [h * max(0.0, (x - c) / (X1 - c)) ** 1.5 for x in xs]
def rhn():       # heavy RH neutrinos: -0.05B @1.5e13, -1B @6.8e13, -2.1B @1e14 (charter arithmetic)
    pts = [(13.0, 0.0), (13.18, -0.05 * B), (13.83, -1 * B), (14.0, -2.1 * B)]
    out = []
    for x in xs:
        if x < 13.0: out.append(0.0); continue
        if x > 14.0: out.append(None); continue
        for (a, ya), (b, yb) in zip(pts, pts[1:]):
            if a <= x <= b: out.append(ya + (yb - ya) * (x - a) / (b - a)); break
    return out

SHAPES = [  # name, colour, curve
    ("empty desert", "#333333", [0.0] * N),
    ("singlet, vev, ~1 TeV (jump)", "#c0392b", step(3.0, 0.0105)),
    ("SMASH-like, ~1e10 GeV (jump)", "#d4851f", step(10.0, 0.0114)),
    ("scalaron, push above 3e13", "#2e7d6b", ramp(13.5, 0.010)),
    ("heavy RH neutrinos (fermions: wrong way)", "#5b5fc7", rhn()),
]
rng = random.Random(20261208)
def noise():
    c = [0.0] * N
    for _ in range(30):
        p = rng.uniform(2.5, 19.0); h = rng.gauss(0, 0.0012)
        c = [v + h * sig(x, p, 0.08) for v, x in zip(c, xs)]
    return c
SIMS = [noise() for _ in range(400)]
lo = [sorted(s[i] for s in SIMS)[20] for i in range(N)]
hi = [sorted(s[i] for s in SIMS)[380] for i in range(N)]
BG, INK, GRID = "#fbf8f1", "#2b2b2b", "#e3dccb"
FONT = "font-family='Segoe UI,Arial,sans-serif'"

# ---------------- 2D ----------------
W, H, L, R, T, Bt = 1180, 680, 140, 1010, 80, 560
YMIN, YMAX = -0.006, 0.017
px = lambda x: L + (x - X0) / (X1 - X0) * (R - L)
py = lambda y: Bt - (y - YMIN) / (YMAX - YMIN) * (Bt - T)
def path(c, close=False):
    d, pen = [], False
    for x, y in zip(xs, c):
        if y is None: pen = False; continue
        d.append(("L" if pen else "M") + f"{px(x):.1f},{py(y):.1f}"); pen = True
    return " ".join(d)
s = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W} {H}' width='{W}' height='{H}' {FONT}>",
     f"<rect width='{W}' height='{H}' fill='{BG}'/>",
     f"<clipPath id='pl'><rect x='{L}' y='{T}' width='{R-L}' height='{Bt-T}'/></clipPath>",
     f"<text x='{L}' y='34' font-size='20' font-weight='600' fill='{INK}'>The desert as a shape: cumulative transfer D(μ) to the Higgs quartic, m_t to M_Pl</text>",
     f"<text x='{L}' y='56' font-size='12.5' fill='#6b6454'>Schematic. Only the target (+0.010, P7), the budget B = 0.0019 and the marked scales are from the repository; the shapes and the noise model are illustrative.</text>"]
# oasis band
s.append(f"<rect x='{px(10):.1f}' y='{T}' width='{px(11)-px(10):.1f}' height='{Bt-T}' fill='#f0dfb8' opacity='.65'/>")
s.append(f"<text x='{(px(10)+px(11))/2:.1f}' y='{T+14}' font-size='11' text-anchor='middle' fill='#8a6d1f'>oasis 1e10–1e11</text>")
for yv in [-0.005, 0, 0.005, 0.010, 0.015]:
    s.append(f"<line x1='{L}' x2='{R}' y1='{py(yv):.1f}' y2='{py(yv):.1f}' stroke='{GRID}'/>")
    s.append(f"<text x='{L-8}' y='{py(yv)+4:.1f}' font-size='11.5' text-anchor='end' fill='{INK}'>{yv:+.3f}</text>")
    s.append(f"<text x='{L-52}' y='{py(yv)+4:.1f}' font-size='10.5' text-anchor='end' fill='#8b8470'>{yv/B:+.1f} B</text>")
for xv in range(3, 20, 2):
    s.append(f"<line x1='{px(xv):.1f}' x2='{px(xv):.1f}' y1='{T}' y2='{Bt}' stroke='{GRID}'/>")
    s.append(f"<text x='{px(xv):.1f}' y='{Bt+18}' font-size='11.5' text-anchor='middle' fill='{INK}'>1e{xv}</text>")
s.append(f"<text x='{(L+R)/2}' y='{Bt+42}' font-size='12.5' text-anchor='middle' fill='{INK}'>energy μ, GeV (17 decades, nothing measured)</text>")
s.append(f"<text transform='translate(20,{(T+Bt)/2}) rotate(-90)' font-size='12.5' text-anchor='middle' fill='{INK}'>D(μ) = Σ transfers below μ</text>")
# empty-desert budget band and target band
s.append(f"<rect x='{L}' y='{py(B):.1f}' width='{R-L}' height='{py(-B)-py(B):.1f}' fill='#333' opacity='.10'/>")
s.append(f"<text x='{L+6}' y='{py(-B)+14:.1f}' font-size='11' fill='#555'>empty desert: |D| &lt; B</text>")
s.append(f"<rect x='{L}' y='{py(TARGET+SIG):.1f}' width='{R-L}' height='{py(TARGET-SIG)-py(TARGET+SIG):.1f}' fill='#c0392b' opacity='.10'/>")
s.append(f"<line x1='{L}' x2='{R}' y1='{py(TARGET):.1f}' y2='{py(TARGET):.1f}' stroke='#c0392b' stroke-dasharray='6 4'/>")
s.append(f"<text x='{px(11.6):.1f}' y='{py(TARGET)-6:.1f}' font-size='11' fill='#c0392b'>needed if FOUNDATION holds: D ≈ +0.010 (3.5σ from 0)</text>")
# noise envelope + sample paths
env = "M" + " L".join(f"{px(x):.1f},{py(h):.1f}" for x, h in zip(xs, hi)) + " L" + " L".join(f"{px(x):.1f},{py(l):.1f}" for x, l in zip(reversed(xs), reversed(lo))) + "Z"
s.append(f"<g clip-path='url(#pl)'><path d='{env}' fill='#8a8a8a' opacity='.18'/>")
for c in SIMS[:6]:
    s.append(f"<path d='{path(c)}' fill='none' stroke='#8a8a8a' stroke-width='1' opacity='.6'/>")
s.append("</g>")
# instability scale, M_t, M_Pl
x_inst = math.log10(4.5e10)
s.append(f"<line x1='{px(x_inst):.1f}' x2='{px(x_inst):.1f}' y1='{T}' y2='{Bt}' stroke='#8a6d1f' stroke-dasharray='2 3'/>")
s.append(f"<text x='{px(x_inst)+4:.1f}' y='{Bt-6}' font-size='10.5' fill='#8a6d1f'>SM instability 4.5e10</text>")
s.append(f"<text x='{px(X0)+3:.1f}' y='{Bt-6}' font-size='10.5' fill='{INK}'>m_t</text>")
s.append(f"<text x='{px(X1)-3:.1f}' y='{Bt-6}' font-size='10.5' text-anchor='end' fill='{INK}'>M_Pl</text>")
for name, col, c in SHAPES:
    s.append(f"<path d='{path(c)}' fill='none' stroke='{col}' stroke-width='2.4' stroke-linejoin='round'/>")
# legend
lx, ly = L + 12, T + 34
s.append(f"<rect x='{lx-8}' y='{ly-16}' width='290' height='{18*(len(SHAPES)+1)+10}' fill='{BG}' opacity='.9' stroke='{GRID}'/>")
for i, (name, col, _) in enumerate(SHAPES):
    s.append(f"<line x1='{lx}' x2='{lx+22}' y1='{ly+i*18-4}' y2='{ly+i*18-4}' stroke='{col}' stroke-width='3'/><text x='{lx+30}' y='{ly+i*18}' font-size='11.5' fill='{INK}'>{name}</text>")
i = len(SHAPES)
s.append(f"<rect x='{lx}' y='{ly+i*18-11}' width='22' height='10' fill='#8a8a8a' opacity='.35'/><text x='{lx+30}' y='{ly+i*18}' font-size='11.5' fill='{INK}'>noise: 30 random thresholds, 5–95% band + 6 draws</text>")
s.append(f"<text x='{L}' y='{H-16}' font-size='11.5' fill='#6b6454'>Same endpoint, different shapes: the top mass measures only D(M_Pl). Telling a shape from noise needs a second meter (gauge couplings, P13).</text>")
s.append("</svg>")
open(os.path.join(out, "desert-2d.svg"), "w", encoding="utf-8").write("\n".join(s))

# ---------------- 3D (oblique ridgeline terrain) ----------------
W3, H3 = 1180, 830
NN = 10
rows = [("noise", "#8a8a8a", c, 16 + k) for k, c in enumerate(SIMS[:NN])] + [(n, col, c, 3 * i) for i, (n, col, c) in enumerate([SHAPES[4]] + SHAPES[:4])]
nrow = 16 + NN
U, SX, SZ, DX, DY = 700, 1.0, 9000.0, 9.0, 14.0
ox, oy = 110, 700
def P(x, d, z):  # d = depth index, 0 = front
    return (ox + (x - X0) / (X1 - X0) * U + d * DX, oy - d * DY - z * SZ)
FLOOR = YMIN
s = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W3} {H3}' width='{W3}' height='{H3}' {FONT}>",
     f"<rect width='{W3}' height='{H3}' fill='{BG}'/>",
     f"<text x='90' y='34' font-size='20' font-weight='600' fill='{INK}'>The desert as terrain: D(μ) across possible deserts</text>",
     f"<text x='90' y='56' font-size='12.5' fill='#6b6454'>Schematic. Left to right: energy μ (m_t → M_Pl). Height: cumulative transfer D. Depth: one row per possible desert (front = named shapes, back = grey noise draws).</text>"]
# floor
fl = [P(X0, 0, FLOOR), P(X1, 0, FLOOR), P(X1, nrow, FLOOR), P(X0, nrow, FLOOR)]
s.append("<polygon points='" + " ".join(f"{a:.1f},{b:.1f}" for a, b in fl) + f"' fill='#efe6cf' stroke='{GRID}'/>")
for xv in range(3, 20, 4):
    a, b = P(xv, 0, FLOOR); c, d = P(xv, nrow, FLOOR)
    s.append(f"<line x1='{a:.1f}' y1='{b:.1f}' x2='{c:.1f}' y2='{d:.1f}' stroke='{GRID}'/>")
    s.append(f"<text x='{a:.1f}' y='{b+16:.1f}' font-size='11.5' text-anchor='middle' fill='{INK}'>1e{xv}</text>")
# oasis slab on the floor
a = [P(10, 0, FLOOR), P(11, 0, FLOOR), P(11, nrow, FLOOR), P(10, nrow, FLOOR)]
s.append("<polygon points='" + " ".join(f"{p:.1f},{q:.1f}" for p, q in a) + "' fill='#e8cf8f' opacity='.7'/>")
s.append(f"<text x='{(a[2][0]+a[3][0])/2:.1f}' y='{a[2][1]-6:.1f}' font-size='11' text-anchor='middle' fill='#8a6d1f'>oasis 1e10–1e11</text>")
# rows back to front
for name, col, c, d in sorted(rows, key=lambda r: -r[3]):
    pts = [(x, y) for x, y in zip(xs, c) if y is not None]
    top = [P(x, d, y) for x, y in pts]
    poly = top + [P(pts[-1][0], d, FLOOR), P(pts[0][0], d, FLOOR)]
    fill = "#fbf8f1" if name == "noise" else "#ffffff"
    s.append("<polygon points='" + " ".join(f"{p:.1f},{q:.1f}" for p, q in poly) + f"' fill='{fill}' opacity='.96' stroke='none'/>")
    sw = 1.0 if name == "noise" else 2.4
    s.append("<polyline points='" + " ".join(f"{p:.1f},{q:.1f}" for p, q in top) + f"' fill='none' stroke='{col}' stroke-width='{sw}' stroke-linejoin='round'/>")
    if name != "noise":
        xe, ye = top[-1]
        s.append(f"<text x='{xe+8:.1f}' y='{ye+4:.1f}' font-size='11.5' fill='{col}'>{name}</text>")
# target plane (z=+0.010) as a dashed frame on the back wall
bw = [P(X0, nrow, TARGET), P(X1, nrow, TARGET)]
s.append(f"<line x1='{bw[0][0]:.1f}' y1='{bw[0][1]:.1f}' x2='{bw[1][0]:.1f}' y2='{bw[1][1]:.1f}' stroke='#c0392b' stroke-dasharray='6 4'/>")
s.append(f"<text x='{bw[0][0]+4:.1f}' y='{bw[0][1]-6:.1f}' font-size='11.5' fill='#c0392b'>D ≈ +0.010 needed (back wall)</text>")
zb = [P(X0, nrow, 0), P(X1, nrow, 0)]
s.append(f"<line x1='{zb[0][0]:.1f}' y1='{zb[0][1]:.1f}' x2='{zb[1][0]:.1f}' y2='{zb[1][1]:.1f}' stroke='#555' stroke-dasharray='2 3'/>")
s.append(f"<text x='{zb[0][0]+4:.1f}' y='{zb[0][1]+14:.1f}' font-size='11' fill='#555'>D = 0 (empty)</text>")
s.append(f"<text x='{(P(X0,0,FLOOR)[0]+P(X1,0,FLOOR)[0])/2:.1f}' y='{P(X0,0,FLOOR)[1]+38:.1f}' font-size='12.5' text-anchor='middle' fill='{INK}'>energy μ, GeV</text>")
s.append(f"<text x='90' y='{H3-18}' font-size='11.5' fill='#6b6454'>Many ridges end at the same height: D(M_Pl) alone cannot say which terrain is real. 10 grey rows = seeded noise draws (30 random thresholds each).</text>")
s.append("</svg>")
open(os.path.join(out, "desert-3d.svg"), "w", encoding="utf-8").write("\n".join(s))
print("ok")
