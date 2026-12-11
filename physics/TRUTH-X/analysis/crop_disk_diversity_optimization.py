"""Broadband phase-diversity optimization for resolved uniform disks."""

from __future__ import annotations

import hashlib
import json
import math
from functools import lru_cache
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss

from crop_roi_fourier import RoiFourier
from crop_roi_spectral_reference import information

ROOT=Path(__file__).resolve().parents[1]
LAMBDA_REF_NM=550.
PITCH_REF=.5
DEFOCUS_GRID=(.125,.25,.375,.475,.575,.7)
RADIUS_CASES=(0.,.4,1.)
WIDTHS=(10,16)
DEV_OFFSETS=((0.,0.),)
HOLDOUT_OFFSETS=((.25,0.),(.5,.5))
SPECTRAL_NODES=3
DISK_QUADRATURE=(2,8)
FINE_PIXEL_SAMPLES=4


@lru_cache(maxsize=64)
def operator(side:int,wavelength_nm:float)->RoiFourier:
    # Pixel pitch is fixed physically at 0.5 lambda_ref/D.
    pitch=PITCH_REF*LAMBDA_REF_NM/wavelength_nm
    return RoiFourier(64,side,FINE_PIXEL_SAMPLES,pitch)


def spectral_grid(order:int)->tuple[np.ndarray,np.ndarray]:
    x,w=leggauss(order)
    waves=LAMBDA_REF_NM+50*x
    # Flat AB F_nu gives photon weighting proportional to 1/lambda.
    weights=w/waves
    weights/=weights.sum()
    return waves,weights


def disk_offsets(radius_lambda_ref_over_D:float,nrad:int,naz:int):
    if radius_lambda_ref_over_D==0:
        yield (0.,0.),1.
        return
    nodes,weights=leggauss(nrad)
    for r,w in zip(radius_lambda_ref_over_D*np.sqrt((nodes+1)/2),weights/2):
        for angle in 2*np.pi*np.arange(naz)/naz:
            yield (2*r*math.cos(angle),2*r*math.sin(angle)),w/naz


def plane_distribution(side:int,radius:float,diversity_waves:float,sign:int,
                       offset:tuple[float,float],spectral_order:int,
                       disk_nodes:tuple[int,int])->tuple[np.ndarray,np.ndarray,float]:
    waves,weights=spectral_grid(spectral_order)
    p_band=np.zeros(side*side,dtype=np.float64)
    jac_band=np.zeros((4,side*side),dtype=np.float64)
    nr,na=disk_nodes
    for wave,sw in zip(waves,weights):
        scale=LAMBDA_REF_NM/wave
        op=operator(side,float(wave))
        p_wave=np.zeros(side*side)
        d_wave=np.zeros((3,side*side))
        for (dx,dy),weight in disk_offsets(radius,nr,na):
            p,d=op.evaluate((sign*diversity_waves)*scale,
                            (offset[0]+dx,offset[1]+dy))
            p_wave+=weight*p
            d_wave+=weight*d
        p_band+=sw*p_wave
        jac_band[0]+=sw*d_wave[0]*scale # shared physical edge path in 550 nm waves
        jac_band[1]+=sw*d_wave[1]
        jac_band[2]+=sw*d_wave[2]
    jac_band[3]=p_band # unknown log brightness
    return p_band,jac_band,float(p_band.sum())


def design_information(side:int,radius:float,diversity:float,offset:tuple[float,float],
                       signs:tuple[int,...],spectral_order:int,
                       disk_nodes:tuple[int,int])->dict:
    shares=[1/len(signs)]*len(signs)
    probs=[];scores=[];capture=0.
    for sign,share in zip(signs,shares):
        p,jac,flux=plane_distribution(side,radius,diversity,sign,offset,
                                      spectral_order,disk_nodes)
        probs.append(share*p)
        scores.append(share*jac)
        capture+=share*flux
    p_all=np.concatenate(probs)
    jac_all=np.concatenate(scores,axis=1)
    # h, centroid x/y, log brightness are joint unknowns. Known focus and radius.
    info=information(p_all,jac_all)
     # Uniform circular pupil u=4r^2 has Var(u)=1/12.
    qfi=4*(2*math.pi)**2/12
    return {"profiled_fisher_h550_waves_per_incident_photon":info,
            "fraction_of_point_source_qfi_reference":info/qfi,
            "captured_flux_fraction":capture,
            "point_source_qfi_reference_h550_waves_per_incident_photon":qfi}


def evaluate(cases:list[dict],spectral_order:int,disk_nodes:tuple[int,int])->list[dict]:
    out=[]
    for case in cases:
        choices=[]
        for d in DEFOCUS_GRID:
            single=design_information(case["side"],case["radius"],d,case["offset"],(1,),
                                      spectral_order,disk_nodes)
            balanced=design_information(case["side"],case["radius"],d,case["offset"],(1,-1),
                                        spectral_order,disk_nodes)
            choices.append({"diversity_lambda_ref":d,"single_plus":single,
                            "balanced_pm_equal_photons":balanced})
        out.append({**case,"choices":choices})
    return out


def summarize(dev:list[dict],hold:list[dict])->dict:
    summary={}
    for design in ("single_plus","balanced_pm_equal_photons"):
        dev_means=[]
        for i,d in enumerate(DEFOCUS_GRID):
            values=[c["choices"][i][design]["fraction_of_point_source_qfi_reference"] for c in dev]
            dev_means.append(float(np.mean(values)))
        fixed_i=int(np.argmax(dev_means))
        per_case=[]
        for case in hold:
            values=[x[design]["profiled_fisher_h550_waves_per_incident_photon"]
                    for x in case["choices"]]
            i=int(np.argmax(values))
            per_case.append({"side_pixels":case["side"],"radius_lambda_ref_over_D":case["radius"],
                             "offset_pixels_xy":list(case["offset"]),
                             "fixed_setting_lambda_ref":DEFOCUS_GRID[fixed_i],
                             "fixed_information":values[fixed_i],
                             "oracle_setting_lambda_ref":DEFOCUS_GRID[i],
                             "oracle_information":values[i],
                             "fixed_over_oracle":values[fixed_i]/values[i] if values[i]>0 else None})
        summary[design]={
            "development_mean_fraction_of_point_source_qfi_reference_by_setting":dict(zip(map(str,DEFOCUS_GRID),dev_means)),
            "development_frozen_common_setting_lambda_ref":DEFOCUS_GRID[fixed_i],
            "holdout_ratio_of_summed_fixed_to_oracle_fisher":float(
                sum(x["fixed_information"] for x in per_case)/sum(x["oracle_information"] for x in per_case)),
            "holdout_mean_fixed_over_oracle":float(np.mean([x["fixed_over_oracle"] for x in per_case])),
            "holdout_worst_fixed_over_oracle":float(min(x["fixed_over_oracle"] for x in per_case)),
            "holdout_cases":per_case,
        }
    return summary


def main()->None:
    dev=[{"split":"development","side":side,"radius":radius,"offset":offset}
         for side in WIDTHS for radius in RADIUS_CASES for offset in DEV_OFFSETS]
    hold=[{"split":"holdout","side":side,"radius":radius,"offset":offset}
          for side in WIDTHS for radius in RADIUS_CASES for offset in HOLDOUT_OFFSETS]
    dev_eval=evaluate(dev,SPECTRAL_NODES,DISK_QUADRATURE)
    hold_eval=evaluate(hold,SPECTRAL_NODES,DISK_QUADRATURE)
    score=summarize(dev_eval,hold_eval)

    # Refine the development-frozen balanced setting at one off-axis point
    # for each width and source radius using denser spectral/disk quadrature.
    d_refine=score["balanced_pm_equal_photons"]["development_frozen_common_setting_lambda_ref"]
    refine=[]
    for radius in RADIUS_CASES:
        for side in WIDTHS:
            offset=(.5,.5)
            coarse=design_information(side,radius,d_refine,offset,(1,-1),3,(2,8))
            spectral_fine=design_information(side,radius,d_refine,offset,(1,-1),9,(2,8))
            disk_fine=design_information(side,radius,d_refine,offset,(1,-1),3,(8,16))
            refine.append({"side":side,"radius":radius,"diversity":d_refine,"offset":list(offset),
                           "coarse_spectral_disk":{"spectral":3,"disk":[2,8]},
                           "coarse":coarse,"spectral_fine":{"spectral":9,"disk":[2,8]},
                           "spectral_result":spectral_fine,"disk_fine":{"spectral":3,"disk":[8,16]},
                           "disk_result":disk_fine})
    result={
        "status":"simulated_broadband_disk_phase_diversity_optimization",
        "model":{
            "source":"incoherent uniform-brightness angular disk; point source is radius zero",
            "radii_lambda_ref_over_D":list(RADIUS_CASES),
            "reference_wavelength_nm":LAMBDA_REF_NM,
            "spectrum":"flat AB F_nu over 500-600 nm; photon weights proportional to 1/lambda",
            "detector":"RoiFourier finite square crop, fixed physical pitch 0.5 lambda_ref/D, four subpixel samples/axis",
            "actuator":"fixed physical edge-path diversity W=lambda_ref*diversity; wavelength-dependent waves W/lambda",
            "diversity_grid_lambda_ref":[*DEFOCUS_GRID],
            "observation":"single +diversity or balanced +/- with equal photons; one incident photon total",
            "nuisance":"unknown shared centroid x/y and log brightness; focus and disk radius known",
            "likelihood":"broadband intensities summed before Poisson Fisher; wavelength untagged",
        },
        "development":{"grid":{"offsets":[list(x) for x in DEV_OFFSETS],"radii":list(RADIUS_CASES),"widths_px":list(WIDTHS)},
                       "cases":dev_eval},
        "holdout":{"grid":{"offsets":[list(x) for x in HOLDOUT_OFFSETS],"radii":list(RADIUS_CASES),"widths_px":list(WIDTHS)},
                   "cases":hold_eval},
        "frozen_vs_oracle":score,
        "quadrature_refinement":refine,
        "limitations":[
            "Known disk radius, focus reference, and monochromatic pupil response at each spectral node.",
            "Point-source pure-state QFI is only a shared normalization reference, not the exact quantum bound for an incoherent extended disk.",
            "Local Fisher precision only; no finite-count estimator or coverage.",
            "Uniform disk is not a limb-darkened or variable stellar atmosphere.",
            "No read noise, detector background, aberration, material loss, or physical actuator limits.",
        ],
    }
    source=Path(__file__)
    result["script_sha256"]=hashlib.sha256(source.read_bytes()).hexdigest()
    result["dependencies_sha256"]={
        "crop_roi_fourier.py":hashlib.sha256((ROOT/"analysis"/"crop_roi_fourier.py").read_bytes()).hexdigest(),
        "crop_roi_spectral_reference.py":hashlib.sha256((ROOT/"analysis"/"crop_roi_spectral_reference.py").read_bytes()).hexdigest(),
    }
    dest=ROOT/"results"/"crop"/"C04-disk-diversity-optimization-001.json"
    dest.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"result":str(dest),"script_sha256":result["script_sha256"],
                      "summary":{k:{"fixed":v["development_frozen_common_setting_lambda_ref"],
                                    "holdout_mean_fixed_over_oracle":v["holdout_mean_fixed_over_oracle"],
                                    "holdout_worst_fixed_over_oracle":v["holdout_worst_fixed_over_oracle"]}
                                for k,v in score.items()}},indent=2))


if __name__=="__main__":
    main()
