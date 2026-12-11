"""Coarse phase-diversity scan on a fixed physical Nyquist lattice."""

import hashlib
import json
from pathlib import Path

import numpy as np

from crop_roi_fourier import RoiFourier
from crop_roi_spectral_reference import information


def scan(side, sampling):
    model=RoiFourier(128,side,sampling)
    rows=[]
    for diversity in np.linspace(0,0.75,31):
        for offset in ((0,0),(.5,.5),(.875,.875)):
            p, d=model.evaluate(diversity,offset)
            # At zero residual, the second plane shares probabilities and
            # reverses only the defocus derivative. Common centroid and flux
            # scores are therefore orthogonal to the joint curvature score.
            joint=np.concatenate((p,p))/2
            plus=np.vstack((d,p))
            minus=plus.copy()
            minus[0]*=-1
            score=np.concatenate((plus,minus),axis=1)/2
            rows.append(dict(side=side, sampling=sampling, diversity_waves=float(diversity),
                             offset=offset,capture=float(p.sum()),info=information(joint,score)))
    return rows


if __name__=="__main__":
    src=Path(__file__).resolve()
    digest=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    rows=[r for s in (9,10,16) for p in (4,8) for r in scan(s,p)]
    worst=lambda s,p,h:min(r["info"] for r in rows if r["side"]==s and r["sampling"]==p and r["diversity_waves"]==h)
    peaks=[dict(side=s,sampling=p,**dict(zip(("info","diversity_waves"),max((worst(s,p,h),h)
            for h in np.linspace(0,0.75,31))))) for s in (9,10,16) for p in (4,8)]
    out=dict(status="simulated_balanced_defocus_sweep",rows=rows,peaks=peaks,
             model="known focus; monochromatic ideal point source; zero residual curvature; "
                   "equal photons in opposite diversity images; shared pointing and brightness",
             script_sha256=digest(src),
             dependencies_sha256={s:digest(src.with_name(s)) for s in
                                   ("crop_roi_fourier.py","crop_roi_spectral_reference.py")})
    (src.parents[1]/"results"/"crop"/"C04-diversity-scan-001.json").write_text(
        json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(peaks))
