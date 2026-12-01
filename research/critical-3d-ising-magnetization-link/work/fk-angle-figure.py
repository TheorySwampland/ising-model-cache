# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib>=3.8,<4"]
# ///
"""Render the conditional-color balance and the held-out finite-summary estimate."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUTPUT=Path(__file__).resolve().parents[1]/"output"


def read(table,side):
    with (OUTPUT/table).open() as stream:
        return {r["observable"]:tuple(100*float(r[k]) if r[k] else 0 for k in ("estimate","low","high"))
                for r in csv.DictReader(stream) if r["boundary"]=="free" and int(r["L"])==side}


plt.rcParams.update({"font.family":"sans-serif","font.sans-serif":["PingFang SC","Noto Sans CJK SC","Hiragino Sans GB","DejaVu Sans"],
                     "axes.spines.top":False,"axes.spines.right":False,"axes.unicode_minus":False,
                     "font.size":11,"axes.titleweight":"bold","savefig.facecolor":"white"})
fig,(left,right)=plt.subplots(1,2,figsize=(11.3,4.15))
fig.subplots_adjust(left=.075,right=.978,bottom=.20,top=.80,wspace=.31)
ink="#25394b"; positive="#287e78"; negative="#af593b"
data=read("fk-angle-estimate.csv",84)
position=0
for i,key in enumerate(("selected","other_color","geometry","total")):
    value,low,high=data[key]
    start=0 if key=="total" else position
    end=start+value
    left.bar(i,abs(value),bottom=min(start,end),width=.67,color=ink if key=="total" else positive if value>0 else negative,zorder=3)
    left.text(i,(start+end)/2,f"{value:+.2f}",ha="center",va="center",color="white",weight="bold")
    if i<2:
        left.plot([i+.34,i+1-.34],[end,end],color="#9aa4a7",linewidth=1,linestyle="--",zorder=2)
    if key=="total":
        left.errorbar(i,end,yerr=[[value-low],[high-value]],fmt="none",ecolor=ink,capsize=3,zorder=4)
    position=end
left.set_title("哪些变化抵消了共享簇的贡献",loc="left",color=ink,pad=23)
left.text(0,1.035,"硬变号 · 自由盒 L=84，s=6",transform=left.transAxes,fontsize=10,color="#53636c")
left.set_xticks(range(4),["换一个\n共享簇","换其余\n簇色","固定\n协方差","净差"])
left.set_ylabel("异号率变化（百分点）")
left.set_ylim(0,2.8)
left.yaxis.grid(True,color="#e4e8e8",linewidth=.7)
left.set_axisbelow(True)
right.set_title("保留 32 个簇色后的余量",loc="left",color=ink,pad=23)
right.text(0,1.035,"平滑变号 · 余簇保留总协方差",transform=right.transAxes,fontsize=10,color="#53636c")
bounds=[]
for index,side in enumerate((112,140)):
    measurements=read("fk-certificate-estimate.csv",side)
    for shift,key,color,marker,label in [(.14,"total",ink,"o","直接测量"),(-.14,"finite_lower_32",positive,"s","扣除误差的下端点")]:
        val,lo,hi=measurements[key]; bounds.extend([lo,hi])
        right.errorbar(val,1-index+shift,xerr=[[val-lo],[hi-val]],fmt=marker,markersize=6,capsize=3,
                       color=color,label=label if index==0 else None)
right.set_xlim(min(0,min(bounds)-.1)-.05,max(bounds)+.16)
right.set_ylim(-.50,1.55)
right.set_yticks([1,0],["L=112, s=8","L=140, s=10"])
right.set_xlabel("高斯预测减原场异号率（百分点）")
right.axvline(0,linestyle="--",color="#8d979c",linewidth=1)
right.xaxis.grid(True,color="#e4e8e8",linewidth=.7)
right.set_axisbelow(True)
right.legend(loc="upper left",bbox_to_anchor=(0,.99),fontsize=9,frameon=False,ncol=2,handletextpad=.2,columnspacing=.8)
for ax in (left,right):
    ax.spines["left"].set_color("#9aa4a7"); ax.spines["bottom"].set_color("#9aa4a7")
    ax.tick_params(length=0,pad=5,labelcolor=ink)
fig.text(.075,.025,"误差线为按 12 条独立链计算的逐项近似 95% 蒙特卡洛区间。",color="#53636c",fontsize=9)
fig.savefig(OUTPUT/"fk-angle.png",dpi=165)
