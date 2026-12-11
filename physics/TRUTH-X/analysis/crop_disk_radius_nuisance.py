"""Bias and Fisher controls for uncertain uniform-disk angular radius."""
from __future__ import annotations

import hashlib, json, math
from functools import lru_cache
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss

from crop_c04_finite_crop import LAMBDA, PAD, ROOT

GRID=64
STEP=0.005
DIV=.125

def nodes(radius,nr=4,na=8):
    z,w=leggauss(nr); out=[]
    for v,wv in zip(z,w):
        rr=radius*math.sqrt((v+1)/2)
        for j in range(na):
            a=2*math.pi*j/na
            out.append((rr*math.cos(a),rr*math.sin(a),wv/(2*na)))
    return out

@lru_cache(maxsize=512)
def image(radius,ox,oy,divsign,nr=4,na=8,divwaves=DIV):
    c=(np.arange(GRID)-(GRID-1)/2)/GRID
    x,y=np.meshgrid(c,c); r2=x*x+y*y; pupil=(r2<=.25).astype(float); u=4*r2
    size=GRID*PAD; I=np.zeros((size,size)); dI=np.zeros_like(I)
    for tx,ty,w in nodes(radius,nr,na):
        phase=2*math.pi*divwaves*divsign*u + math.pi*((ox+2*tx)*x+(oy+2*ty)*y)
        e0=pupil*np.exp(1j*phase); dh0=1j*2*math.pi*u*e0
        e=np.fft.fftshift(np.fft.fft2(e0,s=(size,size),norm="ortho"))
        dh=np.fft.fftshift(np.fft.fft2(dh0,s=(size,size),norm="ortho"))
        I+=w*np.abs(e)**2; dI+=w*2*np.real(np.conj(e)*dh)
    total=I.sum(); p=I/total; dp=(dI*total-I*dI.sum())/total**2
    p=p.reshape(size//2,2,size//2,2).sum((1,3))
    dp=dp.reshape(size//2,2,size//2,2).sum((1,3))
    return p,dp

def plane_fisher(radius,ox,oy,width,sign,nr=4,na=8,radius_step=STEP):
    p,dh=image(radius,ox,oy,sign,nr,na)
    pxp,_=image(radius,ox+STEP,oy,sign,nr,na); pxm,_=image(radius,ox-STEP,oy,sign,nr,na)
    pyp,_=image(radius,ox,oy+STEP,sign,nr,na); pym,_=image(radius,ox,oy-STEP,sign,nr,na)
    prp,_=image(radius+radius_step,ox,oy,sign,nr,na); prm,_=image(radius-radius_step,ox,oy,sign,nr,na)
    ds=[dh,(pxp-pxm)/(2*STEP),(pyp-pym)/(2*STEP),p,(prp-prm)/(2*radius_step)]
    nside=2*width; c=p.shape[0]//2; h=nside//2; sl=(slice(c-h,c+h),slice(c-h,c+h))
    pp=p[sl]; dd=np.stack([d[sl] for d in ds])
    return np.einsum('aij,bij,ij->ab',dd,dd,1/np.maximum(pp,1e-300),optimize=True),float(pp.sum())

def profiled_sigma(f,unknown_radius):
    # h is the parameter of interest; brightness and centroid are always profiled.
    nuisance=np.arange(1,5) if unknown_radius else np.arange(1,4)
    a=f[0,0]; b=f[0,nuisance]; n=f[np.ix_(nuisance,nuisance)]
    info=float(a-b@np.linalg.solve(n,b))
    return 1/math.sqrt(info)

def bias_fixed_radius(f,delta_radius):
    # Linear misspecification bias with centroid and brightness refitted.
    tt=f[:4,:4]; cross=f[:4,4]
    shift=-np.linalg.solve(tt,cross)*delta_radius
    sigma=profiled_sigma(f,False)
    return {"delta_radius_lambda_over_D":delta_radius,"bias_h_waves":float(shift[0]),"sigma_h_waves_known_radius":sigma,
            "bias_over_sigma":float(shift[0]/sigma)}

def main():
    rows=[]
    for radius in (.4,1.):
      for width in (5,8):
       for ox,oy in ((0.,0.),(.5,.5)):
        for design in ("plus","minus","equal_photon_pm_split"):
            signs=((1,1.),) if design=="plus" else (((-1,1.),) if design=="minus" else ((1,.5),(-1,.5)))
            f=np.zeros((5,5)); flux=0.
            for sign,weight in signs:
                fi,fl=plane_fisher(radius,ox,oy,width,sign)
                f+=weight*fi; flux+=weight*fl
            rows.append({"radius_lambda_over_D":radius,"crop_width_lambda_over_D":width,"offset_pixel_xy":[ox,oy],
                         "readout_design":design,"equal_total_incident_photons":1.0,"captured_flux_fraction":flux,
                         "sigma_h_waves_if_radius_known":profiled_sigma(f,False),
                         "sigma_h_waves_if_radius_profiled":profiled_sigma(f,True),
                         "radius_profile_penalty_sigma_ratio":profiled_sigma(f,True)/profiled_sigma(f,False),
                         "fixed_wrong_radius_linear_bias":[bias_fixed_radius(f,d) for d in (-.1,.1)]})
    # Validate analytic derivative wrt defocus in waves against an independent centered FD.
    p0,dh0=image(.4,0.,0.,1)
    fd_step=1e-5
    pp,_=image(.4,0.,0.,1,divwaves=DIV+fd_step)
    pm,_=image(.4,0.,0.,1,divwaves=DIV-fd_step)
    dh_fd=(pp-pm)/(2*fd_step)
    deriv_check=float(np.linalg.norm(dh_fd-dh0)/np.linalg.norm(dh0))
    radius_fd=[]
    for rs in (.02,.005,.001):
        ff=np.zeros((5,5))
        for sign in (1,-1): ff+=.5*plane_fisher(.4,0.,0.,8,sign,radius_step=rs)[0]
        radius_fd.append({"radius_step_lambda_over_D":rs,
                          "radius_profile_penalty_sigma_ratio":profiled_sigma(ff,True)/profiled_sigma(ff,False),
                          "fixed_radius_bias_h_waves_for_delta_radius_0p1":bias_fixed_radius(ff,.1)["bias_h_waves"]})
    output={"status":"simulated_local_fisher_radius_nuisance","grid":GRID,
            "model":{"source":"incoherent uniform-brightness disk","radii_lambda_over_D":[.4,1.],
                     "pointing_and_brightness":"profiled nuisance","focus":"known exactly",
                     "parameters":["edge_path/lambda","centroid_x/pixel","centroid_y/pixel","log_brightness","disk_radius/lambda_over_D"],
                     "phase_diversity_edge_waves":DIV,"offset_derivative_step_pixel":STEP,
                     "radius_derivative_step_lambda_over_D":STEP,
                     "likelihood":"unconditioned Poisson pixel counts; total incident photons normalized to one across planes",
                     "split_design":"half the incident photons in each of + and - diversity planes"},
            "results":rows,"analytic_defocus_derivative_relative_fd_error":deriv_check,
            "radius_derivative_step_refinement_equal_photon_pm_centered_radius0p4_width8":radius_fd,
            "limitations":["Local Fisher and linear bias approximations.","Uniform disk, monochromatic, ideal Poisson detector.",
                         "No focus uncertainty, background, read noise, limb darkening or model mismatch beyond radius perturbation."]}
    output["script_sha256"]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    target=ROOT/"results"/"crop"/"C04-disk-radius-nuisance-run-001.json"
    target.write_text(json.dumps(output,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"output":str(target),"sha256":output["script_sha256"],"rows":len(rows)},indent=2))

if __name__=="__main__": main()
