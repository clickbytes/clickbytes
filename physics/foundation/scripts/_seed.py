"""Locate SEED's iteration-134 RG solver. Pass --seed PATH or set SEED_REPO; default ../SEED."""
import argparse, os, sys, math
import numpy as np

def load(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", default=os.environ.get("SEED_REPO", os.path.join("..", "SEED")),
                    help="path to a clone of clickbytes/SEED")
    a, _ = ap.parse_known_args(argv)
    p = os.path.join(a.seed, "experiments", "2026-12-07-iter134")
    if not os.path.isfile(os.path.join(p, "rge134.py")):
        sys.exit(f"rge134.py not found under {p}; pass --seed PATH_TO_SEED")
    sys.path.insert(0, p)
    import rge134
    return rge134

MU0, MPL = 173.34, 1.22e19
def x0(r):  # iteration-134 inputs at MU0: g1 (SU(5) norm), g2, g3, yt, lambda
    return np.array(r.couplings(math.sqrt(5/3)*0.35830, 0.64779, 1.1666, 0.93690, 0.12604))
