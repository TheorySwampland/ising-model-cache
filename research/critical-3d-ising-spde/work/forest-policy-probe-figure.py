# /// script
# dependencies = ["matplotlib","numpy"]
# ///
"""Compare variance cost, spatial magnetic crossing and localized four-point mass."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter
root=Path(__file__).resolve().parents[1]/"output"
def data(s):
    with (root/f"forest-policy-probe.{s}.csv").open() as f:return list(csv.DictReader(f))
m=data("summary");local=data("detail");largest=max(int(r["L"]) for r in local)
fig,ax=plt.subplots(1,3,figsize=(11.6,3.8),constrained_layout=True)
colors={"equal":"#384e72","cavity1":"#9a6c30","cavity2":"#188170","cavity4":"#a34360"}
markers=("o","s","D","^")
labels=("Equal","One step","Two steps","Four steps")
for j,p in enumerate(colors):
    rr=[r for r in m if r['policy']==p and int(r['L'])>=5]
    side=[int(r["L"]) for r in rr]
    for a,key in ((ax[0],"var_v"),(ax[1],"cross_short_fraction")):
        a.errorbar(side,[float(r[key]) for r in rr],yerr=[float(r[key+"_se"]) for r in rr],
           color=colors[p],marker=markers[j],mfc="white",ms=4,lw=1.2,capsize=2,label=labels[j])
    rr=[r for r in local if r['policy']==p and int(r['L'])==largest]
    ax[2].errorbar([float(r['thermal_span']) for r in rr],[float(r['local_lower']) for r in rr],
             yerr=[float(r['local_lower_se']) for r in rr],color=colors[p],marker=markers[j],mfc="white",ms=4,lw=1.2,capsize=2)
for a in ax:
    a.grid(axis='y',alpha=.18);a.spines[['top','right']].set_visible(False);a.tick_params(length=3)
for a in ax[:2]:
    a.set_xlabel("Free cube side  $L$");a.set_xticks([5,9,13,17,21,25])
ax[0].set_yscale("log");ax[0].set_ylabel(r"$\mathrm{Var}(v_L)/\chi_0^2$");ax[0].set_title("Variance across leaves",loc="left",fontsize=11)
ax[0].legend(frameon=False,fontsize=8)
ax[1].set_ylabel("Share of slab covariance");ax[1].set_title("Thermal distance at most one",loc="left",fontsize=11)
ax[2].axhline(0,color="#666",lw=.7);ax[2].set_xticks([.5,1,2,4]);ax[2].set_xlabel("Maximum four-point thermal span")
ax[2].set_ylabel("Local mass minus variance correction")
ax[2].set_title(f"Paired {largest}³ cube",loc="left",fontsize=11)
fig.savefig(root/"forest-policy-probe.png",dpi=210)
