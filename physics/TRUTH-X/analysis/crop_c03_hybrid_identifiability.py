"""Equal-photon hybrid camera/mode-readout local identifiability pilot."""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import numpy as np

from crop_c03_two_mode_mismatch import LAMBDA, PHASE_REFERENCE_WAVES

ROOT = Path(__file__).resolve().parents[1]
ALLOCATIONS = tuple(i / 20 for i in range(21))
CASES = ((0., (0., 0.)), (.25, (0., 0.)), (.25, (.25, 0.)),
         (.5, (.5, .5)))


def pupil_data(grid: int) -> tuple[np.ndarray, ...]:
    coord = (np.arange(grid, dtype=np.float64) - (grid-1)/2)/grid
    x, y = np.meshgrid(coord, coord, indexing="xy")
    r2 = x*x+y*y
    mask = r2 <= .25
    u = 4*r2
    return x, y, mask, u


def normalized_prob_and_jac(intensity: np.ndarray,
                            derivs: tuple[np.ndarray, ...]) -> tuple[np.ndarray, np.ndarray]:
    total = float(intensity.sum(dtype=np.float64))
    dtotal = np.array([float(d.sum(dtype=np.float64)) for d in derivs])
    p = intensity/total
    dp = np.stack([(d*total-intensity*dt)/(total*total) for d,dt in zip(derivs,dtotal)],axis=-1)
    return p, dp


def camera_distribution(grid: int, pad: int, h_waves: float,
                        offset: tuple[float,float]) -> tuple[np.ndarray,np.ndarray]:
    x,y,mask,u=pupil_data(grid)
    k=2*math.pi/LAMBDA
    phase=2*math.pi*(PHASE_REFERENCE_WAVES+h_waves)*u + math.pi*(offset[0]*x+offset[1]*y)
    field0=mask*np.exp(1j*phase)
    # Derivative columns are [h/lambda, pointing-x/pixel, pointing-y/pixel].
    dfields=(1j*(2*math.pi)*u*field0, 1j*math.pi*x*field0, 1j*math.pi*y*field0)
    size=grid*pad
    field=np.fft.fftshift(np.fft.fft2(field0,s=(size,size),norm="ortho"))
    derivative_fields=[np.fft.fftshift(np.fft.fft2(d,s=(size,size),norm="ortho")) for d in dfields]
    intensity=np.abs(field)**2
    d_intensities=[2*np.real(np.conjugate(field)*d) for d in derivative_fields]
    bins=pad//2
    pixels=intensity.reshape(size//bins,bins,size//bins,bins).sum((1,3))
    dpixels=[d.reshape(size//bins,bins,size//bins,bins).sum((1,3)) for d in d_intensities]
    p, dp=normalized_prob_and_jac(pixels,tuple(dpixels))
    # Append d/d(log brightness) = p.
    p = p.reshape(-1)
    return p, np.column_stack((dp.reshape(-1,3),p))


def mode_distribution(grid: int, h_waves: float,
                      offset: tuple[float,float]) -> tuple[np.ndarray,np.ndarray]:
    x,y,mask,u=pupil_data(grid)
    k=2*math.pi/LAMBDA
    ref=np.zeros((grid,grid),dtype=np.complex128)
    ref[mask]=np.exp(1j*2*math.pi*PHASE_REFERENCE_WAVES*u[mask])
    ref/=np.linalg.norm(ref)
    uc=np.zeros_like(u)
    uc[mask]=u[mask]-float(np.mean(u[mask]))
    tangent=1j*k*uc*ref
    e1=tangent/np.linalg.norm(tangent)
    modes=((ref+e1)/math.sqrt(2),(ref-e1)/math.sqrt(2))

    phase=2*math.pi*(PHASE_REFERENCE_WAVES+h_waves)*u + math.pi*(offset[0]*x+offset[1]*y)
    psi=np.zeros((grid,grid),dtype=np.complex128)
    psi[mask]=np.exp(1j*phase[mask])
    psi/=np.linalg.norm(psi)
    tangents=(1j*k*u*psi,1j*math.pi*x*psi,1j*math.pi*y*psi)
    amp=np.array([np.vdot(m,psi) for m in modes])
    d_amp=np.stack([[np.vdot(m,t) for m in modes] for t in tangents],axis=1)
    p2=np.abs(amp)**2
    dp2=2*np.real(np.conjugate(amp)[:,None]*d_amp)
    p=np.array([p2[0],p2[1],max(0.,1-float(p2.sum()))])
    dp=np.vstack((dp2,-dp2.sum(axis=0)))
    # Convert path derivative to wave derivative, then add log-brightness derivative.
    jac=np.column_stack((dp[:,0]*LAMBDA,dp[:,1:],p))
    return p,jac


def whitened_rows(p: np.ndarray, jac: np.ndarray, scale: float) -> np.ndarray:
    active=p>1e-14
    return math.sqrt(scale)*jac[active]/np.sqrt(p[active,None])


def profiled_fisher(camera: tuple[np.ndarray,np.ndarray],
                    mode: tuple[np.ndarray,np.ndarray], camera_fraction: float,
                    qfi: float,
                    include_focus_degeneracy: bool = False) -> dict:
    pc,jc=camera
    pm,jm=mode
    rows=[]
    if camera_fraction>0:
        rows.append(whitened_rows(pc,jc,camera_fraction))
    if camera_fraction<1:
        rows.append(whitened_rows(pm,jm,1-camera_fraction))
    design=np.vstack(rows)
    q=design[:,0]
    nuis=design[:,1:]
    if include_focus_degeneracy:
        nuis=np.column_stack((nuis,q.copy()))
    u,s,_=np.linalg.svd(nuis,full_matrices=False)
    tol=s[0]*1e-12 if s.size else 0
    rank=int(np.sum(s>tol))
    projection=u[:,:rank]@(u[:,:rank].T@q) if rank else np.zeros_like(q)
    residual=q-projection
    info=float(residual@residual)
    return {"efficient_fisher_h_waves_per_incident_photon":info,
            "qfi_fraction":info/qfi,
            "nuisance_rank":rank,"nuisance_singular_values":s.tolist()}


def qfi_h_waves(grid: int) -> float:
    _,_,mask,u=pupil_data(grid)
    variance=float(np.var(u[mask],dtype=np.float64))
    return 4*(2*math.pi)**2*variance


def main() -> None:
    output_rows=[]
    for grid,pad in ((128,4),(256,4),(128,8)):
        qfi=qfi_h_waves(grid)
        for h,offset in CASES:
            camera=camera_distribution(grid,pad,h,offset)
            mode3=mode_distribution(grid,h,offset)
            mode2=(mode3[0][:2],mode3[1][:2])
            profiles={"camera_only":profiled_fisher(camera,mode3,1.,qfi)}
            modes={}
            for name,m in (("two_port",mode2),("three_port",mode3)):
                scan=[]
                for fraction in ALLOCATIONS:
                    summary=profiled_fisher(camera,m,fraction,qfi)
                    summary["camera_photon_fraction"]=fraction
                    scan.append(summary)
                best=max(scan,key=lambda r:r["efficient_fisher_h_waves_per_incident_photon"])
                modes[name]={"allocation_sweep":scan,"best_allocation":best,
                             "mode_only":scan[0],"equal_split":scan[10]}
            # Exact no-focus-calibration null: add an unconstrained nuisance column
            # identical to curvature, making the profiled information zero.
            nulls={name:profiled_fisher(camera,m,.5,qfi,True)
                   for name,m in (("two_port",mode2),("three_port",mode3))}
            output_rows.append({"grid":grid,"fft_padding":pad,"h_waves":h,
                                "pointing_offset_pixels_xy":list(offset),
                                "qfi_h_waves_per_incident_photon":qfi,
                                "camera_only":profiles["camera_only"],
                                "hybrid":modes,"no_external_focus_calibration_null":nulls})

    output={
        "status":"simulated_equal_budget_hybrid_local_fisher",
        "model":{
            "source":"monochromatic on-axis point source",
            "phase_diversity_reference_waves":PHASE_REFERENCE_WAVES,
            "parameter_units":["h/lambda","pointing x/pixel","pointing y/pixel","log brightness"],
            "budget":"One incident photon per trial in expectation. Camera and mode branches receive complementary fractions of the same photon budget.",
            "mode_projector":"fixed balanced local two-mode projector plus optional observed complement outcome",
            "profiled_nuisance":"pointing x, pointing y, and unknown brightness via whitened Jacobian SVD",
            "hybrid":"independent simultaneous Poisson channels with common source parameters; Fisher matrices add through stacked weighted Jacobian rows",
        },
        "cases":output_rows,
        "limitations":[
            "Local Fisher analysis, not a finite-count joint reconstruction.",
            "Known source morphology, monochromatic response, no background, detector noise, optical loss, or aberrations.",
            "The ideal projector is not a physical mode-sorter design.",
            "The no-focus-calibration null duplicates the curvature column exactly and verifies structural non-identifiability, not focus tolerance.",
        ],
    }
    script=Path(__file__)
    output["script_sha256"]=hashlib.sha256(script.read_bytes()).hexdigest()
    dependency=ROOT/"analysis"/"crop_c03_two_mode_mismatch.py"
    output["dependencies_sha256"]={dependency.name:hashlib.sha256(dependency.read_bytes()).hexdigest()}
    target=ROOT/"results"/"crop"/"C03-hybrid-identifiability-001.json"
    target.write_text(json.dumps(output,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"result":str(target),"script_sha256":output["script_sha256"],
                      "cases":len(output_rows)},indent=2))


if __name__=="__main__":
    main()
