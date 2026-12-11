"""Dev/holdout telemetry-gated hybrid allocation pilot."""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import numpy as np

from crop_c03_hybrid_identifiability import (
    mode_distribution,
    normalized_prob_and_jac,
    pupil_data,
    qfi_h_waves,
)

ROOT = Path(__file__).resolve().parents[1]
GRID = 128
PAD = 4
ALLOCATIONS = tuple(i / 20 for i in range(21))
ETA_CAMERA = 0.85
ETA_MODE_SCENARIOS = (0.30, 0.60)
TELEMETRY_SIGMA_H_WAVES = 0.10
TELEMETRY_SIGMA_POINTING_PIXEL = 0.10
THRESHOLD_SCALE = 0.25
GH_NODES = (-math.sqrt(3), 0.0, math.sqrt(3))
GH_WEIGHTS = (1/6, 2/3, 1/6)


def camera_distribution_ref(grid: int, pad: int, h_waves: float,
                            offset: tuple[float,float], reference_waves: float
                            ) -> tuple[np.ndarray,np.ndarray]:
    x,y,mask,u=pupil_data(grid)
    phase=2*math.pi*(reference_waves+h_waves)*u + math.pi*(offset[0]*x+offset[1]*y)
    field0=mask*np.exp(1j*phase)
    dfields=(1j*2*math.pi*u*field0,1j*math.pi*x*field0,1j*math.pi*y*field0)
    size=grid*pad
    field=np.fft.fftshift(np.fft.fft2(field0,s=(size,size),norm="ortho"))
    dfields_fft=[np.fft.fftshift(np.fft.fft2(d,s=(size,size),norm="ortho")) for d in dfields]
    intensity=np.abs(field)**2
    d_intensity=[2*np.real(np.conjugate(field)*d) for d in dfields_fft]
    bins=pad//2
    pixels=intensity.reshape(size//bins,bins,size//bins,bins).sum((1,3))
    dpixels=[d.reshape(size//bins,bins,size//bins,bins).sum((1,3)) for d in d_intensity]
    p,dp=normalized_prob_and_jac(pixels,tuple(dpixels))
    p=p.reshape(-1)
    return p,np.column_stack((dp.reshape(-1,3),p))


def build_grid(h_values: tuple[float,...], radii: tuple[float,...],
               angles: tuple[float,...], split: str) -> list[dict]:
    cases=[]
    for h in h_values:
        for rho in radii:
            for angle in angles:
                cases.append({"split":split,"h_waves":h,
                              "offset_pixels_xy":[rho*math.cos(angle),rho*math.sin(angle)],
                              "pointing_radius_pixel":rho,"angle_rad":angle})
    return cases


def telemetry_points(case: dict, order: int = 3) -> list[tuple[float,float,float,float,float]]:
    h=case["h_waves"]
    x,y=case["offset_pixels_xy"]
    raw_nodes,raw_weights=np.polynomial.hermite.hermgauss(order)
    nodes=tuple(float(v*math.sqrt(2)) for v in raw_nodes)
    weights=tuple(float(v/math.sqrt(math.pi)) for v in raw_weights)
    rows=[]
    for nh,wx in zip(nodes,weights):
        for nx,wy in zip(nodes,weights):
            for ny,wz in zip(nodes,weights):
                hh=h+TELEMETRY_SIGMA_H_WAVES*nh
                xx=x+TELEMETRY_SIGMA_POINTING_PIXEL*nx
                yy=y+TELEMETRY_SIGMA_POINTING_PIXEL*ny
                score=math.sqrt((hh/THRESHOLD_SCALE)**2+
                                (math.hypot(xx,yy)/THRESHOLD_SCALE)**2)
                rows.append((score,wx*wy*wz,hh,xx,yy))
    return rows


def whiten(p: np.ndarray,jac: np.ndarray,weight: float) -> np.ndarray:
    active=p>1e-14
    return math.sqrt(weight)*jac[active]/np.sqrt(p[active,None])


def efficient_fisher(camera: list[tuple[np.ndarray,np.ndarray,float]],
                     mode: tuple[np.ndarray,np.ndarray],fraction_camera: float,
                     eta_camera: float,eta_mode: float) -> float:
    pm,jm=mode
    chunks=[]
    if fraction_camera>0:
        for pc,jc,proportion in camera:
            chunks.append(whiten(pc,jc,fraction_camera*eta_camera*proportion))
    if fraction_camera<1:
        chunks.append(whiten(pm,jm,(1-fraction_camera)*eta_mode))
    if len(chunks)==1:
        design=chunks[0]
    else:
        design=np.vstack(chunks)
    target=design[:,0]
    nuisance=design[:,1:]
    u,s,_=np.linalg.svd(nuisance,full_matrices=False)
    tol=s[0]*1e-12 if s.size else 0
    rank=int(np.sum(s>tol))
    projection=u[:,:rank]@(u[:,:rank].T@target) if rank else np.zeros_like(target)
    residual=target-projection
    return max(0.,float(residual@residual))


def evaluate_scenes(cases: list[dict],eta_mode: float) -> list[dict]:
    out=[]
    for case in cases:
        h=case["h_waves"]
        offset=tuple(case["offset_pixels_xy"])
        camera=[
            (*camera_distribution_ref(GRID,PAD,h,offset,-0.125),.5),
            (*camera_distribution_ref(GRID,PAD,h,offset,+0.125),.5),
        ]
        single_camera=[(*camera_distribution_ref(GRID,PAD,h,offset,+0.125),1.)]
        mode=mode_distribution(GRID,h,offset)
        allocations=[efficient_fisher(camera,mode,f,ETA_CAMERA,eta_mode)
                     for f in ALLOCATIONS]
        cam=efficient_fisher(camera,mode,1.,ETA_CAMERA,eta_mode)
        single_cam=efficient_fisher(single_camera,mode,1.,ETA_CAMERA,eta_mode)
        mod=efficient_fisher(camera,mode,0.,ETA_CAMERA,eta_mode)
        oracle_i=int(np.argmax(allocations))
        out.append({**case,"camera_fisher":cam,"single_positive_diversity_camera_fisher":single_cam,"mode_fisher":mod,
                    "allocation_fisher":allocations,
                    "qfi_h_waves_per_incident_photon":qfi_h_waves(GRID),
                    "oracle_fraction_camera":ALLOCATIONS[oracle_i],
                    "oracle_fisher":allocations[oracle_i],
                    "telemetry":telemetry_points(case)})
    return out


def candidate_thresholds(dev_cases: list[dict]) -> list[float]:
    vals=sorted({row[0] for case in dev_cases for row in case["telemetry"]})
    return [-1.0]+[(a+b)/2 for a,b in zip(vals,vals[1:])]+[vals[-1]+1]


def tune_policy(dev_cases: list[dict]) -> dict:
    thresholds=candidate_thresholds(dev_cases)
    best=None
    for threshold in thresholds:
        total=0.
        n=0
        for case in dev_cases:
            expected=0.
            for score,w,*_ in case["telemetry"]:
                expected += w*(case["mode_fisher"] if score<=threshold else case["camera_fisher"])
            total+=expected
            n+=1
        row={"threshold":threshold,"mean_dev_fisher":total/n}
        if best is None or row["mean_dev_fisher"]>best["mean_dev_fisher"]+1e-14:
            best=row
    fixed=[]
    for i,f in enumerate(ALLOCATIONS):
        fixed.append((float(np.mean([c["allocation_fisher"][i] for c in dev_cases])),f))
    best_fixed=max(fixed)
    best["fixed_camera_fraction_dev_optimum"]=best_fixed[1]
    best["fixed_allocation_mean_dev_fisher"]=best_fixed[0]
    return best


def score_split(cases: list[dict],threshold: float,fixed_fraction: float,
                telemetry_order: int = 5) -> dict:
    ratios_cam=[]
    ratios_oracle=[]
    ratios_fixed=[]
    ratios_gate_fixed=[]
    ratios_gate_half=[]
    gate_qfi=[]
    fixed_qfi=[]
    half_qfi=[]
    oracle_qfi=[]
    gate_info=[]
    sum_gate=sum_camera=sum_oracle=sum_fixed=sum_half=0.
    camera_nulls=[]
    single_camera_nulls=[]
    false_mode=0.
    false_camera=0.
    switch_mass=0.
    mode_mass=0.
    for c in cases:
        expected_gate=0.
        pmode=0.
        target_mode=c["mode_fisher"]>c["camera_fisher"]
        telemetry=telemetry_points(c,telemetry_order)
        for score,w,*_ in telemetry:
            choose_mode=score<=threshold
            expected_gate += w*(c["mode_fisher"] if choose_mode else c["camera_fisher"])
            switch_mass += w
            if choose_mode:
                pmode+=w
                if not target_mode:
                    false_mode+=w
            elif target_mode:
                false_camera+=w
        fixed_i=min(range(len(ALLOCATIONS)),key=lambda i:abs(ALLOCATIONS[i]-fixed_fraction))
        fixed_fisher=c["allocation_fisher"][fixed_i]
        half_fisher=c["allocation_fisher"][10]
        qfi=c["qfi_h_waves_per_incident_photon"]
        sum_gate+=expected_gate
        sum_camera+=c["camera_fisher"]
        sum_oracle+=c["oracle_fisher"]
        sum_fixed+=fixed_fisher
        sum_half+=half_fisher
        if c["camera_fisher"] <= qfi*1e-10:
            camera_nulls.append({"h_waves":c["h_waves"],"pointing_offset_pixels_xy":c["offset_pixels_xy"],
                                 "balanced_camera_fisher":c["camera_fisher"],
                                 "single_positive_diversity_camera_fisher":c["single_positive_diversity_camera_fisher"]})
        if c["single_positive_diversity_camera_fisher"] <= qfi*1e-10:
            single_camera_nulls.append({"h_waves":c["h_waves"],"pointing_offset_pixels_xy":c["offset_pixels_xy"],
                                        "single_positive_diversity_camera_fisher":c["single_positive_diversity_camera_fisher"],
                                        "balanced_camera_fisher":c["camera_fisher"]})
        if c["camera_fisher"]>qfi*1e-10:
            ratios_cam.append(expected_gate/c["camera_fisher"])
            ratios_fixed.append(fixed_fisher/c["camera_fisher"])
        if c["oracle_fisher"]>qfi*1e-10:
            ratios_oracle.append(expected_gate/c["oracle_fisher"])
        if fixed_fisher>qfi*1e-10:
            ratios_gate_fixed.append(expected_gate/fixed_fisher)
        if half_fisher>qfi*1e-10:
            ratios_gate_half.append(expected_gate/half_fisher)
        gate_qfi.append(expected_gate/qfi)
        fixed_qfi.append(fixed_fisher/qfi)
        half_qfi.append(half_fisher/qfi)
        oracle_qfi.append(c["oracle_fisher"]/qfi)
        gate_info.append({"h_waves":c["h_waves"],"pointing_radius_pixel":c["pointing_radius_pixel"],
                          "mode_selected_probability":pmode,"gate_expected_fisher":expected_gate,
                          "camera_fisher":c["camera_fisher"],"fixed_allocation_fisher":fixed_fisher,
                          "equal_split_fisher":half_fisher,
                          "oracle_fisher":c["oracle_fisher"],
                          "qfi_h_waves_per_incident_photon":qfi,
                          "gate_over_camera":expected_gate/c["camera_fisher"] if c["camera_fisher"]>qfi*1e-10 else None,
                          "gate_over_oracle":expected_gate/c["oracle_fisher"] if c["oracle_fisher"]>qfi*1e-10 else None,
                          "gate_over_qfi":expected_gate/qfi,
                          "fixed_over_qfi":fixed_fisher/qfi,
                          "equal_split_over_qfi":half_fisher/qfi,
                          "oracle_over_qfi":c["oracle_fisher"]/qfi})
    return {
        "telemetry_quadrature_order":telemetry_order,
        "aggregate_gate_over_camera_ratio_of_sums":sum_gate/sum_camera if sum_camera>0 else None,
        "aggregate_gate_over_fixed_split_ratio_of_sums":sum_gate/sum_fixed if sum_fixed>0 else None,
        "aggregate_gate_over_equal_split_ratio_of_sums":sum_gate/sum_half if sum_half>0 else None,
        "aggregate_gate_over_oracle_ratio_of_sums":sum_gate/sum_oracle if sum_oracle>0 else None,
        "camera_local_null_cases":camera_nulls,
        "single_positive_diversity_camera_local_null_cases":single_camera_nulls,
        "gate_to_camera_ratio_defined_case_count":len(ratios_cam),
        "camera_baseline_below_qfi_1e-10_case_count":len(cases)-len(ratios_cam),
        "mean_gate_to_camera_ratio_where_defined":float(np.mean(ratios_cam)) if ratios_cam else None,
        "worst_gate_to_camera_ratio_where_defined":float(np.min(ratios_cam)) if ratios_cam else None,
        "mean_gate_to_oracle_ratio_where_defined":float(np.mean(ratios_oracle)) if ratios_oracle else None,
        "worst_gate_to_oracle_ratio_where_defined":float(np.min(ratios_oracle)) if ratios_oracle else None,
        "mean_gate_to_fixed_split_ratio_where_defined":float(np.mean(ratios_gate_fixed)) if ratios_gate_fixed else None,
        "mean_gate_to_equal_split_ratio_where_defined":float(np.mean(ratios_gate_half)) if ratios_gate_half else None,
        "mean_fixed_split_to_camera_ratio_where_defined":float(np.mean(ratios_fixed)) if ratios_fixed else None,
        "mean_gate_qfi_fraction":float(np.mean(gate_qfi)),
        "worst_gate_qfi_fraction":float(np.min(gate_qfi)),
        "mean_fixed_split_qfi_fraction":float(np.mean(fixed_qfi)),
        "worst_fixed_split_qfi_fraction":float(np.min(fixed_qfi)),
        "mean_equal_split_qfi_fraction":float(np.mean(half_qfi)),
        "worst_equal_split_qfi_fraction":float(np.min(half_qfi)),
        "mean_oracle_qfi_fraction":float(np.mean(oracle_qfi)),
        "worst_oracle_qfi_fraction":float(np.min(oracle_qfi)),
        "false_mode_switch_probability_per_scene_average":false_mode/len(cases),
        "false_camera_switch_probability_per_scene_average":false_camera/len(cases),
        "gate_metrics_by_scene":gate_info,
    }


def main() -> None:
    dev=build_grid((-0.5,-0.25,0.,0.25,0.5),(0.,.125,.25,.375,.5),(0.,math.pi/4),"development")
    holdout=build_grid((-.375,-.125,.125,.375),(.0625,.1875,.3125,.4375,.5625),
                       (0.,math.pi/6,math.pi/3),"holdout")
    scenarios=[]
    for eta_mode in ETA_MODE_SCENARIOS:
        dev_scored=evaluate_scenes(dev,eta_mode)
        hold_scored=evaluate_scenes(holdout,eta_mode)
        frozen=tune_policy(dev_scored)
        hold_result=score_split(hold_scored,frozen["threshold"],frozen["fixed_camera_fraction_dev_optimum"],9)
        quadrature_check=[score_split(hold_scored,frozen["threshold"],
                                      frozen["fixed_camera_fraction_dev_optimum"],order)
                          for order in (3,5,7,9)]
        scenarios.append({"mode_throughput":eta_mode,"camera_throughput":ETA_CAMERA,
                          "frozen_dev_policy":frozen,"holdout":hold_result,
                          "holdout_telemetry_quadrature_check":[
                              {"order":x["telemetry_quadrature_order"],
                               "aggregate_gate_over_camera_ratio_of_sums":x["aggregate_gate_over_camera_ratio_of_sums"],
                               "mean_gate_qfi_fraction":x["mean_gate_qfi_fraction"]}
                              for x in quadrature_check],
                          "development_scene_count":len(dev_scored),
                          "holdout_scene_count":len(hold_scored)})
    # Representative numerical convergence on three held-out states.
    convergence=[]
    for h,offset in ((0.,(0.,0.)),(.25,(.25,0.)),(.5,(.5,.5))):
        vals=[]
        for grid,pad in ((128,4),(256,4),(128,8)):
            camera=[
                (*camera_distribution_ref(grid,pad,h,offset,-0.125),.5),
                (*camera_distribution_ref(grid,pad,h,offset,+0.125),.5),
            ]
            mode=mode_distribution(grid,h,offset)
            fi=efficient_fisher(camera,mode,.5,ETA_CAMERA,.6)
            vals.append({"grid":grid,"pad":pad,"equal_split_fisher":fi})
        convergence.append({"h_waves":h,"offset_pixels_xy":list(offset),"values":vals})
    result={
        "status":"simulated_telemetry_gated_hybrid_dev_holdout",
        "policy":{
            "score":"sqrt((h_telemetry/0.25 wave)^2 + (pointing_radius_telemetry/0.25 pixel)^2)",
            "switch_rule":"Use mode-only branch when telemetry score <= dev-frozen threshold; otherwise camera-only.",
            "camera_branch":"Balanced +/-0.125 wave phase-diversity camera with half of its allocated photons on each plane.",
            "threshold_frozen_on":"development set only, maximizing expected mean efficient Fisher under deterministic telemetry quadrature.",
            "telemetry_noise":"independent Gaussian h sigma 0.10 waves and x/y sigma 0.10 pixel, integrated by 3-point Gauss-Hermite quadrature per axis (27 deterministic nodes).",
            "throughput":"Fixed branch efficiencies applied to expected Poisson information. No additional unmodeled throughput gain.",
        },
        "development_grid":{"h_waves":[-.5,-.25,0,.25,.5],"pointing_radii_pixels":[0,.125,.25,.375,.5],"angles_rad":[0,math.pi/4]},
        "holdout_grid":{"h_waves":[-.375,-.125,.125,.375],"pointing_radii_pixels":[.0625,.1875,.3125,.4375,.5625],"angles_rad":[0,math.pi/6,math.pi/3]},
        "scenarios":scenarios,
        "convergence_check":convergence,
        "limitations":[
            "Ideal point source, known morphology, known focus, monochromatic response, no background or detector noise.",
            "Telemetry noise is an explicitly constructed Gaussian model, not measured hardware telemetry.",
            "The mode readout is the ideal fixed projector, not physically demonstrated.",
            "Fisher is local and per incident photon; finite-count reconstruction and coverage are not evaluated.",
            "Oracle allocation uses true state and is an upper-bound comparator, not an implementable policy.",
        ],
    }
    script=Path(__file__)
    result["script_sha256"]=hashlib.sha256(script.read_bytes()).hexdigest()
    result["dependencies_sha256"]={
        "crop_c03_hybrid_identifiability.py":hashlib.sha256((ROOT/"analysis"/"crop_c03_hybrid_identifiability.py").read_bytes()).hexdigest()
    }
    target=ROOT/"results"/"crop"/"C03-telemetry-hybrid-001.json"
    target.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"result":str(target),"script_sha256":result["script_sha256"],
                      "scenario_summary":[{"eta_mode":s["mode_throughput"],
                                           "threshold":s["frozen_dev_policy"]["threshold"],
                                           "aggregate_gate_camera":s["holdout"]["aggregate_gate_over_camera_ratio_of_sums"],
                                           "holdout_mean_gate_qfi":s["holdout"]["mean_gate_qfi_fraction"],
                                           "holdout_worst_gate_qfi":s["holdout"]["worst_gate_qfi_fraction"]}
                                          for s in scenarios]},indent=2))


if __name__=="__main__":
    main()
