"""Finite-band phase-diversity Fisher pilot at fixed physical detector pitch."""
from __future__ import annotations
import hashlib,json,math
from functools import lru_cache
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from crop_c04_finite_crop import ROOT

GRID=64
PAD=12
LREF=550e-9
LO,HI=500e-9,600e-9
DIV_PATH=.125*LREF
PIX=.5 # detector pitch in lambda_ref/D units, held fixed over wavelength
RADIUS=.4 # uniform disk angular radius in lambda_ref/D
STEP=1e-3

def nodes(rad,nr=4,na=8):
    x,w=leggauss(nr);out=[]
    for z,wz in zip(x,w):
        rr=rad*math.sqrt((z+1)/2)
        for j in range(na):
            a=2*math.pi*j/na;out.append((rr*math.cos(a),rr*math.sin(a),wz/(2*na)))
    return out

def wavelengths(n):
    if n==1: return np.array([LREF]),np.array([1.])
    x,w=leggauss(n);lam=(LO+HI)/2+(HI-LO)/2*x
    # Flat AB F_nu gives photon rate proportional to d(lambda)/lambda.
    wt=w/lam;wt/=wt.sum()
    return lam,wt

def interp2(src,coords_src,target):
    # Bilinear interpolation onto a common angular grid. No periodic roll.
    ix=np.searchsorted(coords_src,target)-1;ix=np.clip(ix,0,len(coords_src)-2)
    iy=ix
    fx=(target-coords_src[ix])/(coords_src[ix+1]-coords_src[ix])
    fy=fx.copy()
    ixx=ix[:,None];iyy=iy[None,:]
    fxx=fx[:,None];fyy=fy[None,:]
    return ((1-fxx)*(1-fyy)*src[ixx,iyy]+fxx*(1-fyy)*src[ixx+1,iyy]
            +(1-fxx)*fyy*src[ixx,iyy+1]+fxx*fyy*src[ixx+1,iyy+1])

@lru_cache(maxsize=256)
def wavelength_frame(lam,divsign,ox=0.,oy=0.,radius=RADIUS,grid=GRID,nr=4,na=8):
    c=(np.arange(grid)-(grid-1)/2)/grid
    x,y=np.meshgrid(c,c);r2=x*x+y*y;pupil=(r2<=.25).astype(float);u=4*r2
    nfft=grid*PAD
    # Shared 550 nm angular detector grid, six fine samples per physical pixel.
    fine=PIX/PAD
    extent=16. # half-width in lambda_ref/D, safely larger than every scored crop
    n_fine=int(round(2*extent/fine))
    target=(np.arange(n_fine)-(n_fine-1)/2)*fine
    freq=np.fft.fftshift(np.fft.fftfreq(nfft,d=1/grid))
    coords_ref=freq*(lam/LREF)
    I=np.zeros((n_fine,n_fine)); dH=np.zeros_like(I);dX=np.zeros_like(I);dY=np.zeros_like(I)
    kscale=LREF/lam
    for tx,ty,w in nodes(radius,nr,na):
        phase=2*math.pi*(DIV_PATH/lam*divsign)*u + math.pi*kscale*((ox+2*tx)*x+(oy+2*ty)*y)
        e0=pupil*np.exp(1j*phase)
        dh0=1j*2*math.pi*kscale*u*e0
        e=np.fft.fftshift(np.fft.fft2(e0,s=(nfft,nfft),norm="ortho"))
        dh=np.fft.fftshift(np.fft.fft2(dh0,s=(nfft,nfft),norm="ortho"))
        eI=np.abs(e)**2
        I+=w*interp2(eI,coords_ref,target)
        dH+=w*interp2(2*np.real(np.conj(e)*dh),coords_ref,target)
    # detector has fixed pixel width PIX in reference units, integrated from fine cells
    bins=int(round(PIX/fine))
    nside=n_fine//bins
    trim=nside*bins
    lo=(n_fine-trim)//2
    dX=-.5*np.gradient(I,fine,axis=1,edge_order=2)
    dY=-.5*np.gradient(I,fine,axis=0,edge_order=2)
    # FFT samples are probability masses per wavelength-specific angular cell.
    area_scale=(fine*PAD*LREF/lam)**2/float(pupil.sum())
    arrs=[]
    for a in (I,dH,dX,dY):
        a=a[lo:lo+trim,lo:lo+trim]
        arrs.append(a.reshape(nside,bins,nside,bins).sum((1,3))*area_scale)
    return arrs

def fisher_for_plane(lam,weight,sign,width,ox,oy):
    p,dh,dx,dy=wavelength_frame(lam,sign,ox,oy)
    nside=int(round(width/PIX));c=p.shape[0]//2;half=nside//2;s=(slice(c-half,c+half),slice(c-half,c+half))
    pp=p[s]; ds=np.stack([dh[s],dx[s],dy[s],pp])
    return weight*np.einsum('aij,bij,ij->ab',ds,ds,1/np.maximum(pp,1e-300),optimize=True)

def profile(f):
    n=np.arange(1,4);return float(f[0,0]-f[0,n]@np.linalg.solve(f[np.ix_(n,n)],f[n,0]))

def fisher_arrays(p,dh,dx,dy,width):
    nside=int(round(width/PIX));c=p.shape[0]//2;half=nside//2;s=(slice(c-half,c+half),slice(c-half,c+half))
    pp=p[s];dd=np.stack([dh[s],dx[s],dy[s],pp])
    return np.einsum('aij,bij,ij->ab',dd,dd,1/np.maximum(pp,1e-300),optimize=True),pp

def aggregate(signs,lams,weights,width,grid,nr,na,ox,oy):
    fu=np.zeros((4,4));ft=np.zeros((4,4));det=0.
    nside=int(round(width/PIX));half=nside//2
    for sign,pw in signs:
        pb=None;db=None
        for lam,sw in zip(lams,weights):
            p,dh,dx,dy=wavelength_frame(lam,sign,ox,oy,grid=grid,nr=nr,na=na)
            c=p.shape[0]//2;s=(slice(c-half,c+half),slice(c-half,c+half))
            pp=p[s];dd=np.stack([dh[s],dx[s],dy[s],pp])
            base=np.einsum('aij,bij,ij->ab',dd,dd,1/np.maximum(pp,1e-300),optimize=True)
            ft+=pw*sw*base;det+=pw*sw*float(pp.sum())
            if pb is None:pb=sw*pp;db=sw*dd
            else:pb+=sw*pp;db+=sw*dd
        fu+=pw*np.einsum('aij,bij,ij->ab',db,db,1/np.maximum(pb,1e-300),optimize=True)
    return fu,ft,det

def run(nlam,grid=GRID,nr=2,na=4,widths=(5,8),offsets=((0.,0.),(.5,.5)),designs=('plus_only','equal_photon_pm_split')):
    lams,weights=wavelengths(nlam); rows=[]
    for width in widths:
      for ox,oy in offsets:
       for design in designs:
        signs=((1,1.),) if design=='plus_only' else ((1,.5),(-1,.5))
        f_untag,f_tag,detected=aggregate(signs,lams,weights,width,grid,nr,na,ox,oy)
        fw_untag,fw_tag,wide_detected=aggregate(signs,lams,weights,32,grid,nr,na,ox,oy)
        rows.append({"grid":grid,"source_quadrature_nodes":[nr,na],"n_wavelength_nodes":nlam,"crop_width_lambda_ref_over_D":width,
          "crop_pixels_per_side":int(round(width/PIX)),"pointing_pixels":[ox,oy],"diversity_design":design,
          "incident_photons_total":1,"detected_fraction":detected,
          "untagged_profiled_fisher_h_over_lambda_ref_per_photon":profile(f_untag),
          "wavelength_tagged_profiled_fisher_h_over_lambda_ref_per_photon":profile(f_tag),
          "wide_32_lambda_D_untagged_profiled_fisher":profile(fw_untag),"wide_reference_detected_fraction":wide_detected,
          "untagged_fisher_fraction_wide_reference":profile(f_untag)/profile(fw_untag),
          "wavelength_tagged_fisher_fraction_wide_reference":profile(f_tag)/profile(fw_tag)})
    return rows

def main():
    allrows=[]
    for n in (1,3,5): allrows+=run(n,grid=64,nr=2,na=4)
    for n in (1,5): allrows+=run(n,grid=128,nr=2,na=4,widths=(5,8),offsets=((0.,0.),),designs=('equal_photon_pm_split',))
    allrows+=run(1,grid=128,nr=2,na=4,widths=(5,),offsets=((.5,.5),),designs=('plus_only',))
    out={"status":"simulated_cpu_finite_band_local_fisher","model":{"source":"incoherent uniform disk","disk_radius_lambda_ref_over_D":RADIUS,
      "spectrum":"flat AB F_nu, photon weights proportional to 1/lambda over 500-600 nm","detector_pitch":"fixed physical pitch equal to 0.5 lambda_ref/D at lambda_ref=550 nm",
      "actuator":"same physical edge-path diversity ±0.125 lambda_ref, same curvature path h across wavelengths","source_statistic":"sum incoherent intensities across wavelength before Fisher for untagged detector",
      "noise":"unconditioned ideal Poisson; one incident photon total, known focus, unknown pointing x/y and log brightness",
      "wavelength_tag":"upper bound with ideal per-photon wavelength labels and shared nuisance parameters",
      "common_grid_interpolation":"bilinear intensity/derivative interpolation onto fixed angular detector grid; 6 fine samples per pixel"},
      "results":allrows,"quadrature_convergence":{"node_counts":[1,3,5,9],"criterion":"compare 5 and 9 node untagged FI for 8 lambda/D, centered, equal-photon split"},
      "limitations":["Linear interpolation is used on focal-plane intensity, not field; direct mono focal sampling is a cross-check.","Uniform disk monochromatic morphology with a flat-AB spectral photon weighting; no spectral lines, limb darkening, read noise or background.","Local Fisher approximation only."]}
    out["script_sha256"]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    target=ROOT/"results"/"crop"/"C04-band-phase-diversity-run-001.json"
    target.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"output":str(target),"sha256":out["script_sha256"],"rows":len(allrows)},indent=2))
if __name__=="__main__":main()
