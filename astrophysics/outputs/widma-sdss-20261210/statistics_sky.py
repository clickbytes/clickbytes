"""Reproduce the population fits, angular test and doublet statistics."""
import json
import numpy as np
import pandas as pd
from scipy import stats
from sample import OUT


def directions(d):
    a,b=np.deg2rad(d.ra),np.deg2rad(d.dec)
    return np.column_stack((np.cos(a)*np.cos(b),np.sin(a)*np.cos(b),np.sin(b)))


def controls(d):
    z=(d.z-.1)/.05
    mass=d.lgm_tot_p50-10
    return np.column_stack((np.ones(len(d)),z,z*z,mass,mass*mass,np.log(d.petror50_r),
                            d.modelmag_r-17,d.extinction_r,(d.d4000-1.4)/.1))


def fit(y,x,blocks):
    y=np.asarray(y,dtype=float)
    beta,_,rank,_=np.linalg.lstsq(x,y,rcond=None)
    assert rank==x.shape[1]
    resid=y-x@beta
    bread=np.linalg.inv(x.T@x)
    codes,idx=np.unique(blocks,return_inverse=True)
    groups=len(codes)
    score=np.array([np.bincount(idx,weights=col*resid) for col in x.T]).T
    cov=(groups/(groups-1))*((len(y)-1)/(len(y)-len(beta)))*(bread@score.T@score@bread)
    return beta,cov,groups-1,resid


def effect(result,col=-1):
    beta,cov,df,_=result
    b=beta[col]
    se=np.sqrt(cov[col,col])
    delta=stats.t.ppf(.975,df)*se
    return dict(estimate=b,lo=b-delta,hi=b+delta,p=float(2*stats.t.sf(abs(b/se),df)))


def standardize_population(data):
    # Match the empirical mixture of mass and D4000 bins in all four shells.
    d=data.assign(mass_bin=np.floor(data.lgm_tot_p50*4).astype(int),
                  d_bin=np.floor(data.d4000*10).astype(int))
    key=['mass_bin','d_bin']
    totals=d.groupby(key+['shell']).size().unstack(fill_value=0)
    common=totals.loc[totals.min(axis=1)>=30]
    weights=common.sum(axis=1)/common.to_numpy().sum()
    ref=common.reset_index()[key].assign(weight=weights.to_numpy(),stratum=np.arange(len(common)))
    g=d.merge(ref,on=key,validate='many_to_one')
    sky=np.unique(g.cell)
    shape=(len(sky),4,len(common))
    ix=np.ravel_multi_index((np.searchsorted(sky,g.cell),g.shell-1,g.stratum),shape)
    count=np.bincount(ix,minlength=np.prod(shape)).reshape(shape)
    total=np.bincount(ix,weights=g.oxygen,minlength=np.prod(shape)).reshape(shape)
    n=count.sum(axis=0)
    sy=total.sum(axis=0)
    avg=sy/n
    pooled=avg@weights.to_numpy()
    assert (n-count>0).all()
    loo=((sy-total)/(n-count))@weights.to_numpy()
    def ci(estimate,jk):
        se=np.sqrt((len(jk)-1)*np.mean((jk-jk.mean())**2))
        delta=stats.t.ppf(.975,len(jk)-1)*se
        return dict(estimate=float(estimate),lo=float(estimate-delta),hi=float(estimate+delta))
    table=[]
    for k in range(4):
        block=ref.assign(shell=k+1,n=n[k],oxygen_sum=sy[k],mean_oxygen=avg[k])
        table.append(block)
    pd.concat(table).to_csv(OUT/'wspolne-populacje.csv',index=False,float_format='%.12g')
    return dict(strata=len(common),cells=len(sky),n=n.sum(axis=1).tolist(),
                unadjusted_retained=(sy.sum(axis=1)/n.sum(axis=1)).tolist(),
                shell=[ci(v,loo[:,i]) for i,v in enumerate(pooled)],
                last_minus_first=ci(pooled[-1]-pooled[0],loo[:,-1]-loo[:,0]))


def main():
    d=pd.read_csv(OUT/'galaktyki.csv.gz')
    shells=[]
    cells=[]
    for shell,g in d.groupby('shell'):
        xx=controls(g)
        adjusted=fit(g.oxygen,xx,g.cell)
        raw=fit(g.oxygen,xx[:,[0,-1]],g.cell)
        mean=effect(fit(g.oxygen,xx[:,:1],g.cell))
        grp=g.assign(resid=adjusted[3]).groupby('cell')
        sums=grp.agg(n=('oid','size'),oxygen_sum=('oxygen','sum'),d4000_sum=('d4000','sum'),
                     mass_sum=('lgm_tot_p50','sum'),residual_sum=('resid','sum'),
                     plates=('plate','nunique')).reindex(range(288),fill_value=0)
        sums['cell']=sums.index
        sums['shell']=shell
        cells.append(sums)
        shells.append(dict(shell=int(shell),n=len(g),mean=mean,mean_d4000=g.d4000.mean(),
                           median_mass=g.lgm_tot_p50.median(),raw=effect(raw),adjusted=effect(adjusted),
                           clusters=g.cell.nunique(),plates=g.plate.nunique(),cells30=int((sums.n>=30).sum())))
    pd.concat(cells,ignore_index=True).to_csv(OUT/'komorki.csv',index=False,float_format='%.12g')
    # Direction chosen on low-z galaxies, then fixed for every test.
    near=d.loc[(d.shell<=2)&(d.fold<=1)]
    far=d.loc[(d.shell>=3)&(d.fold>=2)]
    assert not set(near.plate)&set(far.plate)
    b=fit(near.oxygen,np.column_stack((controls(near),directions(near))),near.cell)[0][-3:]
    axis=b/np.linalg.norm(b)
    test_design=np.column_stack((controls(far),directions(far)@axis))
    result=dict(ntrain=len(near),ntest=len(far),ntrainplates=near.plate.nunique(),
                ntestplates=far.plate.nunique(),ntestcells=far.cell.nunique(),axis=axis.tolist(),
                discovery_amplitude=float(np.linalg.norm(b)),test=effect(fit(far.oxygen,test_design,far.cell)),
                test_plate_blocks=effect(fit(far.oxygen,test_design,far.plate)))
    raw=pd.read_csv(OUT/'dublety.csv')
    good=raw.loc[raw.status=='ok'].copy()
    def doublet_stats(g):
        mean=effect(fit(g.ppm,np.ones((len(g),1)),g.plate))
        return dict(n=len(g),plates=g.plate.nunique(),mean=mean,median=float(g.ppm.median()),
                    median_formal_err=float(g.ppm_err.median()))
    raw_stats={str(k):doublet_stats(v) for k,v in good.groupby('shell') if v.plate.nunique()>2}
    if len(good)>=25:
        raw_stats['all']=doublet_stats(good)
        high=good.loc[(good.red_sn>=10)&(good.blue_sn>=10)]
        if high.plate.nunique()>2:
            raw_stats['sn10']=doublet_stats(high)
        both=good.dropna(subset=['ppm_moment'])
        if both.plate.nunique()>2:
            ones=np.ones((len(both),1))
            raw_stats['alternative']=dict(n=len(both),gaussian=effect(fit(both.ppm,ones,both.plate)),
                                         moment=effect(fit(both.ppm_moment,ones,both.plate)),
                                         paired_difference=effect(fit(both.ppm_moment-both.ppm,ones,both.plate)))
        if good.loc[good.skyline==0,'plate'].nunique()>2:
            raw_stats['away_sky']=doublet_stats(good.loc[good.skyline==0])
        xx=np.column_stack((np.ones(len(good)),good.z,(good.d4000-1.4)/.1,good.oxygen-8.5,directions(good)@axis))
        small=fit(good.ppm,xx,good.plate)
        raw_stats['axis_ppm']=effect(small)
        raw_stats['per_point1_d4000_ppm']=effect(small,-3)
    out=dict(n=len(d),plates=d.plate.nunique(),shells=shells,axis=result,doublets=raw_stats,
             standardized=standardize_population(d),
             selected_doublets=len(raw),accepted_doublets=len(good),
             doublet_status=raw.status.value_counts().to_dict())
    (OUT/'wyniki.json').write_text(json.dumps(out,indent=2,allow_nan=False),encoding='utf-8')
    print(json.dumps(out,indent=1)[:6700])


if __name__=='__main__':
    main()
