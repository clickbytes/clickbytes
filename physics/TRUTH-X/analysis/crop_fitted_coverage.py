"""Fit-based coverage in one fixed off-grid paired-diversity scene."""

import os

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"

import hashlib
import json
import math
import time
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

from crop_joint_centroid_recovery import fisher_marginal, joint_q, loglike_grad, wilson
from crop_roi_fourier import RoiFourier

TRUTH = .00473
POINT = (.875,.875)
REPEATS = 200
N = 100_000
BOUNDS = ((-.02,.02),(-1.5,1.5),(-1.5,1.5))


def simulate(side):
    model = RoiFourier(128,side,4)
    q, _, flux = joint_q(model,TRUTH,POINT)
    rng = np.random.default_rng(41315+side)
    errors, flags, active_bounds, sigmas, covers = [], [], [], [], []
    for _ in range(REPEATS):
        counts = rng.multinomial(rng.binomial(N,flux/2),q)
        fit = minimize(lambda v:loglike_grad(model,counts,v), [0,0,0], jac=True,
                       method="L-BFGS-B", bounds=BOUNDS,
                       options={"ftol":1e-12,"gtol":1e-8,"maxiter":120})
        valid_bounds = all(lo+1e-7 < v < hi-1e-7 for v,(lo,hi) in zip(fit.x,BOUNDS))
        info, rank, _ = fisher_marginal(model,fit.x[0],fit.x[1:],counts.sum())
        sigma = 1/math.sqrt(info) if info>0 and rank==3 and math.isfinite(info) else None
        err = float(fit.x[0]-TRUTH)
        valid = bool(fit.success and valid_bounds and sigma is not None)
        errors.append(err)
        flags.append(valid)
        active_bounds.append(not valid_bounds)
        sigmas.append(sigma)
        covers.append(valid and abs(err)<=1.96*sigma)
    valid_count=sum(flags)
    covered=sum(covers)
    return dict(side=side, operational_coverage=covered/REPEATS,
                operational_wilson_95=wilson(covered,REPEATS),
                coverage_given_usable_fit=covered/valid_count if valid_count else None,
                usable_fits=valid_count, boundary_hits=sum(active_bounds),
                bias_waves=float(np.mean(errors)), rmse_waves=float(np.sqrt(np.mean(np.square(errors)))),
                fit_standard_errors_waves=sigmas, usable_flags=flags, covered_flags=covers,
                errors_waves=errors)


if __name__ == "__main__":
    src=Path(__file__).resolve()
    start=time.perf_counter()
    rows=[simulate(s) for s in (9,10,16)]
    digest=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    out=dict(status="simulated_fitted_interval_joint_coverage",
             model="known focus; common brightness conditioned out of paired Poisson images; "
                   "same direct forward model generates and fits monochromatic point source",
             truth_waves=TRUTH, true_pointing_pixels=POINT, repetitions=REPEATS,
             incident_photons=N, seed_rule="41315 + detector side",
             known_focus_required=True, elapsed_s=time.perf_counter()-start,
             script_sha256=digest(src),
             dependencies_sha256={s:digest(src.with_name(s)) for s in
                                  ("crop_joint_centroid_recovery.py","crop_roi_fourier.py")},
             rows=rows)
    (src.parents[1]/"results"/"crop"/"C04-fitted-coverage-001.json").write_text(
        json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print([(r["side"],r["operational_coverage"],r["usable_fits"]) for r in rows])
