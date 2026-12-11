"""Plot only cells containing at least 30 observed galaxies in each shell."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib.cm import ScalarMappable
import numpy as np
import pandas as pd
from sample import OUT, EDGES


def main():
    d=pd.read_csv(OUT/'komorki.csv')
    d['mean']=d.oxygen_sum/d.n.where(d.n>0)
    d['resid']=d.residual_sum/d.n.where(d.n>0)
    cols=[('mean','Wskaźnik tlenu 12 + log(O/H) [dex]','viridis'),
          ('resid','Odchylenie po uwzględnieniu populacji i obserwacji [dex]','RdBu_r')]
    fig,axes=plt.subplots(2,4,figsize=(14,6.1),sharex=True,sharey=True)
    fig.subplots_adjust(left=.085,right=.91,bottom=.18,top=.765,hspace=.46,wspace=.10)
    fig.text(.085,.94,'SDSS  |  Gdzie na niebie zmienia się wskaźnik tlenu?',fontsize=20,weight='bold',color='#17354a')
    fig.text(.085,.885,'Każdy prostokąt obejmuje ten sam kąt bryłowy. Szare pola mają mniej niż 30 galaktyk w danej warstwie.',fontsize=11)
    good=d[d.n>=30]
    for row,(name,label,palette) in enumerate(cols):
        axrow=axes[row]
        lo,hi=np.quantile(good[name],[.01,.99])
        if row: lo,hi=-max(-lo,hi),max(-lo,hi)
        cmap=plt.get_cmap(palette).with_extremes(bad='#e4e6e8')
        norm=Normalize(lo,hi)
        for k,ax in enumerate(axrow):
            part=d.loc[d.shell==k+1].sort_values('cell')
            val=part[name].where(part.n>=30).to_numpy().reshape(12,24)
            ax.imshow(val,origin='lower',extent=(0,360,-1,1),aspect='auto',cmap=cmap,norm=norm,interpolation='nearest')
            ax.set(xticks=[0,90,180,270],yticks=[-.866,-.5,0,.5,.866],yticklabels=['−60°','−30°','0°','30°','60°'])
            if row==0:
                left='<' if k==0 else '≤'
                ax.set_title(f'{EDGES[k]:.2f} {left} z < {EDGES[k+1]:.2f}',fontsize=11)
            ax.tick_params(labelsize=8,length=2)
            if k==0: ax.set_ylabel('Deklinacja')
        pos=axrow[0].get_position()
        fig.text(.085,pos.y1+.06 if row==0 else pos.y1+.024,label,fontsize=11,weight='bold',color='#17354a')
        cb=fig.colorbar(ScalarMappable(norm=norm,cmap=cmap),cax=fig.add_axes((.925,pos.y0,.012,pos.height)),extend='both')
        cb.ax.tick_params(labelsize=8)
    fig.text(.50,.10,'Rektascensja [°]',ha='center',fontsize=10)
    fig.text(.085,.036,'SDSS DR8 / MPA–JHU, katalog astroML. Kolory wspólne w obrębie wiersza, zakres wyznaczony przez percentyle 1 i 99.',fontsize=9,color='#53616a')
    fig.savefig(OUT/'mapa-nieba.png',dpi=145)


if __name__=='__main__':
    main()
