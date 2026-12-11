"""Paired clear versus annular estimator on the prior 20%-obstruction test scenes."""

from __future__ import annotations

import hashlib,json,math,os,platform,sys
from pathlib import Path
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
import scipy
from scipy.optimize import minimize
from crop_roi_fourier import RoiFourier
from crop_joint_centroid_recovery import joint_q,wilson
import crop_obstruction_mismatch as forward

ROOT=Path(__file__).resolve().parents[1]
GRID=192; SAMPLES=2; DIV=.125; H=.00473; XY=(.5,.5); INCIDENT=100_000; REPS=100
BOUNDS=[(-.012,.012),(-1.,1.),(-1.,1.)]

def objective(model,counts,pars):
    q,dq,_=joint_q(model,float(pars[0]),(float(pars[1]),float(pars[2])))
    q=np.maximum(q,1e-300)
    return -float(counts@np.log(q)),-dq@(counts/q)

def fit(model,counts):
    opt=minimize(lambda x:objective(model,counts,x),np.array([0.,0.,0.]),jac=True,
      method="L-BFGS-B",bounds=BOUNDS,options={"ftol":1e-12,"gtol":1e-8,"maxiter":120})
    hxy=opt.x; hit=bool(abs(hxy[0])>=.012-1e-8 or np.any(np.abs(hxy[1:])>=1.-1e-8))
    valid=bool(opt.success and not hit and np.all(np.isfinite(hxy)))
    q,dq,_=joint_q(model,float(hxy[0]),tuple(hxy[1:]))
    n=int(counts.sum()); w=dq/np.sqrt(np.maximum(q,1e-300))[None,:]
    cov=np.linalg.pinv(n*(w@w.T),rcond=1e-12)
    sigma=math.sqrt(max(float(cov[0,0]),0.))
    return {"estimate_h_waves":float(hxy[0]),"estimate_xy":hxy[1:].tolist(),"valid":valid,
      "optimizer_success":bool(opt.success),"boundary_hit":hit,"sigma_fit_waves":sigma,
      "covered":bool(valid and abs(float(hxy[0])-H)<=1.96*sigma)}

def main():
    old=json.loads((ROOT/"results/crop/C04-obstruction-mismatch-coverage-001.json").read_text())
    out=[]
    paired_by_crop={}
    for side in (10,16):
        prior=next(r for r in old["coverage_cases"] if r["scene"]=="obstruction_20pct_diameter" and r["crop_side_pixels"]==side)
        seed=prior["seed"]; rng=np.random.default_rng(seed)
        genplanes=[forward.independent_truth(side,GRID,.20,H,XY,d) for d in (-DIV,DIV)]
        clear=RoiFourier(GRID,side,SAMPLES)
        annular=RoiFourier(GRID,side,SAMPLES)
        c=(np.arange(GRID,dtype=np.float64)-(GRID-1)/2)/GRID
        x,y=np.meshgrid(c,c,indexing="xy")
        r2=x*x+y*y
        annular.mask=(r2<=.25)&(r2>=(.20/2)**2)
        annular.norm=annular.mask.sum()*(GRID/(.5/SAMPLES))**2
        paired=[]
        for rep in range(REPS):
            obs=[]
            for p in genplanes:
                nd=int(rng.binomial(INCIDENT//2,float(p.sum())))
                obs.append(rng.multinomial(nd,p/p.sum()))
            counts=np.concatenate(obs)
            paired.append({"replicate":rep,"clear_fit":fit(clear,counts),"annular_fit":fit(annular,counts)})
        for name in ("clear_fit","annular_fit"):
            rs=[p[name] for p in paired]
            nvalid=sum(r["valid"] for r in rs); covered=sum(r["covered"] for r in rs)
            errors=np.array([r["estimate_h_waves"]-H for r in rs])
            out.append({"crop_side_pixels":side,"estimator":name,"scene_seed_reused_from_prior":seed,
              "replicates":REPS,"valid_fits":nvalid,"failures_and_boundary_hits_uncovered":REPS-nvalid,
              "coverage_unconditional":covered/REPS,"coverage_wilson_95ci_unconditional":wilson(covered,REPS),
              "coverage_conditional_valid":covered/nvalid if nvalid else None,
              "coverage_wilson_95ci_conditional_valid":wilson(covered,nvalid) if nvalid else None,
              "curvature_bias_waves":float(errors.mean()),"curvature_rmse_waves":float(np.sqrt(np.mean(errors**2))),
              "median_fit_sigma_waves":float(np.median([r["sigma_fit_waves"] for r in rs if r["valid"]]))})
        paired_by_crop[str(side)]=paired
    result={"status":"synthetic_cpu_paired_estimator_morphology_mismatch",
      "design":{"truth":"20% obstruction-diameter ratio annular pupil, independent direct DFT generator",
        "estimators":"clear circular pupil versus matching annular pupil; both fit h,x,y jointly with known focus",
        "paired_data":"same count vectors and replicate seeds from prior C04 obstruction mismatch coverage run",
        "curvature_waves":H,"pointing_xy_pixels":list(XY),"phase_diversity_edge_waves":[-DIV,DIV],
        "photons":"100,000 incident per paired trial; unknown common brightness profiled by conditioning on captured total",
        "seed_source":"results/crop/C04-obstruction-mismatch-coverage-001.json"},
      "summary":out,"paired_replicates_by_crop":paired_by_crop,
      "limitations":["Synthetic monochromatic ideal annular pupil and point source.",
        "Only obstruction mismatch is corrected. Other aberrations/backgrounds remain absent.",
        "Local Fisher Wald intervals and 100 replicates limit coverage precision."]}
    result["environment"]={"command":"rtk proxy python analysis/crop_obstruction_paired_estimator.py",
      "python":platform.python_version(),"executable":sys.executable,"flags":str(sys.flags),
      "numpy":np.__version__,"scipy":scipy.__version__,"openblas_threads":os.environ.get("OPENBLAS_NUM_THREADS"),
      "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      "RoiFourier_sha256":hashlib.sha256((ROOT/"analysis/crop_roi_fourier.py").read_bytes()).hexdigest()}
    target=ROOT/"results/crop/C04-obstruction-paired-estimator-001.json"
    target.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"result":str(target),"summary":out},indent=2))

if __name__=="__main__":
    main()
