"""Linear rank and precision control for relative astrometry."""

import hashlib
import json
from pathlib import Path

import numpy as np


def projected_info(design, sigma, target=0):
    a = design / np.asarray(sigma)[:, None]
    signal = a[:, target]
    nuisance = np.delete(a, target, axis=1)
    u, s, _ = np.linalg.svd(nuisance, full_matrices=False)
    basis = u[:, s > s[0] * 1e-12] if len(s) else u
    residual = signal - basis @ (basis.T @ signal)
    info = float(residual @ residual)
    return {"rank": int(np.linalg.matrix_rank(a)), "columns": a.shape[1],
            "target_variance_uas2": 1 / info if info > 1e-18 else None}


def run(refs, reference_prior):
    # One differential observation per target/reference. Parallax displacement
    # across the fixed projected baseline is in uas. Relative pointing is common.
    n = 1 + refs
    design = np.column_stack((np.eye(n), np.ones(n)))
    sigma = [0.0136] + [0.25] * refs
    if reference_prior is not None:
        design = np.vstack((design, np.eye(n+1)[1:n]))
        sigma += [reference_prior] * refs
    return projected_info(design, sigma)


def correlated_floor(refs, shared_uas):
    # Equal, independent reference scores plus a shared uncertain zero point.
    # This analytic case holds the reference-star geometry and scale fixed.
    independent_variance = (0.25**2 + 0.10**2) / refs
    return float(np.sqrt(0.0136**2 + independent_variance + shared_uas**2))


def cadence_control(times):
    t = np.asarray(times)
    factor = np.cos(2 * np.pi * t)
    design = np.column_stack((factor, np.ones_like(t), t))
    return projected_info(design, np.full(t.size, 0.1))


if __name__ == "__main__":
    result = {
        "status": "analytical_linear_rank_control",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "model": "one projected differential observation per star with common angular offset; "
                 "independent target noise 0.0136 uas and reference noise 0.25 uas; "
                 "optional independent prior on each reference displacement",
        "cases": [dict(refs=k, prior_uas=p, **run(k,p))
                  for k in (0,1,4,16) for p in (None,0.10)],
        "common_zero_point_examples": [
            dict(refs=k, common_sigma_uas=s, target_sigma_uas=correlated_floor(k,s))
            for k in (1,4,16,64) for s in (0,0.10,0.20,0.25)
        ],
        "cadence_examples": [
            dict(times_years=t, assumed_anchored_epoch_sigma_uas=0.1, **cadence_control(t))
            for t in ([0,1,2], [0,0.5,1], [0,0.25,0.5,0.75,1,1.25,1.5,1.75])
        ],
    }
    dest=Path(__file__).resolve().parents[1]/"results"/"crop"/"astrometry-rank-control-001.json"
    dest.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result))
