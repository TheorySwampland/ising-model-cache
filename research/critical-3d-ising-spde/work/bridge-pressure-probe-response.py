# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Central heat curvature and the portion linearly explained by physical squared magnetization."""
import argparse
import csv
import importlib.util
import math
import sys
import zipfile
from pathlib import Path
import numpy as np
file=Path(__file__).with_name("bridge-pressure-probe-half.py")
spec=importlib.util.spec_from_file_location("bridge_half",file);half=importlib.util.module_from_spec(spec);sys.modules[spec.name]=half;spec.loader.exec_module(half)
base=half.base

def cross_unbiased(a,b):
    return (a.sum()*b.sum()-np.dot(a,b))/(len(a)*(len(a)-1))

def measures(arr,delta,N):
    e,e2,m,em,k,km,mag,q4=arr.T
    volume_energy=e2.mean()-cross_unbiased(e,e)
    volume_m=q4.mean()-cross_unbiased(mag,mag)
    cov_spin=em.mean()-cross_unbiased(e,m)
    derivative=(2/(-math.expm1(-2*base.design.BETA)))*(km.mean()-cross_unbiased(k,mag))
    ratio=derivative**2/(volume_energy*volume_m)
    return dict(chi=mag.mean(),heat_per_site=volume_energy/N,
                half_scaled_heat=delta**2*volume_energy,half_scaled_log_slope=delta*derivative/mag.mean(),
                derivative_cov_FK=derivative,derivative_cov_spin=cov_spin,derivative_paired_difference=derivative-cov_spin,
                rho_square=ratio,orthogonal_heat_per_site=volume_energy*(1-ratio)/N)

def summarize(L,groups):
    full=[];N=L**3
    with zipfile.ZipFile(base.out(f"L{L}.zip")) as z:
        for r in range(4,12):
            a=np.frombuffer(z.read(f"j{base.ZERO:02d}-r{r:02d}.bin"),dtype=base.DTYPE)
            e=a["E"].astype(float);m=a["M"].astype(float)**2/N;k=a["K"].astype(float)
            mag=a["S2"]/N;q4=3*mag**2-2*a["S4"]/float(N)**2
            full.append([v.mean() for v in (e,e*e,m,e*m,k,k*mag,mag,q4)])
    full=np.array(full)
    means={x:a.mean() for x,a in groups.items()};delta,*_=half.archived_half(means)
    values=measures(full,delta,N)
    parts=[[measures(np.delete(full,i,axis=0),delta,N) for i in range(len(full))]]
    for x,v in groups.items():
        rows=[]
        for h in v:
            m=dict(means);m[x]=(v.sum()-h)/(len(v)-1)
            d,*_=half.archived_half(m);rows.append(measures(full,d,N))
        parts.append(rows)
    row=dict(L=L,delta_half=delta,**values)
    for k in values:row[k+"_se"]=base.se_from([[z[k] for z in group] for group in parts])[0]
    return row
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--sides",nargs="+",type=int);p.add_argument("--suffix",default="")
    a=p.parse_args();groups=half.data_archive();sides=a.sides or [item[0] for item in base.design.CASES[1:]]
    rows=[summarize(L,groups[L]) for L in sides];base.write("response"+a.suffix+".csv",rows)
    for r in rows:print(r['L'],r['half_scaled_heat'],r['rho_square'])
