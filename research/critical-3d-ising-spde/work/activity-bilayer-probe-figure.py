# /// script
# dependencies = ["matplotlib>=3.7,<4"]
# ///
"""Finite-volume activity half time, normalization and ordinary thermal comparator."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT=Path(__file__).resolve().parents[1]/'output'
BASE='activity-bilayer-probe'

def load(suffix):
    with (OUT/(BASE+'.'+suffix)).open() as f:return list(csv.DictReader(f))

def point(rows,r,model,metric):
    row=next(q for q in rows if int(q['R'])==r and q['model']==model and q['metric']==metric)
    return float(row['estimate']),float(row['se'])

def main():
    records=load('summary.csv')
    radii=sorted({int(q['R']) for q in records})
    colors=['#5d4198','#3865a0','#247b90','#247d61','#b4751f','#b64036']
    fig,axes=plt.subplots(1,3,figsize=(13,4),constrained_layout=True,gridspec_kw={'width_ratios':[1.35,1,1]})
    for ax in axes:
        ax.spines[['top','right']].set_visible(False)
        ax.grid(axis='y',alpha=.24,linewidth=.65);ax.tick_params(labelsize=9)
    left,mid,right=axes
    for color,r in zip(colors,radii):
        chi,_=point(records,r,'base','cross')
        curve=sorted((float(q['x'])*chi,float(q['estimate']),float(q['se'])) for q in records
                     if int(q['R'])==r and q['model']=='bilayer' and q['metric']=='cross_over_base')
        x,y,e=zip(*curve)
        left.errorbar(x,y,yerr=e,color=color,marker='o',ms=3.4,lw=1.15,capsize=2,label=str(2*r+1))
    left.axhline(.5,color='#454b51',ls='--',lw=.8)
    left.set_xlabel(r'Activity time $\times\,\chi_{\rm box}$')
    left.set_ylabel(r'$B(t)/B(0)$')
    left.set_title('a   Direct response',loc='left',fontweight='bold',fontsize=12)
    left.legend(title='Box side',ncol=3,fontsize=8,title_fontsize=8,frameon=False,loc='upper right')
    sides=[2*r+1 for r in radii]
    for ax,model,metric,color in [(mid,'bilayer','t_star_chi_box','#17627b'),(right,'joint','delta_star_over_t_star','#9a492e')]:
        values,errors=zip(*(point(records,r,model,metric) for r in radii))
        ax.errorbar(sides,values,yerr=errors,marker='o',mfc='white',mew=1.5,color=color,ms=5,capsize=2.8,lw=1.35)
        ax.set_xlabel(r'Free-box side $L$');ax.set_xticks(sides)
        ax.tick_params(axis='x',rotation=30)
    mid.set_title('b   Half-time product',loc='left',fontweight='bold',fontsize=12)
    mid.set_ylabel(r'$t_*\,\chi_{\rm box}$')
    right.set_title('c   Matching thermal shift',loc='left',fontweight='bold',fontsize=12)
    right.set_ylabel(r'$\delta_*/t_*$')
    fig.savefig(OUT/(BASE+'.png'),dpi=180,bbox_inches='tight',facecolor='white')
    plt.close(fig)

if __name__=='__main__':main()
