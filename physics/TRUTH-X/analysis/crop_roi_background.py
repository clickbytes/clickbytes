"""Paired image crop pilot with an unknown uniform Poisson background."""

import hashlib
import json
from pathlib import Path

import numpy as np

from crop_roi_fourier import RoiFourier
from crop_roi_spectral_reference import information


def measure(side, offset, density, h=.02, diversity=.125):
    pupil = RoiFourier(128, side, 8)
    probs, gradients = [], []
    for sign in (-1, 1):
        source, d_source = pupil.evaluate(h + sign * diversity, offset)
        probs.append((source + density) / 2)
        gradients.append(np.vstack((d_source, source, np.ones_like(source))) / 2)
    p = np.concatenate(probs)
    derivative = np.concatenate(gradients, axis=1)
    return dict(pixels=side, offset=offset, diversity_waves=diversity,
                background_per_pixel_per_incident_photon=density,
                expected_background_per_incident_photon=density * side**2,
                information_known_background=information(p, derivative[:-1]),
                information_unknown_background=information(p, derivative))


if __name__ == "__main__":
    src = Path(__file__).resolve()
    deps = ("crop_roi_fourier.py", "crop_roi_spectral_reference.py")
    data = dict(
        status="simulated_local_paired_uniform_background_control",
        model="point source, 550 nm, h=0.02 waves, focus known, equal ±0.125-wave diversity, "
              "unknown shared brightness and pointing, optional uniform shared Poisson background level, "
              "one incident source photon in expectation",
        script_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),
        dependencies_sha256={s:hashlib.sha256(src.with_name(s).read_bytes()).hexdigest() for s in deps},
        rows=[measure(side, offset, b) for side in (9,10,16) for offset in ((0.,0.),(.5,.5))
              for b in (0,1e-5,1e-4,1e-3,1e-2)],
        stronger_diversity=[measure(side,offset,b,diversity=a)
                            for side in (10,16) for offset in ((.5,.5),(.875,.875))
                            for b in (0,1e-3,1e-2) for a in (.125,.375,.475,.575)])
    target=src.parents[1]/"results"/"crop"/"C04-paired-uniform-background-001.json"
    target.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
