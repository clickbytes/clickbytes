"""Finite-error, synthetic recovery pilot for centered 8/9/10/16 pixel crops."""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import numpy as np

LAMBDA = 550e-9
GRID = 128
PAD = 16
DIV_WAVES = 0.125
INCIDENT_PHOTONS = 200_000
REPLICATES = 200
SEED = 20261211
ROOT = Path(__file__).resolve().parents[1]


def template(edge_waves: float, offset: tuple[float,float], side: int) -> tuple[np.ndarray,float]:
    n=GRID
    c=(np.arange(n,dtype=np.float64)-(n-1)/2)/n
    x,y=np.meshgrid(c,c,indexing="xy")
    r2=x*x+y*y
    pupil=r2<=.25
    u=4*r2
    k=2*math.pi/LAMBDA
    # Half-bin Fourier offset makes the detector-cell quadrature centered in both axes.
    phase=k*(edge_waves+DIV_WAVES)*LAMBDA*u+math.pi*(offset[0]*x+offset[1]*y)-2*math.pi*(.5/PAD)*(x+y)
    field=np.fft.fftshift(np.fft.fft2(pupil*np.exp(1j*phase),s=(n*PAD,n*PAD),norm="ortho"))
    intensity=np.abs(field)**2
    p=intensity/intensity.sum(dtype=np.float64)
    b=PAD//2
    center=p.shape[0]//2
    count=side*b
    start=center-count//2
    sub=p[start:start+count,start:start+count]
    pixels=sub.reshape(side,b,side,b).sum((1,3))
    return pixels.ravel(),float(pixels.sum(dtype=np.float64))


def fit(grid_waves: np.ndarray, logps: np.ndarray, counts: np.ndarray) -> float:
    ll=logps@counts
    i=int(np.argmax(ll))
    estimate=float(grid_waves[i])
    if 0<i<len(grid_waves)-1:
        a,b,c=ll[i-1:i+2]
        den=a-2*b+c
        if den<0:
            estimate+=float(np.clip(.5*(a-c)/den,-1,1)*(grid_waves[1]-grid_waves[0]))
    return estimate


def wilson(successes:int,total:int,z:float=1.96)->tuple[float,float]:
    phat=successes/total
    den=1+z*z/total
    mid=(phat+z*z/(2*total))/den
    half=z*math.sqrt(phat*(1-phat)/total+z*z/(4*total*total))/den
    return mid-half,mid+half


def main() -> None:
    offsets=((0.,0.),(.5,.5))
    candidates=(9,10,16)
    injections=(("negative_grid",-0.006),("positive_grid",0.006),("heldout_positive",0.00473))
    hgrid=np.linspace(-0.012,0.012,121)
    rng=np.random.default_rng(SEED)
    rows=[]
    template_cache={}
    for side in candidates:
        for offset in offsets:
            # Conditional multinomial shape likelihood profiles unknown source brightness.
            pg={float(h):template(float(h),offset,side) for h in hgrid}
            pgrid=np.stack([pg[float(h)][0]/pg[float(h)][1] for h in hgrid])
            logp=np.log(np.maximum(pgrid,1e-300))
            template_cache[(side,offset)]=logp
            for label,true_h in injections:
                ptrue,flux=template(true_h,offset,side)
                normalized=ptrue/flux
                local_index=int(np.argmin(np.abs(hgrid-true_h)))
                lo=max(0,local_index-1)
                hi=min(len(hgrid)-1,local_index+1)
                dprob=(pgrid[hi]-pgrid[lo])/(hgrid[hi]-hgrid[lo])
                fisher_conditional=float(np.sum(dprob*dprob/np.maximum(pgrid[local_index],1e-300)))
                # With unknown brightness, the crop count is not used to estimate h.
                # But photons are thinned by crop throughput under fixed incident input.
                detected=rng.binomial(INCIDENT_PHOTONS,flux,size=REPLICATES)
                estimates=[]
                bounds=[]
                for n_detected in detected:
                    counts=rng.multinomial(int(n_detected),normalized)
                    estimates.append(fit(hgrid,logp,counts))
                    bounds.append(1/math.sqrt(max(int(n_detected),1)*fisher_conditional))
                estimates=np.asarray(estimates)
                errors=estimates-true_h
                sigma_emp=float(np.sqrt(np.mean(errors**2)))
                sigma_crlb=float(np.median(bounds))
                within=int(np.sum(np.abs(errors)<=1.96*np.asarray(bounds)))
                ci=wilson(within,REPLICATES)
                rows.append({"crop_side_pixels":side,"crop_width_lambda_over_D":side*.5,
                    "offset_pixel_xy":list(offset),"injection_label":label,"true_edge_path_waves":true_h,
                    "held_out_from_estimator_grid":label.startswith("heldout"),
                    "incident_photons_per_replicate":INCIDENT_PHOTONS,
                    "replicates":REPLICATES,"mean_detected_photons":float(detected.mean()),
                    "capture_fraction":flux,"brightness_handling":"conditional multinomial likelihood given detected count; unknown brightness profiled out; incident budget fixed and crop detection simulated as binomial thinning",
                    "empirical_bias_waves":float(errors.mean()),"empirical_rmse_waves":sigma_emp,
                    "empirical_std_waves":float(np.std(estimates,ddof=1)),
                    "median_local_crlb_waves":sigma_crlb,"rmse_over_median_crlb":sigma_emp/sigma_crlb,
                    "fraction_within_1_96_crlb":within/REPLICATES,
                    "coverage_95_wilson_95ci":list(ci),
                    "grid_boundary_hit_count":int(np.sum((estimates<=hgrid[0])|(estimates>=hgrid[-1]))),
                    "centering_case":"known offset supplied to estimator"})

    # Deliberate centering mismatch stress for the 10x10 crop.
    side=10
    assumed=(0.,0.)
    true_offset=(.5,.5)
    true_h=.00473
    logp=template_cache[(side,assumed)]
    pgrid=np.exp(logp)
    ptrue,flux=template(true_h,true_offset,side)
    normalized=ptrue/flux
    lo_p,lo_flux=template(true_h-1e-4,true_offset,side)
    hi_p,hi_flux=template(true_h+1e-4,true_offset,side)
    localp=normalized
    dprob=(hi_p/hi_flux-lo_p/lo_flux)/(2e-4)
    localfi=float(np.sum(dprob*dprob/np.maximum(localp,1e-300)))
    detected=rng.binomial(INCIDENT_PHOTONS,flux,size=REPLICATES)
    est=[]; bounds=[]
    for nd in detected:
        counts=rng.multinomial(int(nd),normalized)
        est.append(fit(hgrid,logp,counts))
        bounds.append(1/math.sqrt(max(int(nd),1)*localfi))
    est=np.asarray(est); err=est-true_h
    within=int(np.sum(np.abs(err)<=1.96*np.asarray(bounds)))
    rows.append({"crop_side_pixels":side,"crop_width_lambda_over_D":side*.5,
        "offset_pixel_xy":list(true_offset),"estimator_assumed_offset_pixel_xy":list(assumed),
        "injection_label":"heldout_positive_wrong_centering","true_edge_path_waves":true_h,
        "held_out_from_estimator_grid":True,"incident_photons_per_replicate":INCIDENT_PHOTONS,
        "replicates":REPLICATES,"mean_detected_photons":float(detected.mean()),
        "capture_fraction":flux,"brightness_handling":"conditional multinomial likelihood given detected count; unknown brightness profiled out; incident budget fixed and crop detection simulated as binomial thinning",
        "empirical_bias_waves":float(err.mean()),"empirical_rmse_waves":float(np.sqrt(np.mean(err**2))),
        "empirical_std_waves":float(np.std(est,ddof=1)),"median_local_crlb_waves":float(np.median(bounds)),
        "rmse_over_median_crlb":float(np.sqrt(np.mean(err**2))/np.median(bounds)),
        "fraction_within_1_96_crlb":within/REPLICATES,
        "coverage_95_wilson_95ci":list(wilson(within,REPLICATES)),
        "grid_boundary_hit_count":int(np.sum((est<=hgrid[0])|(est>=hgrid[-1]))),
        "centering_case":"wrong fixed centroid in estimator"})
    result={"status":"synthetic_cpu_finite_error_parity_pilot",
        "model":{"wavelength_nm":550,"pupil_grid":GRID,"fft_padding":PAD,
          "phase_diversity_edge_waves":DIV_WAVES,"detector_pitch_lambda_over_D":.5,
          "candidate_crops_pixels":list(candidates),"estimator":"conditional multinomial grid likelihood with parabolic interpolation",
          "brightness":"unknown. Condition on detected count. Flux loss simulated by binomial thinning from fixed incident photons.",
          "focus":"known and fixed","seed":SEED,"grid_injection_values_waves":hgrid.tolist(),
          "held_out_injection_waves":.00473},
        "rows":rows,
        "limitations":["Injected curvature is deliberately enlarged and does not represent stellar distance signals.",
          "Generator and estimator share the same ideal monochromatic point-source model.",
          "No detector read noise, sky background, binary source, aberrations, model mismatch, or finite calibration uncertainty.",
          "Local CRLB uses an in-grid central derivative and is not a guarantee of interval coverage.",
          "Held-out curvature value tests interpolation, not out-of-distribution physics."]}
    result["script_sha256"]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    out=ROOT/"results"/"crop"/"C04-parity-finite-error-run-001.json"
    out.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"result":str(out),"script_sha256":result["script_sha256"],
                      "rows":len(rows)},indent=2))

if __name__=="__main__":
    main()
