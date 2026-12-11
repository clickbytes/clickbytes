"""Synthetic joint curvature and centroid recovery using direct finite-ROI Fourier evaluation."""

from __future__ import annotations

import hashlib
import json
import math
import os
import platform
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from scipy.optimize import minimize

from crop_roi_fourier import RoiFourier

ROOT=Path(__file__).resolve().parents[1]
LAMBDA=550e-9
GRID=128
SAMPLES_PER_PIXEL=4
DIV=.125
INCIDENT=100_000
REPLICATES=25
HGRID=np.linspace(-.012,.012,121)
INJECTIONS=(("negative_grid",-.006), ("positive_grid",.006), ("heldout",.00473))
OFFSETS=((.25,.25),(.5,.5))


def joint_q(model:RoiFourier,h:float,xy:tuple[float,float]):
    planes=[]; derivatives=[]
    for delta in (-DIV,DIV):
        p,d=model.evaluate(h+delta,xy)
        planes.append(p)
        derivatives.append(d)
    v=np.concatenate(planes)
    dv=np.concatenate(derivatives,axis=1)
    total=float(v.sum())
    dtotal=dv.sum(axis=1)
    q=v/total
    dq=(dv*total-v[None,:]*dtotal[:,None])/total**2
    return q,dq,total


def loglike_grad(model,counts,params):
    q,dq,_=joint_q(model,float(params[0]),(float(params[1]),float(params[2])))
    q=np.maximum(q,1e-300)
    ll=float(counts@np.log(q))
    grad=dq@(counts/q)
    return -ll,-grad


def fisher_marginal(model,h,xy,total_detected):
    q,dq,_=joint_q(model,h,xy)
    f=total_detected*((dq/np.sqrt(np.maximum(q,1e-300))[None,:]) @
                      (dq/np.sqrt(np.maximum(q,1e-300))[None,:]).T)
    # known-focus case: marginalize the two unknown centroid coordinates.
    fn=f[1:,1:]
    m=float(f[0,0]-f[0,1:]@np.linalg.pinv(fn,rcond=1e-12)@f[1:,0])
    # Unknown instrumental focus has an identical derivative column to curvature.
    f4=np.zeros((4,4)); f4[0,0]=f[0,0]; f4[1,1]=f[0,0]
    f4[0,1]=f4[1,0]=f[0,0]
    f4[0,2:]=f[0,1:]; f4[2:,0]=f[1:,0]
    f4[1,2:]=f[0,1:]; f4[2:,1]=f[1:,0]
    f4[2:,2:]=f[1:,1:]
    sv=np.linalg.svd(f4,compute_uv=False)
    rank=int(np.linalg.matrix_rank(f4))
    return max(0.,m),rank,sv


def wilson(k,n,z=1.96):
    ph=k/n; den=1+z*z/n
    center=(ph+z*z/(2*n))/den
    half=z*math.sqrt(ph*(1-ph)/n+z*z/(4*n*n))/den
    return [center-half,center+half]


def main():
    rng=np.random.default_rng(20261212)
    rows=[]
    for side in (9,10,16):
        model=RoiFourier(GRID,side,SAMPLES_PER_PIXEL)
        for xy in OFFSETS:
            for label,true_h in INJECTIONS:
                seed=int(rng.integers(0,2**32-1))
                local_rng=np.random.default_rng(seed)
                estimates=[]; bounds=[]; detected_totals=[]; starts=[]; optimizer_success=[]
                unit_m,rank,sv=fisher_marginal(model,true_h,xy,1.0)
                for rep in range(REPLICATES):
                    # Equal incident budget across the two known phase-diversity planes.
                    obs=[]
                    for delta in (-DIV,DIV):
                        p,der=model.evaluate(true_h+delta,xy)
                        nd=int(local_rng.binomial(INCIDENT//2,float(p.sum())))
                        obs.append(local_rng.multinomial(nd,p/p.sum()))
                    counts=np.concatenate(obs)
                    ndet=int(counts.sum())
                    objective=lambda pars: loglike_grad(model,counts,pars)
                    # Deliberately imperfect initial centroid, with no curvature truth passed to optimizer.
                    start=np.array([0.,0.,0.])
                    starts.append(start.tolist())
                    opt=minimize(objective,start,jac=True,method="L-BFGS-B",
                        bounds=[(-.012,.012),(-1.,1.),(-1.,1.)],
                        options={"ftol":1e-12,"gtol":1e-8,"maxiter":120})
                    estimates.append(opt.x)
                    optimizer_success.append(bool(opt.success))
                    detected_totals.append(ndet)
                    bounds.append(1/math.sqrt(max(ndet,1)*unit_m) if unit_m>0 else math.inf)
                est=np.asarray(estimates); err=est[:,0]-true_h
                cov=np.abs(err)<=1.96*np.asarray(bounds)
                rows.append({"crop_side_pixels":side,"crop_width_lambda_over_D":side*.5,
                    "offset_pixel_xy":list(xy),"injection":label,"true_curvature_waves":true_h,
                    "held_out_from_grid":label=="heldout","known_focus":True,
                    "initial_estimator_pointing_pixels_xy":[0.,0.],"incident_photons_total":INCIDENT,
                    "replicates":REPLICATES,"seed":seed,
                    "brightness":"common source brightness profiled by conditioning on the total captured count across both planes",
                    "mean_detected_total_both_planes":float(np.mean(detected_totals)),
                    "capture_fraction":float(np.mean(detected_totals)/INCIDENT),
                    "curvature_bias_waves":float(err.mean()),
                    "curvature_rmse_waves":float(np.sqrt(np.mean(err**2))),
                    "curvature_std_waves":float(np.std(err,ddof=1)),
                    "median_local_crlb_after_centroid_marginalization_waves":float(np.median(bounds)),
                    "rmse_over_median_crlb":float(np.sqrt(np.mean(err**2))/np.median(bounds)),
                    "fraction_within_1_96_crlb":float(cov.mean()),
                    "coverage_95_wilson_95ci":wilson(int(cov.sum()),REPLICATES),
                    "curvature_grid_boundary_hits":int(np.sum((est[:,0]<=-.012)|(est[:,0]>=.012))),
                    "optimizer_success_fraction":float(np.mean(optimizer_success)),
                    "optimizer_success_flags":optimizer_success,
                    "optimizer_starting_points":starts,
                    "estimated_pointing_mean_pixels_xy":est[:,1:].mean(axis=0).tolist(),
                    "local_fisher_rank_with_unknown_focus_duplicate":rank,
                    "local_fisher_singular_values_unknown_focus":sv.tolist()})
    result={"status":"synthetic_cpu_joint_centroid_finite_error_recovery",
      "python":platform.python_version(),"numpy":np.__version__,
      "model":{"wavelength_nm":550,"pupil_grid":GRID,"direct_roi_quadrature_samples_per_pixel_axis":SAMPLES_PER_PIXEL,
        "pupil_fourier_model":"RoiFourier direct separable transform",
        "phase_diversity_edge_waves":[-DIV,DIV],"pitch_lambda_over_D":.5,
        "photons":"100,000 incident per paired trial, split evenly across phase planes; Poisson thinning to ROI then conditional multinomial pixel counts",
        "brightness":"shared unknown brightness removed by conditioning on total detected count across both planes",
        "estimator":"joint conditional multinomial maximum likelihood for curvature waves and x/y pointing pixels; focus known",
        "initialization":"zero curvature and zero pointing for every replicate",
        "injections_waves":[{"label":k,"value":v} for k,v in INJECTIONS],
        "offsets_pixels_xy":[list(x) for x in OFFSETS],"seed_root":20261212,
        "fixed_centroid_comparator":"C04-parity-finite-error-run-001 wrong-centering 10x10 stress, 200/200 boundary hits, RMSE/local-CRLB 4.872"},
      "rows":rows,
      "limitations":["Synthetic ideal monochromatic point source. Curvature injections greatly exceed stellar curvature in the target range.",
        "Generator and estimator share the same direct Fourier model. No independent FFT generator included in this run.",
        "Known phase diversity and focus. Unknown focus duplicates the curvature derivative and creates a rank deficiency.",
        "Unknown common brightness is profiled by conditioning on total captured counts; no prior brightness calibration.",
        "No detector background, read noise, aberrations, binary companions, jitter dynamics, or broadband model.",
        "Coverage uses local marginalized CRLB intervals, not a fully calibrated posterior interval."]}
    result["script_sha256"]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    out=ROOT/"results"/"crop"/"C04-joint-centroid-recovery-001.json"
    out.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"result":str(out),"sha256":result["script_sha256"],"rows":len(rows)},indent=2))

if __name__=="__main__":
    main()
