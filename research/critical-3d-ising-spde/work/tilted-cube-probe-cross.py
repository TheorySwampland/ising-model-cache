# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Use identical saved spins to compare the two conditional Gaussian fields and split calibration."""
from pathlib import Path
import importlib.util
import numpy as np
from scipy.linalg import solve
from scipy.special import ndtr

f=Path(__file__).with_name("tilted-cube-probe.py")
s=importlib.util.spec_from_file_location("cube_mass",f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)

def observe(packed,x):
    coords,w,V,pi,Cf,H=x
    hp=H@pi;php=pi@hp;obs=[]
    for batch in packed:
        spin=np.unpackbits(batch.reshape(-1,batch.shape[-1]),axis=1,bitorder="little",count=len(pi)).astype(float)*2-1
        X=spin*w/np.sqrt(V);Y=X.sum(1)
        df=np.sum(X*(X@Cf),axis=1);z=X@H;xx=np.sum(X*z,axis=1);xp=z@pi
        dp=xx-2*Y*xp+php*Y*Y
        flat=np.sqrt(df);match=(xx-Y*xp)/flat;sd=np.sqrt(xx/df)
        vals=[]
        for D in (df/2,dp/2):
            weight=np.exp(Y*Y/2+D)
            vals.extend([weight.sum(),weight@ndtr(1-flat),weight@ndtr((1-match)/sd),
                weight@(ndtr(1-flat)-ndtr(-1-flat)),
                weight@(ndtr((1-match)/sd)-ndtr((-1-match)/sd))])
        obs.append(vals)
    obs=np.array(obs).reshape(len(obs),2,5);total=obs.sum(0)
    def ratios(a):return a[...,1:]/a[...,:1]
    return ratios(total),ratios(total-obs)

def main():
    rows=[];checks=[]
    for L in (9,17,25):
        with np.load(m.OUT/f"tilted-cube-probe-spin.L{L}.npz") as d:
            data={key:d[key] for key in ("coords","w","cal_g","cal_v","cal_m4","packed")}
        cal=m.calibrate(data,L)
        coords,w,V,pi,_,_,_,_,_,gv=cal;v=data["cal_v"]
        ker=np.load(m.path(f"kernel-L{L}-k4.npz"));Cf,H=ker["Cf"],ker["H"]
        q,jk=observe(data["packed"],(coords,w,V,pi,Cf,H))
        row=dict(L=L,k=4)
        # Change the Gaussian field at fixed uniform-net spin marginal and then change the spin marginal.
        for key,theta,delete in (
            ("flat_flat",q[0,0],jk[:,0,0]),("flat_matched",q[0,1],jk[:,0,1]),
            ("matched_flat",q[1,0],jk[:,1,0]),("matched_matched",q[1,1],jk[:,1,1]),
            ("field_at_flat_spins",q[0,1]-q[0,0],jk[:,0,1]-jk[:,0,0]),
            ("spin_at_matched_field",q[1,1]-q[0,1],jk[:,1,1]-jk[:,0,1]),
            ("flat_symmetric_return",q[0,2],jk[:,0,2]),("matched_symmetric_return",q[1,3],jk[:,1,3]),
        ):
            row[key]=theta;row[key+"_eval_se"]=m.jk(delete)
        rows.append(row)
        G=m.green(L,coords,4,0.);small=data["packed"][:,::32]
        center,_=observe(small,(coords,w,V,pi,Cf,H))
        for bit in (0,1,2):
            vals=[]
            for positive in (0,1):
                sel=((np.arange(len(v))>>bit)&1)==positive
                cm=v[sel].mean();pm=w*gv[sel].mean(0)/cm;pm/=pm.sum()
                hm=solve(np.eye(len(pm))+G@(np.diag(pm)-np.outer(pm,pm)),G)
                half,_=observe(small,(coords,w,cm,pm,Cf,(hm+hm.T)/2));vals.append(half)
            mid=(vals[0]+vals[1])/2
            checks.append(dict(L=L,k=4,bit=bit,flat_curvature=mid[0,0]-center[0,0],
                matched_curvature=mid[1,1]-center[1,1],paired_curvature=(mid[1,1]-mid[0,0])-(center[1,1]-center[0,0])))
    m.write("cross.csv",rows);m.write("calibration-check.csv",checks)

if __name__=="__main__":main()
