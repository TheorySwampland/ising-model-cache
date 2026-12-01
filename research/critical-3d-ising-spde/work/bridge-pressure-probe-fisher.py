# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Fisher length and the two inverse-variance increments entirely at beta <= J."""
import argparse,copy,importlib.util,math,sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
file=Path(__file__).with_name("bridge-pressure-probe-continuous.py")
spec=importlib.util.spec_from_file_location("bridge_continuous",file);cont=importlib.util.module_from_spec(spec);sys.modules[spec.name]=cont;spec.loader.exec_module(cont)
base=cont.base
hspec=importlib.util.spec_from_file_location("bridge_half_details",file.with_name("bridge-pressure-probe-half.py"))
half=importlib.util.module_from_spec(hspec);sys.modules[hspec.name]=half;hspec.loader.exec_module(half)
nodes,quadrature=leggauss(18)
def weights(model,beta):
    t=math.log(math.expm1(2*beta)) if model.mode=="FK" else beta
    u=(t-model.origin)*model.coord-model.den;w=np.exp(u-u.max())
    return w/np.dot(w,model.mass)
def thermal(model,beta):
    w=weights(model,beta);p=w*model.mass;c=model.coord
    return np.dot(p,(c-np.dot(p,c))**2)
def magnetic(model,beta):
    w=weights(model,beta);mass=w*model.mass
    chi=np.dot(w,model.moment)
    centered=model.coord-np.dot(model.coord,mass)
    factor=2/(-math.expm1(-2*beta)) if model.mode=="FK" else 1.
    derivative=factor*np.dot(centered,w*(model.moment-chi*model.mass))
    vm=np.dot(w,model.fourth)-chi**2
    return chi,derivative,vm
def quantities(data,P,M):
    J=base.design.BETA;h=data.h
    chi=magnetic(M,J)[0]
    def root(v):
        return brentq(lambda x:magnetic(M,J-x*h)[0]/chi-v,0.,2.5,xtol=3e-12)
    x=root(2/3);z=root(.5);y=z-x;alpha=x/z
    def length(a,b):
        val=[];cross=[]
        for t in nodes:
            beta=J-h*(a+b+t*(b-a))/2
            speed=math.sqrt(thermal(P,beta))
            val.append(speed);cross.append(speed*magnetic(M,beta)[1]/magnetic(P,beta)[1])
        return (b-a)*h/2*np.array([np.dot(quadrature,q) for q in (val,cross)])
    paths1=length(0.,x);paths2=length(x,z)
    ell1,ell2=paths1[0],paths2[0];ell=ell1+ell2
    scale=[0.,x/4,x/2,3*x/4,x,x+y/4,x+y/2,x+3*y/4,z]
    rho=[];direct=[]
    for q in scale:
        beta=J-q*h;m,dm,spread=magnetic(M,beta);heat=thermal(P,beta)
        rho.append(dm*dm/(spread*heat))
        _,ds,vs=magnetic(P,beta);direct.append(ds*ds/(vs*heat))
    veff=1/(alpha/.75+(1-alpha)/1.5)
    A=alpha*P.target(-z)+(1-alpha)*P.target(0)-P.target(-x)
    d=base.gaussian_cost(veff)/A
    fisher_cap=-2*math.log(math.cos(ell/2)) if ell<math.pi else math.inf
    # The natural affine pressure shift used by P cancels exactly here.
    return dict(delta_first=h*x,delta_second=h*y,delta_half=h*z,first_minus_second=h*(x-y),
            scaled_difference=x-y,interval_ratio=x/y,w_hot=alpha,v_eff_middle=veff,
            fisher_first=ell1,fisher_second=ell2,fisher_total=ell,
            fisher_from_spin_covariance=paths1[1]+paths2[1],fisher_representation_difference=paths1[1]+paths2[1]-ell,
            rho2_center_spin=direct[0],rho2_half_spin=direct[8],rho2_center=rho[0],rho2_middle=rho[4],rho2_half=rho[8],rho2_mesh_min=min(rho),
            pressure_middle=A,pressure_fisher_cap=fisher_cap,pressure_fisher_cap_weighted=max(alpha,1-alpha)*fisher_cap,
            d_middle=d,d_center_transferred=(2/3)**2*d)
def model_without(data,indices):
    clone=copy.copy(data);clone.spinh=[];clone.fkh=[]
    for name,dest in (("spinh",clone.spinh),("fkh",clone.fkh)):
        for old in getattr(data,name):
            hh=copy.copy(old);hh.count=old.count[indices]
            if old.summed is not None:hh.summed=old.summed[indices]
            if old.fourth is not None:hh.fourth=old.fourth[indices]
            dest.append(hh)
    clone.row=data.row[:,indices,:]
    take=np.arange(len(indices));st=base.state(clone,take)
    return clone,cont.Multistate(clone,st,"spin"),cont.Multistate(clone,st,"FK")
def direct_roots(groups,data):
    h=data.h
    samples={x:vals for x,vals in groups.items()}
    j=int(np.flatnonzero(base.X==-.5)[0]);samples[.5*h]=data.row[j,:,base.F["chi"]]
    def calc(mu):
        def root(fraction):
            goal=mu[0]*fraction;keys=sorted(mu)
            for lo,hi in zip(keys[:-1],keys[1:]):
                a,b=mu[lo],mu[hi]
                if a>=goal>=b:
                    t=(a-goal)/(a-b);ts=(math.log(a)-math.log(goal))/(math.log(a)-math.log(b))
                    return lo+(hi-lo)*t,lo+(hi-lo)*ts,lo,hi
            raise ValueError("unbracketed magnetic target")
        x,sx,lo,hi=root(2/3);y,sy,_,_=root(.5)
        return dict(direct_delta_first=x,direct_delta_second=y-x,direct_interval_ratio=x/(y-x),
                    direct_interval_ratio_semilog=sx/(sy-sx),direct_first_bracket_lo=lo,direct_first_bracket_hi=hi)
    means={x:v.mean() for x,v in samples.items()};full=calc(means);parts=[]
    for x,v in samples.items():
        rows=[]
        for value in v:
            q=dict(means);q[x]=(v.sum()-value)/(len(v)-1);rows.append(calc(q))
        parts.append(rows)
    result=dict(full)
    for k in full:result[k+"_se"]=base.se_from([[r[k] for r in group] for group in parts])[0]
    return result

def summarize(L,groups):
    data,P,M=cont.model(L,range(4,12));full=quantities(data,P,M)
    jk=[]
    for r in range(8):
        small,p,m=model_without(data,np.delete(np.arange(8),r))
        jk.append(quantities(small,p,m))
    result=dict(L=L,**full)
    for k,val in full.items():
        result[k+"_se"]=math.sqrt(base.jack_variance([d[k] for d in jk]))
    result.update(direct_roots(groups,data))
    return result
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--sides",nargs="+",type=int);p.add_argument("--suffix",default="")
    a=p.parse_args();groups=half.data_archive();rows=[summarize(l,groups[l]) for l in (a.sides or [v[0] for v in base.design.CASES[1:]])]
    base.write("fisher"+a.suffix+".csv",rows)
    for r in rows:print(r["L"],r["interval_ratio"],r["interval_ratio_se"],r["rho2_mesh_min"],r["fisher_total"],r["pressure_middle"],flush=True)
