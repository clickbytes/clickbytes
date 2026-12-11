"""Numerical check of unequal exposure allocation and hidden plane focus drift."""
from __future__ import annotations
import hashlib,json,math
from pathlib import Path
import numpy as np
from crop_disk_radius_nuisance import GRID,STEP,image
from crop_c04_finite_crop import ROOT

def crop(p,dp,width):
    n=2*width;c=p.shape[0]//2;h=n//2;s=(slice(c-h,c+h),slice(c-h,c+h))
    return p[s],dp[s] if dp is not None else None

def jacobian(radius,width,sign,ox=0.,oy=0.,defocus=None):
    if defocus is None: defocus=.125*sign
    p,dh=image(radius,ox,oy,1,divwaves=defocus)
    pxp,_=image(radius,ox+STEP,oy,1,divwaves=defocus);pxm,_=image(radius,ox-STEP,oy,1,divwaves=defocus)
    pyp,_=image(radius,ox,oy+STEP,1,divwaves=defocus);pym,_=image(radius,ox,oy-STEP,1,divwaves=defocus)
    prp,_=image(radius+STEP,ox,oy,1,divwaves=defocus);prm,_=image(radius-STEP,ox,oy,1,divwaves=defocus)
    p,dh=crop(p,dh,width)
    ds=[dh,(crop(pxp,None,width)[0]-crop(pxm,None,width)[0])/(2*STEP),
        (crop(pyp,None,width)[0]-crop(pym,None,width)[0])/(2*STEP),p,
        (crop(prp,None,width)[0]-crop(prm,None,width)[0])/(2*STEP)]
    return p,np.stack(ds)

def fisher(p,j): return np.einsum('aij,bij,ij->ab',j,j,1/np.maximum(p,1e-300),optimize=True)
def profiled(f):
    n=np.arange(1,5); return float(f[0,0]-f[0,n]@np.linalg.solve(f[np.ix_(n,n)],f[n,0]))

def main():
    allocation=[]
    for r in (.4,1.):
      for width in (5,8):
        pp,jp=jacobian(r,width,1);pm,jm=jacobian(r,width,-1)
        fp=fisher(pp,jp);fm=fisher(pm,jm)
        single=profiled(fp)
        single_penalty=fp[0,0]-single
        for w in (.5,.6,.75,1.):
            f=w*fp+(1-w)*fm; eff=profiled(f); penalty=fp[0,0]-eff
            measured=penalty/single_penalty if single_penalty>0 else None
            predicted=(2*w-1)**2
            allocation.append({"radius_lambda_over_D":r,"crop_width_lambda_over_D":width,
                "positive_plane_photon_fraction":w,"negative_plane_fraction":1-w,
                "curvature_info_after_shared_nuisance_profile":eff,
                "single_plane_nuisance_penalty_fraction":measured,
                "square_law_prediction":predicted,
                "relative_square_law_error":(measured-predicted)/predicted if predicted else None})
    # Hidden differential focus: true plane defocus differs from the assumed +/-0.125 waves.
    differential=[]; r=.4;width=8;ox=oy=0.
    for eps in (.001,.01,.03):
        F=np.zeros((5,5));score=np.zeros(5); meat=np.zeros((5,5))
        for sign in (1,-1):
            modelp,J=jacobian(r,width,sign,ox,oy)
            true_defocus=.125*sign + eps*sign
            truep,_=image(r,ox,oy,1,divwaves=true_defocus)
            truep,_=crop(truep,None,width)
            F+=.5*fisher(modelp,J)
            meat+=.5*np.einsum('aij,bij,ij->ab',J,J,truep/np.maximum(modelp,1e-300)**2,optimize=True)
            # one expected incident photon total, half exposed in each plane
            score+=.5*np.einsum('aij,ij,ij->a',J,truep-modelp,1/np.maximum(modelp,1e-300),optimize=True)
        bias=np.linalg.solve(F,score)
        invF=np.linalg.solve(F,np.eye(5))
        sigma=math.sqrt(invF[0,0])
        robust_cov=invF@meat@invF
        differential.append({"hidden_focus_error_per_plane_waves":eps,
            "differential_focus_between_planes_waves":2*eps,
            "assumption":"errors hidden from estimator; opposite-sign drift follows the diversity sign",
            "first_order_parameter_bias":{"curvature_h_waves":float(bias[0]),"centroid_x_pixel":float(bias[1]),"centroid_y_pixel":float(bias[2]),"log_brightness":float(bias[3]),"radius_lambda_over_D":float(bias[4])},
            "curvature_bias_over_sigma":float(bias[0]/sigma),"curvature_sigma_h_waves_nominal_poisson":sigma,
            "curvature_sigma_h_waves_sandwich_under_hidden_mismatch":math.sqrt(robust_cov[0,0]),
            "variance_h_waves_squared_sandwich":float(robust_cov[0,0])})
    out={"status":"simulated_cpu_fisher_imbalance_and_hidden_focus_drift","grid":GRID,
        "normalization":"equal total incident photon budget across planes; ideal Poisson; known throughput",
        "shared_parameters":["curvature h/lambda","centroid x/y pixels","log brightness","disk radius lambda/D"],
        "known_parameters":["focus per plane in allocation square-law test"],
        "allocation_results":allocation,"hidden_differential_focus_results":differential,
        "limitations":["Uniform disk, monochromatic, local Fisher and first-order mean-mismatch bias.","No focus error is estimated in the hidden-drift example.","Only symmetric circular pupil and ideal detector."]}
    out["script_sha256"]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    dest=ROOT/"results"/"crop"/"C04-imbalance-check-run-001.json"
    dest.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"output":str(dest),"sha256":out["script_sha256"],"allocations":len(allocation),"drifts":differential},indent=2))

if __name__=="__main__":main()
