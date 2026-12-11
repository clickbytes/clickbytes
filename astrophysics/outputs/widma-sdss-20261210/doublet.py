"""Measure two free [O III] centroids on original SDSS Legacy spectra."""
import hashlib
import time
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import pandas as pd
import requests
from astropy.io import fits
from scipy.optimize import least_squares
from catalog import CACHE
from sample import OUT

REST = np.array([4960.295, 5008.239])  # vacuum Angstrom
C = 299792.458


def fit_line(wave, flux, ivar, usable, expected):
    vel = C*np.log(wave/expected)
    keep = usable & (np.abs(vel)<850)
    v, y, w = vel[keep], flux[keep], np.sqrt(ivar[keep])
    if len(v)<14 or sum(abs(v)<160)<3 or sum(v < -400)<2 or sum(v > 400)<2:
        raise ValueError('pixels')
    level = np.median(y[abs(v)>350])
    initial = [level,0,max(.01,max(y[abs(v)<170])-level),0,100]
    def residual(p):
        return (p[0]+p[1]*v/850+p[2]*np.exp(-.5*((v-p[3])/p[4])**2)-y)*w
    fit = least_squares(residual,initial,bounds=([-np.inf,-np.inf,0,-330,28],
                                                  [np.inf,np.inf,np.inf,330,260]))
    if not fit.success or np.any(fit.active_mask):
        raise ValueError('fit_boundary')
    cov = np.linalg.inv(fit.jac.T@fit.jac)
    chi = np.sum(fit.fun**2)/(len(y)-5)
    scale = np.sqrt(max(1,chi))
    center = expected*np.exp(fit.x[3]/C)
    return center, center*np.sqrt(cov[3,3])*scale/C, fit.x[2]/(np.sqrt(cov[2,2])*scale), chi


def moment_center(wave,flux,usable,expected):
    """Alternative flux-weighted first moment on a complete fixed window."""
    v=C*np.log(wave/expected)
    core=abs(v)<=270
    wing=(abs(v)>420)&(abs(v)<750)&usable
    if not np.all(usable[core]) or sum(wing&(v>0))<3 or sum(wing&(v<0))<3:
        return np.nan
    slope,offset=np.polyfit(v[wing],flux[wing],1)
    weight=(flux[core]-slope*v[core]-offset)*np.gradient(wave)[core]
    return np.average(wave[core],weights=weight) if weight.sum()>0 else np.nan


def measure(row):
    tag = f'{row.plate:04d}-{row.mjd:05d}-{row.fiberid:04d}'
    url = f'https://data.sdss.org/sas/dr17/sdss/spectro/redux/26/spectra/lite/{row.plate:04d}/spec-{tag}.fits'
    local = OUT/'spectra'/f'{tag}.fits'
    path = local if local.is_file() else CACHE/'fingerprint-spectra'/f'{tag}.fits'
    out = dict(oid=str(row.oid),shell=row.shell,plate=row.plate,mjd=row.mjd,fiberid=row.fiberid,
               ra=row.ra,dec=row.dec,z=row.z,d4000=row.d4000,oxygen=row.oxygen,url=url)
    try:
        if not path.exists():
            for attempt in range(3):
                try:
                    resp=requests.get(url,timeout=(8,25))
                    resp.raise_for_status()
                    if not resp.content.startswith(b'SIMPLE  ='):
                        raise ValueError('download_nonfits')
                    path.write_bytes(resp.content)
                    break
                except requests.RequestException as err:
                    if attempt==2 or (err.response is not None and err.response.status_code==404):
                        raise
                    time.sleep(attempt+1)
        out['sha256']=hashlib.sha256(path.read_bytes()).hexdigest()
        with fits.open(path,memmap=False) as h:
            p=h[0].header
            if (p['PLATEID'],p['MJD'],p['FIBERID'])!=(row.plate,row.mjd,row.fiberid):
                raise ValueError('wrong_id')
            s=h['COADD'].data
            w=10.**s['loglam'].astype(float)
            iv=s['ivar'].astype(float)
            flux=s['flux'].astype(float)
            usable=(iv>0)&(s['and_mask']==0)&np.isfinite(flux)&np.isfinite(iv)
            for name,rest in zip(('blue','red'),REST):
                center,err,sn,chi=fit_line(w,flux,iv,usable,rest*(1+row.z))
                out.update({name:center,name+'_err':err,name+'_sn':sn,name+'_chi':chi})
                out[name+'_moment']=moment_center(w,flux,usable,rest*(1+row.z))
        a,b=out['blue'],out['red']
        q=(b-a)/(a+b)
        q0=(REST[1]-REST[0])/REST.sum()
        out['ppm']=1e6*(q/q0-1)
        am,bm=out['blue_moment'],out['red_moment']
        out['ppm_moment']=1e6*(((bm-am)/(bm+am))/q0-1)
        out['ppm_err']=2e6*np.hypot(b*out['blue_err'],a*out['red_err'])/((a+b)**2*q0)
        out['skyline']=int(min(abs(c-sky) for c in (a,b) for sky in (5578.89,5891.58,5897.56,6302.05))<6)
        out['status']='ok' if min(out['red_sn'],out['blue_sn'])>=5 and max(out['red_chi'],out['blue_chi'])<4 else 'quality'
    except (ValueError, KeyError, OSError, requests.RequestException, np.linalg.LinAlgError) as err:
        out['status']=str(err)[:135]
    return out


def main():
    (CACHE/'fingerprint-spectra').mkdir(parents=True,exist_ok=True)
    data=pd.read_csv(OUT/'galaktyki.csv.gz')
    rng=np.random.default_rng(411)
    eligible=data.loc[data.sn5007>=20].copy()
    eligible['draw']=rng.random(len(eligible))
    chosen=eligible.sort_values('draw').drop_duplicates(['shell','plate']).groupby('shell').head(40)
    assert len(chosen)==160
    with ThreadPoolExecutor(max_workers=8) as pool:
        results=list(pool.map(measure,chosen.sort_values(['shell','oid']).itertuples(index=False)))
    pd.DataFrame(results).to_csv(OUT/'dublety.csv',index=False,float_format='%.12g')
    print(pd.Series([r['status'] for r in results]).value_counts().to_string()[:2500])


if __name__=='__main__':
    main()
