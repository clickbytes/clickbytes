"""Finite-mismatch study for a fixed, locally matched two-mode projector.

The mode projector is an ideal mathematical comparator. It is not a physical
mode-sorter design or an instrument feasibility claim.
"""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
LAMBDA = 550e-9
PAD = 4
PHASE_REFERENCE_WAVES = 0.125
OFFSETS = ((0., 0.), (.1, 0.), (.25, 0.), (.5, 0.), (.25, .25))
H_WAVES = (-.5, -.25, -.1, 0., .1, .25, .5)


def build_modes(grid: int) -> tuple[np.ndarray, np.ndarray, float, np.ndarray, np.ndarray]:
    coord = (np.arange(grid, dtype=np.float64) - (grid-1)/2)/grid
    x, y = np.meshgrid(coord, coord, indexing="xy")
    r2 = x*x+y*y
    mask = r2 <= .25
    u = 4*r2
    k = 2*math.pi/LAMBDA
    psi = np.zeros((grid,grid),dtype=np.complex128)
    psi[mask] = np.exp(2j*math.pi*PHASE_REFERENCE_WAVES*u[mask])
    psi /= np.linalg.norm(psi)
    uc = np.zeros_like(u)
    uc[mask] = u[mask]-float(np.mean(u[mask]))
    tangent = 1j*k*uc*psi
    alpha = float(np.linalg.norm(tangent))
    e1 = tangent/alpha
    plus = (psi+e1)/math.sqrt(2)
    minus = (psi-e1)/math.sqrt(2)
    return psi, u, alpha, plus, minus


def state_and_tangent(grid: int, h_waves: float,
                      offset: tuple[float,float]) -> tuple[np.ndarray,np.ndarray,float]:
    coord = (np.arange(grid,dtype=np.float64)-(grid-1)/2)/grid
    x,y=np.meshgrid(coord,coord,indexing="xy")
    r2=x*x+y*y
    mask=r2<=.25
    u=4*r2
    k=2*math.pi/LAMBDA
    phase=2*math.pi*(PHASE_REFERENCE_WAVES+h_waves)*u + math.pi*(offset[0]*x+offset[1]*y)
    psi=np.zeros((grid,grid),dtype=np.complex128)
    psi[mask]=np.exp(1j*phase[mask])
    psi/=np.linalg.norm(psi)
    tangent=1j*k*u*psi
    return psi,tangent,k


def mode_probabilities(grid: int, h_waves: float, offset: tuple[float,float],
                       modes: tuple[np.ndarray,np.ndarray]) -> tuple[np.ndarray,np.ndarray]:
    psi,tangent,_=state_and_tangent(grid,h_waves,offset)
    amps=np.array([np.vdot(m,psi) for m in modes],dtype=np.complex128)
    damps=np.array([np.vdot(m,tangent) for m in modes],dtype=np.complex128)
    p2=np.abs(amps)**2
    dp2=2*np.real(np.conjugate(amps)*damps)
    pcomp=max(0.,float(1-p2.sum()))
    dpcomp=float(-dp2.sum())
    return np.array([p2[0],p2[1],pcomp]),np.array([dp2[0],dp2[1],dpcomp])


def direct_image_fisher(grid: int, h_waves: float,
                        offset: tuple[float,float]) -> float:
    psi,u,_,_,_=build_modes(grid)
    coord=(np.arange(grid,dtype=np.float64)-(grid-1)/2)/grid
    x,y=np.meshgrid(coord,coord,indexing="xy")
    r2=x*x+y*y
    mask=r2<=.25
    k=2*math.pi/LAMBDA
    phase=2*math.pi*(PHASE_REFERENCE_WAVES+h_waves)*(4*r2)+math.pi*(offset[0]*x+offset[1]*y)
    field0=mask*np.exp(1j*phase)
    dfield0=1j*k*(4*r2)*field0
    size=grid*PAD
    field=np.fft.fftshift(np.fft.fft2(field0,s=(size,size),norm="ortho"))
    dfield=np.fft.fftshift(np.fft.fft2(dfield0,s=(size,size),norm="ortho"))
    intensity=np.abs(field)**2
    dintensity=2*np.real(np.conjugate(field)*dfield)
    total=float(intensity.sum(dtype=np.float64))
    dtotal=float(dintensity.sum(dtype=np.float64))
    p=intensity/total
    dp=(dintensity*total-intensity*dtotal)/(total*total)
    b=PAD//2
    pix=p.reshape(size//b,b,size//b,b).sum((1,3))
    dpix=dp.reshape(size//b,b,size//b,b).sum((1,3))
    valid=pix>1e-14
    return float(np.sum(dpix[valid]**2/pix[valid],dtype=np.float64))


def fisher(p: np.ndarray, dp: np.ndarray, subset: slice | None = None) -> float:
    if subset is not None:
        p,dp=p[subset],dp[subset]
    valid=p>1e-14
    return float(np.sum(dp[valid]**2/p[valid],dtype=np.float64))


def main() -> None:
    results=[]
    for grid in (128,256):
        _,u,alpha,mode_plus,mode_minus=build_modes(grid)
        qfi=4*alpha**2
        rows=[]
        for offset in OFFSETS:
            for h in H_WAVES:
                p,dp=mode_probabilities(grid,h,offset,(mode_plus,mode_minus))
                f_all=fisher(p,dp)
                f_two=fisher(p,dp,slice(0,2))
                f_camera=direct_image_fisher(grid,h,offset)
                rows.append({
                    "h_waves_from_reference":h,
                    "pointing_offset_pixels_xy":list(offset),
                    "mode_probabilities_plus_minus_complement":p.tolist(),
                    "probability_sum":float(p.sum()),
                    "mode_fisher_with_complement_per_input_photon_inv_m2":f_all,
                    "mode_fisher_two_ports_only_poisson_per_input_photon_inv_m2":f_two,
                    "pure_state_qfi_per_input_photon_inv_m2":qfi,
                    "mode_efficiency_fraction_of_qfi":f_all/qfi,
                    "two_port_efficiency_fraction_of_qfi":f_two/qfi,
                    "direct_image_fisher_per_input_photon_inv_m2":f_camera,
                    "throughput_ratio_break_even_mode_vs_camera_with_complement":f_camera/f_all if f_all>0 else None,
                    "throughput_ratio_break_even_two_port_only":f_camera/f_two if f_two>0 else None,
                })
        results.append({"pupil_grid":grid,"qfi_per_input_photon_inv_m2":qfi,"rows":rows})

    grid=128
    modes=build_modes(grid)[3:]
    selected=[]
    for h,offset in ((0.,(0.,0.)),(.25,(.25,0.)),(.5,(.5,.5))):
        p,analytic=mode_probabilities(grid,h,offset,modes)
        step=1e-5
        pp,_=mode_probabilities(grid,h+step,offset,modes)
        pm,_=mode_probabilities(grid,h-step,offset,modes)
        finite=(pp-pm)/(2*step*LAMBDA)
        selected.append({"h_waves":h,"offset_pixels_xy":list(offset),
                         "relative_l2_probability_derivative_error":
                             float(np.linalg.norm(finite-analytic)/max(np.linalg.norm(analytic),1e-300)),
                         "analytic_three_port_fisher":fisher(p,analytic),
                         "finite_difference_three_port_fisher":fisher(p,finite)})

    output={
        "status":"simulated_fixed_local_projector_mismatch_sweep",
        "model":{
            "source":"monochromatic on-axis point source",
            "pupil":"uniform unobstructed circular aperture",
            "wavelength_nm":550,
            "reference_edge_waves":PHASE_REFERENCE_WAVES,
            "parameter":"residual h/lambda around the reference; identical focus error adds to h",
            "pointing":"pupil tilt in Nyquist detector-pixel units",
            "modes":"fixed balanced projectors built at h=0 and zero pointing from reference state and its normalized orthogonal curvature tangent",
            "photon_budget":"one incident photon per normalized scene; Fisher scales linearly with incident photons and detection throughput",
            "complement":"explicit third orthogonal outcome; two-port-only result treats its photons as unobserved loss",
        },
        "results":results,
        "finite_difference_check":{"grid":grid,"step_waves":1e-5,"cases":selected},
        "interpretation_limits":[
            "The projector is an ideal local mathematical measurement, not a physical mode-sorter design.",
            "The fixed basis is matched to a known pupil/reference wavefront; reference mismatch lowers information.",
            "Complement probability is included as an observed category in the three-port result. If unobserved, use the separate two-port-only Poisson Fisher value.",
            "Break-even throughput ratio is Fisher_camera/Fisher_mode for equal incident photons. A mode throughput must exceed this ratio times camera throughput to win locally.",
            "No extended source, background, read noise, aberrations, bandwidth, finite-rate estimator, or physical mode sorter is modeled.",
        ],
    }
    script=Path(__file__)
    output["script_sha256"]=hashlib.sha256(script.read_bytes()).hexdigest()
    target=ROOT/"results"/"crop"/"C03-two-mode-mismatch-001.json"
    target.write_text(json.dumps(output,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"result":str(target),"script_sha256":output["script_sha256"],
                      "cases":sum(len(r["rows"]) for r in results),
                      "derivative_check":selected},indent=2))


if __name__=="__main__":
    main()
