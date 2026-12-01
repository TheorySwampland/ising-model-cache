# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Compare the new 1:1/2 source's magnetic normalization with archived independent FK two-point orbits."""
import argparse,csv,gzip,importlib.util,sys
from pathlib import Path
import numpy as np
from scipy import fft
p=Path(__file__).with_name("ghost-noise-window-probe-mc-analysis.py")
s=importlib.util.spec_from_file_location("ghost_analysis",p);a=importlib.util.module_from_spec(s);sys.modules[s.name]=a;s.loader.exec_module(a)
base=a.base
def archive_pair(R):
    L=8*R;root=base.UNIT/"output";table=root/("ghost-thermal-probe.periodic-orbit.csv" if L==8 else "ghost-thermal-probe.spectrum-orbit.csv")
    block=root/("ghost-thermal-probe.fk-block.csv.gz" if L==8 else "ghost-thermal-probe.spectrum-block.csv.gz")
    with table.open() as f:coords=[(int(r["dx"]),int(r["dy"]),int(r["dz"])) for r in csv.DictReader(f) if int(r["L"])==L]
    coords=[(0,0,0),*coords];mapping={q:k for k,q in enumerate(coords)}
    ix=np.indices((L,L,L));ix=np.sort(np.minimum(ix,L-ix),axis=0).reshape(3,-1).T
    lookup=np.array([mapping[tuple(v)] for v in ix]).reshape((L,L,L));data=[[] for _ in range(4)]
    with gzip.open(block,"rt") as f:
        for row in csv.DictReader(f):
            if int(row["L"])==L:data[int(row["chain"])].append(np.fromstring(row["raw"],sep=" "))
    G=[];hom=[]
    for ch in data:
        mean=np.mean(ch,axis=0);orbit=np.r_[1.,mean[3::3]]
        if len(orbit)!=len(coords):raise ValueError("old displacement layout changed")
        full=orbit[lookup]
        if abs(full.mean()-mean[0])>5e-12:raise ValueError("old FK sum rule")
        G.append(full);hom.append(mean[:2])
    return G,np.array(hom)
def run(sides,suffix):
    out=[]
    for R in sides:
        with np.load(base.archive(R)) as z:raw=z["root"];m=z["mom"]
        d=a.Instrument(R,raw,m,2.**-10,True);h,n,B,oid,mult,first,U,Bw=base.geom(R)
        gs,old_hom=archive_pair(R);u=U+.5*Bw+d.eta/n;new_g=d.g
        def two_point_values(vals):
            f=fft.irfftn(fft.rfftn(vals)*fft.rfftn(u),s=vals.shape)
            con=fft.irfftn(fft.rfftn(vals)*fft.rfftn(U),s=vals.shape)
            vA=np.sum(U*con);ab=np.sum(Bw*con)
            return np.array([np.sum(f*u),f[0,0,0],f[0,0,h//2],ab/vA,vals.mean()])
        def point_window(vals):
            gb=np.roll(vals,h//2,axis=2);g=vals+.5*gb;f3=1.75*vals+1.625*gb;V=1.25+vals[0,0,h//2]
            c=(f3/(V*g)-1)/2;coef=0.;phi=U+.5*Bw
            for ax in range(3):
                neighbor=lambda x:np.roll(x,-1,axis=ax)
                mask=(phi>0)^(neighbor(phi)>0)
                coef+=np.sum(mask*(phi+neighbor(phi))*g*neighbor(g)/V**2*(c-neighbor(c))**2/(c*neighbor(c)))
            return np.array([n*coef,c[0,0,h//2]-c[0,0,0]])
        def means_jack(items,func):
            items=np.asarray(items);nr=len(items);tot=items.sum(0)
            full=func(tot/nr);jack=np.array([func((tot-x)/(nr-1)) for x in items])
            return full,np.sqrt((nr-1)*np.var(jack,axis=0))
        old,old_se=means_jack(gs,two_point_values)
        # Ratio after averaging AB and A² in each dataset and every deletion.
        records=np.column_stack([d.v,new_g[:,d.oid[0,0,0]],new_g[:,d.oid[0,0,h//2]],m.mean(1)[:,2],m.mean(1)[:,0],m.mean(1)[:,5]])
        new,new_se=means_jack(records,lambda rec:np.r_[rec[:3],rec[3]/rec[4],rec[5]])
        names=["variance_raw_source","g_strong_center","g_weak_center","window_correlation","mean_spin_squared"]
        if R==1:
            # Recover the strong-window two-point row using the order-two translation.
            # The unbridged W^3 identity holds for every spin configuration.
            phi_g=raw[:,:,0,:].mean(1)[:,oid]
            two=(phi_g-.5*np.roll(phi_g,h//2,axis=3))/.75
            f3=1.75*two+1.625*np.roll(two,h//2,axis=3)
            if np.max(np.abs(f3-raw[:,:,1,:].mean(1)[:,oid]))>6e-12:raise ArithmeticError("point-window cubic")
            x,e=means_jack(gs,point_window);old=np.r_[old,x];old_se=np.r_[old_se,e]
            x,e=means_jack(two,point_window);new=np.r_[new,x];new_se=np.r_[new_se,e]
            names+=["single_sites_interface_slope","unbridged_window_gap"]
        for k,name in enumerate(names):
            out.append(dict(R=R,L=h,quantity=name,archived=old[k],archive_se=old_se[k],new=new[k],new_se=new_se[k],
                        difference_z=(new[k]-old[k])/np.hypot(old_se[k],new_se[k])))
    base.save_csv(base.dest("archive-check"+suffix+".csv"),out)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--sides",nargs="+",type=int);p.add_argument("--suffix",default="");s=p.parse_args();run(s.sides or [1,2,3,4],s.suffix)
