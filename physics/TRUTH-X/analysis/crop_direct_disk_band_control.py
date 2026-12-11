"""Direct finite-pixel broadband disk cross-check (no FFT interpolation)."""

import hashlib
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss

from crop_roi_fourier import RoiFourier
from crop_roi_spectral_reference import information


def disk_offsets(radius, nrad, naz):
    a, w = leggauss(nrad)
    for r, weight in zip(radius * np.sqrt((a + 1) / 2), w / 2):
        for angle in 2 * np.pi * np.arange(naz) / naz:
            yield 2 * r * np.array([np.cos(angle), np.sin(angle)]), weight / naz


def compute(side, radius, spectral_nodes, nrad, naz):
    a, wt = leggauss(spectral_nodes)
    waves = 550 + 50 * a
    wt /= waves
    wt /= wt.sum()
    probs, scores = [], []
    for wave, weight in zip(waves, wt):
        scale = 550 / wave
        op = RoiFourier(64, side, 4, 0.5 * scale)
        p = np.zeros(side**2)
        d = np.zeros((3, side**2))
        for shift, disk_weight in disk_offsets(radius, nrad, naz):
            pp, dd = op.evaluate(0.125 * scale, np.array([0.5, 0.5]) + shift)
            p += disk_weight * pp
            d += disk_weight * dd
        probs.append(weight * p)
        scores.append(weight * np.vstack((d[0] * scale, d[1:], p)))
    p = sum(probs)
    return dict(side=side, radius=radius, spectral_nodes=spectral_nodes, disk_nodes=[nrad,naz],
                capture=float(p.sum()), untagged=information(p, sum(scores)),
                tagged=information(np.concatenate(probs), np.concatenate(scores, axis=1)))


if __name__ == "__main__":
    src = Path(__file__).resolve()
    result = dict(status="simulated_direct_broadband_uniform_disk",
                  model="64² pupil, four midpoint samples per axis, +0.125 waves at 550 nm, "
                        "one incident photon in expectation, fixed detector and edge path; "
                        "known uniform disk radius and focus, unknown centroid and brightness",
                  script_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),
                  dependencies_sha256={s:hashlib.sha256(src.with_name(s).read_bytes()).hexdigest()
                                       for s in ("crop_roi_fourier.py","crop_roi_spectral_reference.py")},
                  results=[compute(side,r,n,4,8) for side in (10,16) for r in (0.4,1.0) for n in (1,5,9)])
    target=src.parents[1]/"results"/"crop"/"C04-direct-disk-band-control-001.json"
    target.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result["results"]))
