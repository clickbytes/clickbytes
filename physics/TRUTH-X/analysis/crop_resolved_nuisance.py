"""Finite-crop, resolved uniform-disk nuisance Fisher control (CPU)."""
from __future__ import annotations

import hashlib
import json
import math
from functools import lru_cache
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss

from crop_c04_finite_crop import DIV, LAMBDA, PAD, ROOT

GRID = 64
PIXEL_FINE = 2
STEP_PX = 0.005


def nodes(radius: float, nr: int, na: int):
    if radius == 0:
        return [(0., 0., 1.)]
    x, w = leggauss(nr)
    out = []
    for z, wz in zip(x, w):
        rr = radius * math.sqrt((z + 1)/2)
        for j in range(na):
            a = 2*math.pi*j/na
            out.append((rr*math.cos(a), rr*math.sin(a), wz/(2*na)))
    return out


@lru_cache(maxsize=256)
def image(grid: int, radius: float, ox: float, oy: float, nr: int, na: int):
    c = (np.arange(grid)- (grid-1)/2)/grid
    x,y=np.meshgrid(c,c)
    rho2=x*x+y*y
    pupil=(rho2<=.25).astype(np.float64)
    u=4*rho2
    size=grid*PAD
    intensity=np.zeros((size,size),dtype=np.float64)
    deriv=np.zeros_like(intensity)
    for tx,ty,weight in nodes(radius,nr,na):
        phase=2*math.pi/LAMBDA*DIV*u + math.pi*((ox+2*tx)*x+(oy+2*ty)*y)
        field0=pupil*np.exp(1j*phase)
        dh0=1j*(2*math.pi/LAMBDA)*u*field0
        field=np.fft.fftshift(np.fft.fft2(field0,s=(size,size),norm="ortho"))
        dh=np.fft.fftshift(np.fft.fft2(dh0,s=(size,size),norm="ortho"))
        intensity += weight*np.abs(field)**2
        deriv += weight*2*np.real(np.conj(field)*dh)
    total=float(intensity.sum())
    p=intensity/total
    dp=(deriv*total-intensity*float(deriv.sum()))/total**2
    p=p.reshape(size//2,2,size//2,2).sum((1,3))
    dp=dp.reshape(size//2,2,size//2,2).sum((1,3))
    return p,dp


def fisher(radius,ox,oy,width,grid,nr,na):
    p,dh=image(grid,radius,ox,oy,nr,na)
    pxp,_=image(grid,radius,ox+STEP_PX,oy,nr,na)
    pxm,_=image(grid,radius,ox-STEP_PX,oy,nr,na)
    pyp,_=image(grid,radius,ox,oy+STEP_PX,nr,na)
    pym,_=image(grid,radius,ox,oy-STEP_PX,nr,na)
    derivs=[dh*LAMBDA,(pxp-pxm)/(2*STEP_PX),(pyp-pym)/(2*STEP_PX),p]
    nside=int(round(2*width)); center=p.shape[0]//2; half=nside//2
    sl=(slice(center-half,center+half),slice(center-half,center+half))
    pp=p[sl]; ds=[v[sl] for v in derivs]
    f=np.einsum('aij,bij,ij->ab',np.stack(ds),np.stack(ds),1/np.maximum(pp,1e-300),optimize=True)
    return f,float(pp.sum())


def profiled(f):
    # Focus known. Profile centroid and log brightness by Schur complement.
    a=f[0,0]; b=f[0,1:]; nuisance=f[1:,1:]
    info=float(a-b@np.linalg.solve(nuisance,b))
    return info


def main():
    widths=(4,5,8); offsets=((0.,0.),(.25,0.),(.5,.5)); rows=[]
    for radius in (0.,.4,1.):
        nr,na=(4,8)
        for ox,oy in offsets:
            full,_=fisher(radius,ox,oy,GRID,GRID,nr,na)
            full_i=profiled(full)
            for width in widths:
                f,flux=fisher(radius,ox,oy,width,GRID,nr,na)
                rows.append({"disk_radius_lambda_over_D":radius,"offset_pixels":[ox,oy],
                             "crop_width_lambda_over_D":width,"pixel_count":(2*width)**2,
                             "captured_flux_fraction":flux,
                             "profiled_fisher_h_over_lambda_per_incident_photon_per_wave2":profiled(f),
                             "profiled_fisher_fraction_matched_full_frame":profiled(f)/full_i,
                             "profiled_sigma_ratio_vs_full_frame":math.sqrt(full_i/profiled(f))})
    # Resolve source quadrature effect for radius 0.4 at representative centered width 8.
    refinement=[]
    for nr,na in ((2,4),(4,8),(8,16)):
        f,flux=fisher(.4,0.,0.,8,GRID,nr,na)
        refinement.append({"radial_azimuth_nodes":[nr,na],"flux":flux,"profiled_fisher":profiled(f)})
    out={"status":"simulated_cpu_local_fisher_uniform_disk","grid":GRID,
         "model":{"wavelength_nm":550,"defocus_edge_waves":DIV/LAMBDA,"Nyquist_pitch_lambda_over_D":.5,
                  "likelihood":"unconditioned Poisson pixel counts with one expected incident photon; brightness profiled",
                  "parameters":["edge_path/lambda","centroid_x/pixel","centroid_y/pixel","log_brightness"],
                  "focus":"known exactly in this control","pointing_derivative_step_pixel":STEP_PX},
         "results":rows,"quadrature_refinement_radius_0p4_width8_centered":refinement,
         "limitations":["Uniform disk brightness and ideal Poisson camera only.","Local Fisher approximation; one incident photon normalization.",
                        "Finite crop uses 2 focal samples per Nyquist pixel.","No calibration uncertainty, backgrounds, detector noise, binaries, or broadband response."]}
    out["script_sha256"]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    dest=ROOT/"results"/"crop"/"C04-resolved-nuisance-run-001.json"
    dest.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"output":str(dest),"sha256":out["script_sha256"],"rows":len(rows),"quadrature":refinement},indent=2))

if __name__=="__main__": main()
