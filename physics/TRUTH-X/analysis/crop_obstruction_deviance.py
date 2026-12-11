"""Independent clear-control deviance calibration and obstruction mismatch test."""

from __future__ import annotations

import hashlib
import json
import math
import os
import platform
import sys
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
import scipy
from scipy.optimize import minimize

import crop_obstruction_mismatch as forward
from crop_roi_fourier import RoiFourier
from crop_joint_centroid_recovery import joint_q, wilson

ROOT=Path(__file__).resolve().parents[1]
GRID=192
SAMPLES=2
DIV=.125
TRUE_H=.00473
TRUE_XY=(.5,.5)
INCIDENT=100_000
N_CONTROL=100
N_TEST=100
SEED_ROOT=20261215
BOUNDS=[(-.012,.012),(-1.,1.),(-1.,1.)]


def objective(model,counts,pars):
    q,dq,_=joint_q(model,float(pars[0]),(float(pars[1]),float(pars[2])))
    q=np.maximum(q,1e-300)
    return -float(counts@np.log(q)),-dq@(counts/q)


def simulate_counts(side,obstruction,rng):
    planes=[forward.independent_truth(side,GRID,obstruction,TRUE_H,TRUE_XY,d) for d in (-DIV,DIV)]
    out=[]
    for p in planes:
        n=int(rng.binomial(INCIDENT//2,float(p.sum())))
        out.append(rng.multinomial(n,p/p.sum()))
    return np.concatenate(out),float(sum(p.sum() for p in planes)/2)


def fit_and_score(model,counts):
    opt=minimize(lambda pars:objective(model,counts,pars),np.array([0.,0.,0.]),jac=True,
        method="L-BFGS-B",bounds=BOUNDS,options={"ftol":1e-12,"gtol":1e-8,"maxiter":120})
    pars=opt.x
    boundary=bool(abs(pars[0])>=.012-1e-8 or np.any(np.abs(pars[1:])>=1.-1e-8))
    valid=bool(opt.success and not boundary and np.all(np.isfinite(pars)))
    q,_,_=joint_q(model,float(pars[0]),(float(pars[1]),float(pars[2])))
    n=int(counts.sum())
    expected=np.maximum(n*q,1e-300)
    positive=counts>0
    deviance=float(2*np.sum(counts[positive]*np.log(counts[positive]/expected[positive])))
    _,dq,_=joint_q(model,float(pars[0]),(float(pars[1]),float(pars[2])))
    w=dq/np.sqrt(np.maximum(q,1e-300))[None,:]
    f=n*(w@w.T)
    cov=np.linalg.pinv(f,rcond=1e-12)
    sigma=math.sqrt(max(float(cov[0,0]),0.))
    return {"success":bool(opt.success),"valid":valid,"boundary":boundary,
      "estimate_h_waves":float(pars[0]),"estimate_xy_pixels":pars[1:].tolist(),
      "deviance":deviance,"sigma_fit_waves":sigma,
      "coverage":bool(valid and abs(float(pars[0])-TRUE_H)<=1.96*sigma),
      "captured_count":n}


def main():
    seedroot=np.random.SeedSequence(SEED_ROOT)
    children=iter(seedroot.spawn(2*3*3))
    results=[]
    for side in (10,16):
        model=RoiFourier(GRID,side,SAMPLES)
        control_seed=int(next(children).generate_state(1,dtype=np.uint32)[0])
        crng=np.random.default_rng(control_seed)
        controls=[]
        for _ in range(N_CONTROL):
            counts,_=simulate_counts(side,0.,crng)
            controls.append(fit_and_score(model,counts))
        threshold=float(np.quantile([r["deviance"] for r in controls],.95,method="higher"))
        control_test_seed=int(next(children).generate_state(1,dtype=np.uint32)[0])
        trng=np.random.default_rng(control_test_seed)
        test_clear=[]
        for _ in range(N_TEST):
            counts,_=simulate_counts(side,0.,trng)
            test_clear.append(fit_and_score(model,counts))
        results.append({"crop_side_pixels":side,"scene":"independent_clear_test",
            "obstruction_diameter_ratio":0.,"seed":control_test_seed,"calibration_seed":control_seed,
            "threshold_from_disjoint_clear_training":threshold,"training_replicates":N_CONTROL,
            "test_replicates":N_TEST,"cases":test_clear})
        for label,obs in (("obstruction_10pct_diameter",.10),("obstruction_20pct_diameter",.20)):
            seed=int(next(children).generate_state(1,dtype=np.uint32)[0])
            rng=np.random.default_rng(seed)
            cases=[]
            for _ in range(N_TEST):
                counts,_=simulate_counts(side,obs,rng)
                cases.append(fit_and_score(model,counts))
            results.append({"crop_side_pixels":side,"scene":label,"obstruction_diameter_ratio":obs,
                "seed":seed,"calibration_seed":control_seed,"threshold_from_disjoint_clear_training":threshold,
                "training_replicates":N_CONTROL,"test_replicates":N_TEST,"cases":cases})
    summary=[]
    for group in results:
        cases=group["cases"]; n=len(cases)
        valid=[r for r in cases if r["valid"]]
        accepted=[r for r in cases if r["valid"] and r["deviance"]<=group["threshold_from_disjoint_clear_training"]]
        accepted_valid=[r for r in valid if r["deviance"]<=group["threshold_from_disjoint_clear_training"]]
        covered=[r for r in cases if r["coverage"]]
        condcov=[r for r in valid if r["coverage"]]
        summary.append({"crop_side_pixels":group["crop_side_pixels"],"scene":group["scene"],
          "deviance_threshold":group["threshold_from_disjoint_clear_training"],
          "valid_fit_count":len(valid),"fit_failures_or_bound_hits_counted_as_rejects":n-len(valid),
          "deviance_acceptance_fraction_unconditional_failures_rejected":len(accepted)/n,
          "deviance_acceptance_wilson_95ci_unconditional":wilson(len(accepted),n),
          "deviance_acceptance_fraction_conditional_valid":len(accepted_valid)/len(valid) if valid else None,
          "deviance_acceptance_wilson_95ci_conditional_valid":wilson(len(accepted_valid),len(valid)) if valid else None,
          "coverage_unconditional_failures_uncovered":len(covered)/n,
          "coverage_wilson_95ci_unconditional":wilson(len(covered),n),
          "coverage_conditional_valid_fits":len(condcov)/len(valid) if valid else None,
          "coverage_wilson_95ci_conditional":wilson(len(condcov),len(valid)) if valid else None,
          "median_deviance":float(np.median([r["deviance"] for r in cases])),
          "median_absolute_curvature_bias_waves":float(np.median([abs(r["estimate_h_waves"]-TRUE_H) for r in cases]))})
    script=Path(__file__)
    deps=[ROOT/"analysis"/"crop_obstruction_mismatch.py",ROOT/"analysis"/"crop_roi_fourier.py",
          ROOT/"analysis"/"crop_joint_centroid_recovery.py"]
    result={"status":"synthetic_cpu_clear_calibrated_deviance_mismatch_test",
      "design":{"clear_morphology_deviance_threshold":"95th empirical percentile from separate clear-pupil training samples, per crop size",
        "test_scenes":"disjoint clear controls, 10% and 20% obstruction diameter ratio hidden from clear-pupil estimator",
        "pupil_grid":GRID,"detector_samples_per_pixel_axis":SAMPLES,"phase_planes_edge_waves":[-DIV,DIV],
        "true_curvature_waves":TRUE_H,"true_pointing_pixels_xy":list(TRUE_XY),"known_focus":True,
        "brightness":"common unknown, conditioned on total captured counts across paired phase planes",
        "incident_photons_total_per_trial":INCIDENT,"calibration_replicates":N_CONTROL,"test_replicates":N_TEST,
        "seed_root":SEED_ROOT,"failure_rule":"optimizer failures and parameter bound hits are deviance rejects and unconditional coverage misses"},
      "summary":summary,"replicate_data":results,
      "environment":{"command":"rtk proxy python analysis/crop_obstruction_deviance.py",
        "python":platform.python_version(),"executable":sys.executable,"flags":str(sys.flags),
        "numpy":np.__version__,"scipy":scipy.__version__,"openblas_threads":os.environ.get("OPENBLAS_NUM_THREADS"),
        "script_sha256":hashlib.sha256(script.read_bytes()).hexdigest(),
        "dependencies_sha256":{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in deps}},
      "limitations":["Synthetic ideal scalar monochromatic point source and annular pupil mismatch only.",
        "Threshold calibration is empirical under the clear model and limited to 100 training runs per crop.",
        "No detector background, read noise, broadband response, binaries, or aberration mismatch.",
        "The test only diagnoses this specified hidden central obstruction; it does not detect every form of model mismatch."]}
    out=ROOT/"results"/"crop"/"C04-obstruction-deviance-001.json"
    out.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"result":str(out),"summary":summary,"environment":result["environment"]},indent=2))

if __name__=="__main__":
    main()
