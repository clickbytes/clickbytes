"""Compare digital and ideal pre-read 2×2 binning at fixed crop extent."""

import hashlib
import json
from pathlib import Path

import numpy as np

from crop_roi_fourier import RoiFourier
from crop_roi_spectral_reference import information


def run(side, amp, photons, reads, noise):
    pupil=RoiFourier(128,side,4)
    probs, gradients=[],[]
    for sign in (-1,1):
        p,d=pupil.evaluate(.02+sign*amp,(.875,.875))
        probs.append(p/2)
        gradients.append(np.vstack((d,p))/2)
    p=np.stack(probs)
    j=np.stack(gradients,axis=1)
    merge=lambda v:v.reshape(*v.shape[:-1],side//2,2,side//2,2).sum(axis=(-1,-3)).reshape(*v.shape[:-1],-1)
    b=merge(p)
    k=merge(j)
    var=reads*noise**2/photons
    score=lambda v,g:information(v.ravel(),g.reshape(4,-1))
    return dict(side=side,diversity_waves=amp,photons=photons,reads_per_plane=reads,noise_e_rms=noise,
                fine=score(p+var,j), digital_bin=score(b+4*var,k), ideal_charge_bin=score(b+var,k))


if __name__=="__main__":
    src=Path(__file__).resolve()
    digest=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    out=dict(status="simulated_mean_information_binning_comparison",
             model="same field, same photons, balanced signed diversity, ideal point source, known focus, "
                   "unknown brightness and centroid; independent read noise on each conversion. "
                   "Ideal charge bins assume exactly one read per 2x2 group at the same noise. "
                   "Information is a mean-based lower bound under the stated noise model.",
             script_sha256=digest(src),
             dependencies_sha256={s:digest(src.with_name(s)) for s in
                                  ("crop_roi_fourier.py","crop_roi_spectral_reference.py")},
             rows=[run(s,a,n,k,r) for s in (10,16) for a in (.125,.475)
                   for n in (1000,100000) for k in (1,100) for r in (0,1,3)])
    (src.parents[1]/"results"/"crop"/"C04-binning-control-001.json").write_text(
        json.dumps(out,indent=2)+"\n",encoding="utf-8")
