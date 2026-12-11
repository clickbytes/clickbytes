"""Independent direct-ROI point-source broadband reference."""

import hashlib
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss

from crop_roi_fourier import RoiFourier


def information(p, jac):
    a = jac / np.sqrt(p)
    nuisance = a[1:].T
    fitted = nuisance @ np.linalg.lstsq(nuisance, a[0], rcond=1e-12)[0]
    return float(np.linalg.norm(a[0] - fitted)**2)


def run(side, order, spectral_slope=0.0, signs=(1,), residual_waves=0.0, allocation=None):
    nodes, weights = leggauss(order)
    waves = 550 + 50 * nodes
    weights = weights / waves * (waves / 550)**spectral_slope
    weights /= weights.sum()
    slope = np.log(waves / 550)
    slope -= weights @ slope
    all_probs, all_scores, band_probs, band_scores = [], [], [], []
    operators = [RoiFourier(128, side, 8, 0.5 * 550 / wavelength) for wavelength in waves]
    if allocation is None:
        allocation = tuple([1 / len(signs)] * len(signs))
    for sign, share in zip(signs, allocation):
        probs, scores = [], []
        for wavelength, weight, spectral_score, operator in zip(waves, weights, slope, operators):
            scale = 550 / wavelength
            p, d = operator.evaluate((sign * 0.125 + residual_waves) * scale, (0.5, 0.5))
            exposure_weight = weight * share
            probs.append(exposure_weight * p)
            scores.append(exposure_weight * np.vstack((d[0] * scale, d[1:], p, spectral_score * p)))
        all_probs.extend(probs)
        all_scores.extend(scores)
        band_probs.append(np.sum(probs, axis=0))
        band_scores.append(np.sum(scores, axis=0))
    p, dc = np.concatenate(band_probs), np.concatenate(band_scores, axis=1)
    return dict(side=side, nodes=order, captured=float(p.sum()),
                spectral_slope=spectral_slope, signs=signs,
                residual_waves=residual_waves, allocation=allocation,
                untagged=information(p, dc[:-1]),
                tagged=information(np.concatenate(all_probs), np.concatenate(all_scores, axis=1)[:-1]),
                untagged_free_slope=information(p, dc),
                tagged_free_slope=information(np.concatenate(all_probs), np.concatenate(all_scores, axis=1)))


if __name__ == "__main__":
    source = Path(__file__)
    dependency = source.with_name("crop_roi_fourier.py")
    output = dict(
        status="simulated_direct_roi_broadband_point_source",
        model="128 pupil grid; 8 midpoint samples per detector axis; 500–600 nm flat AB; "
              "known focus and spectrum; unknown shared pointing and log brightness; "
              "curvature measured in waves at 550 nm; one incident photon in expectation",
        script_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        dependency_sha256=hashlib.sha256(dependency.read_bytes()).hexdigest(),
        results=[run(side, nodes) for side in (9,10,16) for nodes in (1,5,9,17)],
        color_nuisance_control=[run(side, 17, slope, signs) for side in (9,10,16)
                                for slope in (-2,0,2) for signs in ((1,), (1,-1))],
        color_mismatch_control=[run(10,17,signs=(1,-1),residual_waves=h,allocation=alloc)
                                for h in (0,0.02,0.05,0.10)
                                for alloc in ((0.5,0.5),(0.6,0.4))],
    )
    target=source.resolve().parents[1]/"results"/"crop"/"C04-direct-roi-spectral-reference-001.json"
    target.write_text(json.dumps(output,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(output["results"]))
