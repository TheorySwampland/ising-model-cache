# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib>=3.8,<4"]
# ///
"""Plot the response to cluster deletion and the frozen-path witness."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUTPUT=Path(__file__).resolve().parents[1]/"output"
SETTINGS=((14,4),(14,8),(20,4),(20,8))


def read(name):
    with (OUTPUT/name).open() as f:
        return {(int(r["m"]),int(r["s"]),r["observable"]):tuple(float(r[k]) for k in ("estimate","low","high"))
                for r in csv.DictReader(f) if r.get("position","nine")=="nine"}


contact=read("crossing-contact-estimate.csv")
cuts=read("crossing-panel-estimate.csv")
plt.rcParams.update({"font.sans-serif":["PingFang SC","Noto Sans CJK SC","Hiragino Sans GB","DejaVu Sans"],
                     "axes.spines.top":False,"axes.spines.right":False,"axes.unicode_minus":False,"font.size":11})
fig,(left,right)=plt.subplots(1,2,figsize=(11.2,4.5))
fig.subplots_adjust(left=.12,right=.97,top=.81,bottom=.27,wspace=.34)
teal="#24766e"; gold="#edce8a"; dark="#293e50"; gray="#84929b"
labels=[f"L={m*s}, s={s}" for m,s in SETTINGS]
for i,(m,s) in enumerate(SETTINGS):
    start=0
    for k,color,label in (("endpoint",gold,"端点被删"),("transmission",teal,"保留端点的传播损失"),("residual",dark,"剩余响应")):
        value=100*contact[m,s,k][0]
        left.barh(i,value,left=start,color=color,height=.60,label=label if not i else None)
        if value>10:
            left.text(start+value/2,i,f"{value:.1f}%",ha="center",va="center",
                      color=dark if k=="endpoint" else "white",fontsize=10)
        start+=value
    for dy,k,color,mark,label in [(-.13,"frozen_witness",teal,"s","两端在簇外"),
                                  (.13,"far_witness",gray,"o","两端也避开近邻")]:
        x,lo,hi=cuts[m,s,k]
        right.errorbar(x,i+dy,xerr=[[x-lo],[hi-x]],fmt=mark,color=color,capsize=3.2,
                       markersize=5,label=label if not i else None)
for ax,title,detail in [(left,"一个跨簇拿走多少响应","九个位置平均 · 原跨块响应 = 100%"),
                        (right,"冻结原有开边的四阶下界","九个位置平均 · 近似 95% 采样区间")]:
    ax.set_title(title,loc="left",fontsize=14,fontweight="bold",color=dark,pad=27)
    ax.text(0,1.037,detail,transform=ax.transAxes,color="#566774",fontsize=10)
    ax.set_ylim(3.5,-.5)
    ax.set_yticks(range(4),labels if ax is left else [])
    ax.set_axisbelow(True)
    ax.grid(axis="x",color="#e0e5e6",linewidth=.8)
    ax.legend(loc="upper center",bbox_to_anchor=(.5,-.25),ncol=3 if ax is left else 2,
              frameon=False,fontsize=9,columnspacing=1,handlelength=1.4)
left.set_xlim(0,100); left.set_xlabel("响应份额（%）")
right.axvline(0,color=dark,linewidth=.9,linestyle="--")
right.set_xlabel("按两块磁化方差乘积归一的四阶下界")
fig.savefig(OUTPUT/"crossing.png",dpi=180,facecolor="white")
