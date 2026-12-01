# /// script
# dependencies = ["matplotlib", "numpy"]
# ///
"""Plot the physical pressure and Binder bounds from the held-out tables."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter,NullLocator
root=Path(__file__).resolve().parents[1]/"output"
def read(name):
    with (root/f"bridge-pressure-probe.{name}.csv").open() as f:return list(csv.DictReader(f))
def vals(rows,k):return np.array([float(v[k]) for v in rows])
half=read("half");mesh=read("continuous");base=read("summary")
full=[v for v in base if "asymmetric" in v["rule"].split("+") and v["normalization"]=="activity+bridge"]
opt=[v for v in mesh if v["rule"]=="harmonic"]
sym=[v for v in mesh if v["rule"]=="symmetric_quadratic"]
L=np.array([int(v["L"]) for v in half])
fig,axes=plt.subplots(1,2,figsize=(9.2,3.9))
fig.subplots_adjust(left=.08,right=.98,bottom=.16,top=.94,wspace=.28)
colors=("#203f5d","#bd572f","#338174","#806796")
def line(ax,rows,key,label,color,marker):
    ax.errorbar(L,vals(rows,key),yerr=vals(rows,key+"_se"),color=color,marker=marker,markersize=4.2,lw=1.25,
                capsize=2.5,elinewidth=1,mec=color,mfc="white",label=label)
a,b=axes
line(a,half,"A","Cold leg twice the hot leg",colors[1],"o")
line(a,half,"A_sym","Equal hot and cold legs",colors[0],"s")
a.set_ylabel("Thermal pressure cost  $A$")
a.set_title("At half magnetic variance",loc="left",fontsize=11)
line(b,full,"binder","Direct central Binder gap",colors[0],"s")
line(b,opt,"d_both","Optimized two-end bound",colors[2],"o")
line(b,sym,"d_one_quadratic","Symmetric quadratic bound",colors[3],"D")
line(b,half,"d_log","One-end bound at half variance",colors[1],"^")
b.set_ylabel("Binder gap or its lower bound")
b.set_yscale("log");b.set_ylim(.009,.55)
b.set_yticks([.01,.02,.05,.1,.2,.5]);b.yaxis.set_major_formatter(ScalarFormatter());b.yaxis.set_minor_locator(NullLocator())
b.set_title("Direct and thermally inferred gap",loc="left",fontsize=11)
for ax in axes:
    ax.set_xscale("log",base=2);ax.set_xticks(L);ax.set_xticklabels(L);ax.xaxis.set_minor_locator(NullLocator())
    ax.set_xlabel("Free cube side  $L$");ax.grid(axis="y",alpha=.17);ax.spines[["top","right"]].set_visible(False)
    ax.tick_params(length=3);ax.legend(frameon=False,fontsize=8)
fig.savefig(root/"bridge-pressure-probe.png",dpi=215)
