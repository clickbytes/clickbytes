"""Mean-based Fisher lower bound with independent detector read noise."""

import hashlib
import json
from pathlib import Path

import numpy as np

from crop_roi_fourier import RoiFourier
from crop_roi_spectral_reference import information


def run(side, amp, photons, reads, read_noise, offset=(.875,.875)):
    model=RoiFourier(128,side,4)
    probs, gradients=[],[]
    for sign in (-1,1):
        p,d=model.evaluate(.02+sign*amp,offset)
        probs.append(p/2)
        gradients.append(np.vstack((d,p))/2)
    p=np.concatenate(probs)
    jac=np.concatenate(gradients,axis=1)
    effective_variance=p+reads*read_noise**2/photons
    return dict(side=side,diversity_waves=amp,photons=photons,reads_per_plane=reads,
                read_noise_e_rms=read_noise, information_lower_bound_per_incident_photon=
                information(effective_variance,jac))


if __name__=="__main__":
    src=Path(__file__).resolve()
    digest=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    rows=[run(s,a,n,k,r) for s in (10,16) for a in (.125,.475)
          for n in (1e3,1e5) for k in (1,100) for r in (0,1,3)]
    record=dict(status="analytical_mean_information_lower_bound_simulated_pixels",rows=rows,
                model="conditional on known focus and zero background; shared unknown centroid and "
                      "brightness; balanced diversity; matched point source; independent additive "
                      "zero-mean read noise at known variance; sum reads per plane. Report mean-score "
                      "information lower bound from projected Jacobian weighted by count variance. "
                      "This is not an exact Poisson-Gaussian likelihood or CRLB.",
                script_sha256=digest(src),
                dependencies_sha256={s:digest(src.with_name(s)) for s in
                                     ("crop_roi_fourier.py","crop_roi_spectral_reference.py")})
    (src.parents[1]/"results"/"crop"/"C04-read-noise-bound-001.json").write_text(
        json.dumps(record,indent=2)+"\n",encoding="utf-8")
