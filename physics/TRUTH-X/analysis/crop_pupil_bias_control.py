"""Expected likelihood fit under known hidden pupil mismatch."""

import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

from crop_joint_centroid_recovery import joint_q, loglike_grad
from crop_roi_fourier import RoiFourier


def compute(side, obstruction):
    observed = RoiFourier(128, side, 4)
    original = observed.mask.sum()
    observed.mask &= observed.u >= obstruction**2
    transmission = float(observed.mask.sum()/original)
    observed.norm *= transmission
    clear = RoiFourier(128, side, 4)
    truth = 0.00473
    q, _, flux = joint_q(observed, truth, (0.5, 0.5))
    opt = minimize(lambda v:loglike_grad(clear, 1e5*q, v), [0,0,0], jac=True,
                   bounds=((-0.02,0.02),(-1.5,1.5),(-1.5,1.5)),
                   method="L-BFGS-B",options={"ftol":1e-14,"gtol":1e-9})
    estimate = joint_q(clear, opt.x[0], opt.x[1:])[0]
    return dict(side=side, obstruction_diameter_ratio=obstruction,
                discrete_aperture_transmission=transmission, detected_roi_given_survival=flux/2,
                success=bool(opt.success), curvature_boundary_hit=bool(abs(opt.x[0])>=0.02-1e-8),
                h_bias_waves=float(opt.x[0]-truth),
                estimated_xy=opt.x[1:].tolist(), kl_per_detected_photon=float(q @ np.log(q/estimate)))


if __name__ == "__main__":
    src=Path(__file__).resolve()
    digest=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    out=dict(status="simulated_expected_likelihood_pupil_mismatch",
             model="known focus; matched ±0.125-wave phase diversity; true h=0.00473 waves, "
                   "pointing=(0.5,0.5); directly propagated obstructed generator and clear pupil fit; "
                   "no randomness, common brightness conditioned out of detected counts",
             script_sha256=digest(src),
             dependencies_sha256={s:digest(src.with_name(s)) for s in
                                  ("crop_joint_centroid_recovery.py","crop_roi_fourier.py")},
             rows=[compute(side,e) for side in (10,16) for e in (0,.10,.20,.30)])
    path=src.parents[1]/"results"/"crop"/"C04-pupil-bias-control-001.json"
    path.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(out["rows"]))
