"""Compare even/odd Focus Center pixel grids over one common optical center."""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import numpy as np

LAMBDA = 550e-9
GRID = 128
DIV_WAVES = 0.125
ROOT = Path(__file__).resolve().parents[1]
OFFSETS = ((0., 0.), (.25, 0.), (.5, 0.), (.5, .5),
           (.125, .375), (.375, .625), (.75, .25), (.875, .875))


def frame(pad: int, offset: tuple[float, float]) -> tuple[np.ndarray, ...]:
    n = GRID
    c = (np.arange(n, dtype=np.float64) - (n-1)/2)/n
    x, y = np.meshgrid(c, c, indexing="xy")
    r2 = x*x+y*y
    pupil = r2 <= .25
    u = 4*r2
    k = 2*math.pi/LAMBDA
    # Fractional-bin Fourier sampling centers the pixel quadrature on the optical axis.
    sample_shift_bins = .5
    sampling_phase = -2*math.pi*(sample_shift_bins/pad)*(x+y)
    pointing_phase = math.pi*(offset[0]*x + offset[1]*y)
    phase = k*(DIV_WAVES*LAMBDA)*u + pointing_phase + sampling_phase
    field0 = pupil*np.exp(1j*phase)
    dfield0 = 1j*k*u*field0
    dfieldx0 = 1j*math.pi*x*field0
    dfieldy0 = 1j*math.pi*y*field0
    size = n*pad
    field = np.fft.fftshift(np.fft.fft2(field0, s=(size,size), norm="ortho"))
    dfield = np.fft.fftshift(np.fft.fft2(dfield0, s=(size,size), norm="ortho"))
    dfieldx = np.fft.fftshift(np.fft.fft2(dfieldx0, s=(size,size), norm="ortho"))
    dfieldy = np.fft.fftshift(np.fft.fft2(dfieldy0, s=(size,size), norm="ortho"))
    intensity = np.abs(field)**2
    dintensity = 2*np.real(np.conj(field)*dfield)
    dintensityx = 2*np.real(np.conj(field)*dfieldx)
    dintensityy = 2*np.real(np.conj(field)*dfieldy)
    total = float(intensity.sum(dtype=np.float64))
    dtotal = float(dintensity.sum(dtype=np.float64))
    p = intensity/total
    dp = (dintensity*total-intensity*dtotal)/total**2
    dpx = (dintensityx*total-intensity*float(dintensityx.sum(dtype=np.float64)))/total**2
    dpy = (dintensityy*total-intensity*float(dintensityy.sum(dtype=np.float64)))/total**2
    return p, dp, dpx, dpy


def detector_crop(arrays: tuple[np.ndarray,...], side_pixels: int, pad: int) -> tuple[np.ndarray,...]:
    samples_per_pixel = pad//2
    side_samples = side_pixels*samples_per_pixel
    center=arrays[0].shape[0]//2
    start=center-side_samples//2
    stop=start+side_samples
    output=[]
    for arr in arrays:
        arr=arr[start:stop,start:stop]
        output.append(arr.reshape(side_pixels,samples_per_pixel,side_pixels,samples_per_pixel).sum((1,3)))
    return tuple(output)


def fisher(p: np.ndarray, dp: np.ndarray) -> float:
    return float(np.sum(dp*dp/np.maximum(p,1e-300),dtype=np.float64))


def nuisance_fisher(arrays: tuple[np.ndarray,...]) -> float:
    p,dh,dx,dy=arrays
    derivs=np.stack((dh,dx,dy,p))
    weighted=derivs/np.sqrt(np.maximum(p,1e-300))[None,:,:]
    f=weighted.reshape(4,-1)@weighted.reshape(4,-1).T
    nuisance=f[1:,1:]
    return max(0.,float(f[0,0]-f[0,1:]@np.linalg.pinv(nuisance,rcond=1e-12)@f[1:,0]))


def main() -> None:
    rows=[]
    for pad in (4,8,16):
        for offset in OFFSETS:
            arrays=frame(pad,offset)
            for side in (8,9,10):
                cropped=detector_crop(arrays,side,pad)
                pc,dpc=cropped[0],cropped[1]
                # Use the largest full frame of matching parity on the same center.
                full_side = 255 if side % 2 else 256
                full_arrays=detector_crop(arrays,full_side,pad)
                pf,dpf=full_arrays[0],full_arrays[1]
                ref=fisher(pf,dpf)
                marginal_ref=nuisance_fisher(full_arrays)
                rows.append({
                    "fft_padding":pad,
                    "pupil_grid":GRID,
                    "offset_pixel_xy":list(offset),
                    "side_pixels":side,
                    "physical_crop_width_lambda_over_D":side*.5,
                    "pixel_quadrature_samples_per_axis":pad//2,
                    "retained_flux_fraction":float(pc.sum(dtype=np.float64)),
                    "fisher_fraction_of_centered_full_frame":fisher(pc,dpc)/ref,
                    "pointing_brightness_marginal_fraction":nuisance_fisher(cropped)/marginal_ref if marginal_ref>0 else None,
                })
    summary=[]
    for pad in (4,8,16):
        for side in (8,9,10):
            selection=[r for r in rows if r["fft_padding"]==pad and r["side_pixels"]==side]
            worst=min(selection,key=lambda r:r["fisher_fraction_of_centered_full_frame"])
            summary.append({"fft_padding":pad,"side_pixels":side,
                            "physical_width_lambda_over_D":side*.5,
                            "worst_offset_pixel_xy":worst["offset_pixel_xy"],
                            "worst_information_fraction":worst["fisher_fraction_of_centered_full_frame"],
                            "worst_flux_fraction":min(r["retained_flux_fraction"] for r in selection)})
    result={"status":"simulated_cpu_centered_pixel_parity",
            "model":{"wavelength_nm":550,"pupil_grid":GRID,
                     "phase_diversity_edge_waves":DIV_WAVES,
                     "source":"monochromatic on-axis point source with stated sensor registration",
                     "pixel_pitch_lambda_over_D":.5,
                     "sampling":"fractional Fourier-bin shift by half a fine sample; sum detector-cell quadrature samples",
                     "full_frame_reference":"largest 255x255 odd or 256x256 even frame, matched to sensor parity and common optical center"},
            "offsets_pixel_xy":[list(o) for o in OFFSETS],
            "rows":rows,"worst_offset_summary":summary,
            "limitations":["Known source brightness and position offset per evaluated case.",
                           "Ideal Poisson counts, no background, read noise, neighbors, aberrations, or chromatic response.",
                           "Finite reference frame clips far Airy wings; reference is matched between pixel parity cases.",
                           "Not a nuisance-marginalized instrument design result."]}
    result["script_sha256"]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    target=ROOT/"results"/"crop"/"C04-pixel-parity-run-001.json"
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"result":str(target),"script_sha256":result["script_sha256"],
                      "worst_offset_summary":summary},indent=2))


if __name__=="__main__":
    main()
