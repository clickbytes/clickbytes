"""Paired Monte Carlo comparison of two nested crops on the same pixel lattice."""

import os

for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[var] = "1"

import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

from crop_roi_fourier import RoiFourier

N = 100_000
TRUTH = np.array([.00473,.875,.875])
BOUNDS = ((-.04,.04),(-1.5,1.5),(-1.5,1.5))


def forward(model, amplitude, pars):
    results = [model.evaluate(pars[0]+s*amplitude,pars[1:]) for s in (-1,1)]
    return np.concatenate([p for p,d in results])/2, np.concatenate([d for p,d in results],axis=1)/2


def fit(model, amp, y):
    total=y.sum()
    def objective(x):
        p,d=forward(model,amp,x)
        p=np.maximum(p,1e-300)
        norm=p.sum()
        return -y @ np.log(p/norm), -(d @ (y/p) - total*d.sum(axis=1)/norm)
    m=minimize(objective,[0,0,0],jac=True,method="L-BFGS-B",bounds=BOUNDS,
               options={"ftol":1e-12,"gtol":1e-8,"maxiter":120})
    ok=bool(m.success and all(lo+1e-7<v<hi-1e-7 for v,(lo,hi) in zip(m.x,BOUNDS)))
    return float(m.x[0]-TRUTH[0]), ok


def run(amp, seed):
    full=RoiFourier(128,16,4)
    crop=RoiFourier(128,10,4)
    p,_=forward(full,amp,TRUTH)
    expected_crop,_=forward(crop,amp,TRUTH)
    inner=lambda v: v.reshape(2,16,16)[:,3:13,3:13].ravel()
    if not np.allclose(inner(p),expected_crop,rtol=0,atol=2e-15):
        raise RuntimeError("Crop is not nested on the reference detector lattice")
    rng=np.random.default_rng(seed)
    data=[]
    for y in rng.multinomial(N,np.append(p,1-p.sum()),size=200):
        y=y[:-1]
        data.append([fit(crop,amp,inner(y)),fit(full,amp,y)])
    e=np.array([[a[0],b[0]] for a,b in data])
    ok=np.array([[a[1],b[1]] for a,b in data])
    rmse=lambda v: np.sqrt(np.mean(v**2,axis=-2))
    both=ok.all(axis=1)
    paired=e[both]
    samples=paired[rng.integers(len(paired),size=(3000,len(paired)))]
    boots=rmse(samples)
    return dict(diversity_waves=amp,seed=seed,usable_fits=ok.sum(axis=0).tolist(),
                rmse_all_waves=rmse(e).tolist(),
                paired_usable_count=len(paired),
                rmse_ratio_10_over_16_paired=float(rmse(paired)[0]/rmse(paired)[1]),
                paired_bootstrap_95_ratio=np.quantile(boots[:,0]/boots[:,1],[.025,.975]).tolist(),
                errors_waves=e.tolist(),usable=ok.tolist())


if __name__=="__main__":
    src=Path(__file__).resolve()
    digest=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    records=[run(a,s) for a,s in ((.125,51312),(.475,51313))]
    result=dict(status="simulated_paired_nested_recovery",
                model="one point source, 128 grid, four samples per pixel axis, matched generator and fitter, "
                      "known focus, paired diversity and common brightness conditioned out, no background",
                incident_photons=N, truth_waves=TRUTH[0], true_offset_pixels=TRUTH[1:].tolist(),
                crop_order=[10,16],replicates=200,
                script_sha256=digest(src),
                dependencies_sha256={"crop_roi_fourier.py":digest(src.with_name("crop_roi_fourier.py"))},
                results=records)
    (src.parents[1]/"results"/"crop"/"C04-paired-nested-recovery-001.json").write_text(
        json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print([{k:v for k,v in x.items() if k not in ("errors_waves","usable")} for x in records])
