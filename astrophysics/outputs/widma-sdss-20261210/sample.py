"""Rebuild the galaxy-level data from two pinned public FITS files."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from catalog import read_archive, load_sample

OUT = Path(__file__).resolve().parent
EDGES = [0.02, 0.06, 0.10, 0.14, 0.22]


def main():
    sample = load_sample()
    d, sources = read_archive()
    # Join the exact spectrum already selected by the B0 deduplication rule.
    keys = ['plate', 'mjd', 'fiberid']
    targets = pd.DataFrame(dict(plate=sample['plates'], mjd=sample['mjd'], fiberid=sample['fiber'],
                                oid=sample['ids'], fold=sample['fold'], oxygen=sample['y']))
    cols = keys + ['objid','ra','dec','z','d4000','d4000_err','lgm_tot_p50','petror50_r',
                   'modelmag_r','extinction_r','oiii_5007_flux','oiii_5007_flux_err',
                   'h_alpha_flux','h_beta_flux','nii_6584_flux']
    data = pd.DataFrame({k:d[k].astype(d[k].dtype.newbyteorder('=')) for k in cols})
    data = targets.merge(data.drop_duplicates(keys+['objid']), left_on=keys+['oid'],
                         right_on=keys+['objid'], validate='one_to_one')
    assert len(data) == len(targets)
    counts = dict(sample['cutflow'])
    data = data.loc[data.d4000.between(0.5, 3) & data.d4000_err.between(0, .2, inclusive='right')].copy()
    counts['D4000_quality'] = len(data)
    data = data.loc[data.lgm_tot_p50.between(6,13)].copy()
    counts['stellar_mass_quality'] = len(data)
    data['shell'] = np.searchsorted(EDGES[1:-1],data.z,side='right')+1
    data['sn5007'] = data.oiii_5007_flux/data.oiii_5007_flux_err
    # 24 by 12 equal-solid-angle cells, including the unobserved part of the sky.
    data['cell'] = (np.floor(data.ra.to_numpy(dtype=float)%360/15).astype(int) +
                    24*np.minimum(11,np.floor(6*(1+np.sin(np.deg2rad(data.dec.to_numpy(dtype=float))))).astype(int)))
    assert data.cell.between(0,287).all() and data.oid.is_unique
    data.drop(columns='objid').sort_values('oid').to_csv(OUT/'galaktyki.csv.gz',index=False,
                        compression={'method':'gzip','mtime':0},float_format='%.12g')
    (OUT/'zrodla.json').write_text(json.dumps(dict(cutflow=counts,files=sources,edges=EDGES),indent=2))


if __name__ == '__main__':
    main()
