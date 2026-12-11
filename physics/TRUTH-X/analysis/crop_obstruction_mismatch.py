"""Synthetic robustness pilot: obstructed pupil truth fit by a clear-pupil estimator."""

from __future__ import annotations

import hashlib
import json
import math
import os
import platform
import sys
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
import scipy
from scipy.optimize import minimize

from crop_roi_fourier import RoiFourier
from crop_joint_centroid_recovery import joint_q, wilson

ROOT=Path(__file__).resolve().parents[1]
LAMBDA=550e-9
GRID=192
SAMPLES=2
DIV=.125
TRUE_H=.00473
TRUE_XY=(.5,.5)
INCIDENT=100_000
REPLICATES=100
SEED_ROOT=20261214
H_BOUNDS=(-.012,.012)
XY_BOUNDS=(-1.,1.)


def independent_truth(side:int, grid:int, obstruction_diameter_ratio:float,
                      h_waves:float, offset:tuple[float,float],delta:float)->np.ndarray:
    """Independent direct matrix DFT generator for a uniformly illuminated annulus."""
    coords=(np.arange(grid,dtype=np.float64)-(grid-1)/2)/grid
    xx,yy=np.meshgrid(coords,coords,indexing="xy")
    rr2=xx**2+yy**2
    inner=obstruction_diameter_ratio/2
    pupil=(rr2<=.25)&(rr2>=inner**2)
    u=4*rr2
    pitch=.5
    b=SAMPLES
    span=side*b
    detector_coord=(np.arange(span)+.5-span/2)*(pitch/b)
    kernel=np.exp(-2j*np.pi*np.outer(detector_coord,coords))
    phase=2*np.pi*(h_waves+delta)*u+2*np.pi*pitch*(offset[0]*xx+offset[1]*yy)
    field=kernel@(pupil*np.exp(1j*phase))@kernel.T
    intensity=np.abs(field)**2
    normalization=float(pupil.sum(dtype=np.float64))*(grid/(pitch/b))**2
    return intensity.reshape(side,b,side,b).sum((1,3)).ravel()/normalization


def q_and_derivative(model,h,xy):
    return joint_q(model,h,xy)


def fit_objective(model,counts,pars):
    q,dq,_=q_and_derivative(model,float(pars[0]),(float(pars[1]),float(pars[2])))
    q=np.maximum(q,1e-300)
    return -float(counts@np.log(q)),-dq@(counts/q)


def fit_covariance(model,pars,ndet):
    q,dq,_=q_and_derivative(model,float(pars[0]),(float(pars[1]),float(pars[2])))
    w=dq/np.sqrt(np.maximum(q,1e-300))[None,:]
    f=ndet*(w@w.T)
    return f,np.linalg.pinv(f,rcond=1e-12)


def main():
    scenarios=(("clear_control",0.),("obstruction_10pct_diameter",.10),
               ("obstruction_20pct_diameter",.20))
    cases=[]
    seedroot=np.random.SeedSequence(SEED_ROOT)
    child=iter(seedroot.spawn(len(scenarios)*2))
    convergence=[]
    for label,obs in scenarios:
        for side in (10,16):
            seed=int(next(child).generate_state(1,dtype=np.uint32)[0])
            rng=np.random.default_rng(seed)
            estimator=RoiFourier(GRID,side,SAMPLES)
            truth_planes=[independent_truth(side,GRID,obs,TRUE_H,TRUE_XY,d)
                          for d in (-DIV,DIV)]
            # Independent clear-generator parity check and pupil-grid convergence on scene probabilities.
            if obs==0.:
                clear_planes=[independent_truth(side,GRID,0.,TRUE_H,TRUE_XY,d) for d in (-DIV,DIV)]
                est_planes=[estimator.evaluate(TRUE_H+d,TRUE_XY)[0] for d in (-DIV,DIV)]
                max_abs=float(max(np.max(np.abs(a-b)) for a,b in zip(clear_planes,est_planes)))
            else:
                max_abs=None
            other_grid=128
            coarse=[independent_truth(side,other_grid,obs,TRUE_H,TRUE_XY,d) for d in (-DIV,DIV)]
            fine_cond=[p/p.sum() for p in truth_planes]
            coarse_cond=[p/p.sum() for p in coarse]
            l1=float(np.mean([np.sum(np.abs(a-b)) for a,b in zip(fine_cond,coarse_cond)]))
            flux_ratio=float(np.mean([a.sum()/b.sum() for a,b in zip(truth_planes,coarse)]))
            convergence.append({"scene":label,"side_pixels":side,"grid_pair":[128,192],
                                "conditional_probability_l1_change_mean_two_planes":l1,
                                "capture_flux_ratio_192_over_128":flux_ratio,
                                "clear_generator_vs_RoiFourier_max_abs_probability_error":max_abs})

            true_flux=float((truth_planes[0].sum()+truth_planes[1].sum())/2)
            h_est=[]; sigmas=[]; true_sigmas=[]; success=[]; boundary=[]; detected=[]
            for _ in range(REPLICATES):
                obs_counts=[]
                for plane in truth_planes:
                    n_in=INCIDENT//2
                    n_det=int(rng.binomial(n_in,float(plane.sum())))
                    obs_counts.append(rng.multinomial(n_det,plane/plane.sum()))
                counts=np.concatenate(obs_counts)
                nd=int(counts.sum())
                fit=minimize(lambda pars:fit_objective(estimator,counts,pars),
                    np.array([0.,0.,0.]),jac=True,method="L-BFGS-B",
                    bounds=[H_BOUNDS,XY_BOUNDS,XY_BOUNDS],
                    options={"ftol":1e-12,"gtol":1e-8,"maxiter":120})
                pars=fit.x
                hit=bool(abs(pars[0])>=H_BOUNDS[1]-1e-8 or np.any(np.abs(pars[1:])>=XY_BOUNDS[1]-1e-8))
                ok=bool(fit.success and not hit and np.all(np.isfinite(pars)))
                h_est.append(float(pars[0])); success.append(ok); boundary.append(hit); detected.append(nd)
                if ok:
                    _,cov=fit_covariance(estimator,pars,nd)
                    sigmas.append(math.sqrt(max(float(cov[0,0]),0.)))
                else:
                    sigmas.append(None)
                _,covtrue=fit_covariance(estimator,(TRUE_H,*TRUE_XY),nd)
                true_sigmas.append(math.sqrt(max(float(covtrue[0,0]),0.)))
            h_est=np.asarray(h_est)
            err=h_est-TRUE_H
            fitcovered=[]; truecovered=[]
            for e,s,t,ok in zip(err,sigmas,true_sigmas,success):
                fitcovered.append(bool(ok and s is not None and abs(e)<=1.96*s))
                truecovered.append(bool(ok and abs(e)<=1.96*t))
            nvalid=int(sum(success)); k=int(sum(fitcovered)); kt=int(sum(truecovered))
            cases.append({"scene":label,"obstruction_diameter_ratio":obs,"pupil_grid":GRID,
                "estimator_model":"clear circular pupil, known phase diversity and focus, fitted h and x/y centroid",
                "crop_side_pixels":side,"physical_width_lambda_over_D":side*.5,
                "true_h_waves":TRUE_H,"true_offset_pixel_xy":list(TRUE_XY),
                "incident_photons_total":INCIDENT,"mean_captured_photons":float(np.mean(detected)),
                "capture_fraction_obstructed_truth":true_flux,"replicates":REPLICATES,"seed":seed,
                "optimizer_success_count":nvalid,"optimizer_failures_counted_uncovered":REPLICATES-nvalid,
                "bound_hits_counted_uncovered":int(sum(boundary)),
                "fit_point_wald_coverage_unconditional":k/REPLICATES,
                "fit_point_wald_wilson_95ci_unconditional":wilson(k,REPLICATES),
                "fit_point_wald_coverage_conditional_valid":k/nvalid if nvalid else None,
                "fit_point_wald_wilson_95ci_conditional_valid":wilson(k,nvalid) if nvalid else None,
                "true_point_local_crlb_coverage_unconditional":kt/REPLICATES,
                "true_point_local_crlb_wilson_95ci_unconditional":wilson(kt,REPLICATES),
                "median_fit_point_sigma_waves":float(np.median([s for s in sigmas if s is not None])) if nvalid else None,
                "median_true_point_sigma_waves":float(np.median(true_sigmas),),
                "curvature_bias_waves":float(err.mean()),"curvature_rmse_waves":float(np.sqrt(np.mean(err**2))),
                "fit_flags_success":success,"boundary_flags":boundary,"curvature_estimates_waves":h_est.tolist()})
    result={"status":"synthetic_cpu_obstruction_mismatch_coverage",
        "design":{"generator":"independent direct separable DFT of clear/annular pupil, 192 pupil grid",
          "clear_model_fit":"RoiFourier clear pupil, joint conditional multinomial fit h/x/y",
          "morphology_mismatch_hidden_to_estimator":True,"phase_diversity_edge_waves":[-DIV,DIV],
          "wavelength_nm":550,"true_curvature_waves":TRUE_H,"true_pointing_pixels_xy":list(TRUE_XY),
          "known_focus":True,"common_unknown_brightness":"condition on total captured counts across paired planes",
          "photons":"fixed 100k incident total, split equally, binomial crop thinning, conditional pixel multinomial",
          "replicates":REPLICATES,"seed_root":SEED_ROOT,"predeclared_scenarios":[{"label":a,"obstruction_diameter_ratio":b} for a,b in scenarios],
          "bounds":"optimizer h ±0.012 waves, x/y ±1 pixel. Failures and bound hits count uncovered."},
        "clear_vs_annular_probability_convergence":convergence,"coverage_cases":cases,
        "environment":{"command":"rtk proxy python analysis/crop_obstruction_mismatch.py",
          "python":platform.python_version(),"python_executable":sys.executable,"python_flags":str(sys.flags),
          "numpy":np.__version__,"scipy":scipy.__version__,"openblas_threads":os.environ.get("OPENBLAS_NUM_THREADS"),
          "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          "RoiFourier_sha256":hashlib.sha256((ROOT/"analysis"/"crop_roi_fourier.py").read_bytes()).hexdigest()},
        "limitations":["Obstruction is a synthetic pupil-amplitude mismatch; real spiders, edge rolloff, coating, and aberrations are absent.",
          "The difficult true h and pointing are known only to the evaluator; the estimator starts at zero.",
          "Wald intervals are local Fisher approximations and coverage is finite Monte Carlo evidence.",
          "The clear-control agreement is a code check, not independent laboratory validation."]}
    target=ROOT/"results"/"crop"/"C04-obstruction-mismatch-coverage-001.json"
    target.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"result":str(target),"coverage_cases":len(cases),"environment":result["environment"]},indent=2))

if __name__=="__main__":
    main()
