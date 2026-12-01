# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Pressures at a matched magnetic half-variance, estimated independently in the stationarily started activity run."""
import argparse,csv,gzip,importlib.util,math,sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.special import logsumexp
from scipy.stats import t as student
spec=importlib.util.spec_from_file_location("bridge_analysis",Path(__file__).with_name("bridge-pressure-probe-analysis.py"))
base=importlib.util.module_from_spec(spec);sys.modules[spec.name]=base;spec.loader.exec_module(base)

def data_archive():
    by_size={}
    for (L,delta),vals in base.archived_moments().items():by_size.setdefault(L,{})[delta]=vals[:,0]
    return by_size

class Interpolation:
    def __init__(self,data,st,take):
        self.d,self.s=data,st
        takes=take if isinstance(take,list) else [take]*base.K
        self.slope=st.row[base.ZERO,base.F["E"]]
        theta=np.log(np.expm1(2*data.beta))
        self.edges={}
        for name,hist,natural,linear,press in [
             ("spin",data.spinh,data.beta,self.slope,st.spin),("FK",data.fkh,theta,self.slope+data.m,st.fk)]:
            empirical=[h.select(sel) for h,sel in zip(hist,takes)]
            for j in range(base.K-1):
                x,px=empirical[j];y,py=empirical[j+1]
                ref=(np.dot(x,px)+np.dot(y,py))*.5
                dt=natural[j+1]-natural[j]
                dcent=press[j+1]-press[j]+linear*(data.beta[j+1]-data.beta[j])-dt*ref
                terms=[(z-ref,density,-np.logaddexp(0,dt*(z-ref)-dcent)) for z,density in ((x,px),(y,py))]
                self.edges[name,j]=(ref,natural[j],linear,press[j],terms)
        self.theta=theta
        self.pools={}
        for key,grid in (("hot",(-2.5,-2.,-1.55,-1.,-.5,0.)),("cold",(1.,1.55,2.,2.5,3.))):
            nodes=[int(np.flatnonzero(base.X==k)[0]) for k in grid]
            ref_node=nodes[len(nodes)//2];tref=theta[ref_node]
            low=min(int(data.fkh[i].support[0]) for i in nodes)
            high=max(int(data.fkh[i].support[-1]) for i in nodes)
            mass=np.zeros(high-low+1);moment=np.zeros_like(mass)
            for i in nodes:
                h=data.fkh[i];where=h.support.astype(int)-low;chosen=takes[i];total=h.count[chosen].sum()
                mass[where]+=h.count[chosen].sum(0)/total
                moment[where]+=h.summed[chosen].sum(0)/total
            active=mass>0;support=np.arange(low,high+1)[active];mass=mass[active];moment=moment[active]
            ref=np.dot(support,mass)/mass.sum();coord=support-ref
            free=st.fk[nodes]+(self.slope+data.m)*(data.beta[nodes]-base.design.BETA)-ref*(theta[nodes]-tref)
            free-=free[nodes.index(ref_node)]
            logden=logsumexp(np.outer(theta[nodes]-tref,coord)-free[:,None],axis=0)
            self.pools[key]=(tref,coord,logden,mass,moment)
    def value(self,offset,mode="spin",observable=False):
        target=base.design.BETA+offset
        if observable:
            tref,coord,logden,mass,moment=self.pools["hot" if offset<=0 else "cold"]
            logweight=(math.log(math.expm1(2*target))-tref)*coord-logden
            weight=np.exp(logweight-logweight.max())
            return np.dot(moment,weight)/np.dot(mass,weight)
        j=max(0,min(base.K-2,int(np.searchsorted(self.d.beta,target)-1)))
        if target<self.d.beta[0]-1e-13 or target>self.d.beta[-1]+1e-13:raise ValueError("outside interpolation support")
        ref,baseline,linear,pressure,terms=self.edges[mode,j]
        natural=target if mode=="spin" else math.log(math.expm1(2*target))
        delta=natural-baseline;mass=0.
        for coord,density,logbase in terms:
            weight=np.exp(delta*coord+logbase);mass+=np.dot(density,weight)
        return pressure+ref*delta-linear*(target-self.d.beta[j])+math.log(mass)
    def cost(self,a,b,mode="spin"):
        return (b*self.value(-a,mode)+a*self.value(b,mode))/(a+b)
    def rectangle(self,a,b):
        grid=self.d.beta-base.design.BETA;e=self.s.row[:,base.F["E"]]
        cool=hot=0.
        for j,(lo,hi) in enumerate(zip(grid[:-1],grid[1:])):
            if hi<=1e-12:hot+=max(0.,min(hi,0.)-max(lo,-a))*e[j]
            if lo>=-1e-12:cool+=max(0.,min(hi,b)-max(lo,0.))*e[j+1]
        return (a*cool-b*hot)/(a+b)
    def local_half(self,chi0):
        return brentq(lambda dx:self.value(-dx,"FK",True)-chi0/2,.25*self.d.h,2.5*self.d.h)

def archived_half(means):
    grid=sorted(means);target=means[0.]/2
    for lo,hi in zip(grid[:-1],grid[1:]):
        u,v=means[lo],means[hi]
        if u>=target>=v:
            w=(u-target)/(u-v);wl=(math.log(u)-math.log(target))/(math.log(u)-math.log(v))
            return lo+(hi-lo)*w,lo+(hi-lo)*wl,lo,hi
    raise ValueError("the activity branch did not bracket the half-height")

def qualified_bracket(groups):
    grid=sorted(groups);lo=grid[0];hi=None
    for delta in grid[1:]:
        v=groups[delta];u=groups[0.]
        a=base.rms_se(v)**2;b=.25*base.rms_se(u)**2
        se=math.sqrt(a+b);df=(a+b)**2/(a*a/(len(v)-1)+b*b/(len(u)-1))
        width=se*student.ppf(1-.05/(2*5*6),df)
        signal=v.mean()-.5*u.mean()
        if signal>width:lo=delta
        if hi is None and signal<-width:hi=delta
    return lo,hi

def values(inter,means):
    a,log_a,lo,hi=archived_half(means);cost=inter.cost(a,2*a)
    vm=inter.value(-a,"FK",True)/means[0.];vp=inter.value(2*a,"FK",True)/means[0.]
    effective=1/(2/3/.5+1/3/vp)
    return dict(delta_half=a,delta_half_semilog=log_a,delta_half_FK=inter.local_half(means[0.]),
        chi_center=means[0.],v_hot_crosscheck=vm,v_cold=vp,A=cost,A_FK=inter.cost(a,2*a,"FK"),
        A_sym=inter.cost(a,a),A_semilog=inter.cost(log_a,2*log_a),A_rectangle_hi=inter.rectangle(a,2*a),
        d_quadratic=.09375/cost,d_log=base.gaussian_cost(.75)/cost,
        d_both=base.gaussian_cost(effective)/cost)

def summarize(L,groups):
    data=base.read(L,which=range(4,base.R));take=np.arange(base.R-4)
    states=base.stratified(data,take)
    itp=Interpolation(data,states[0],take)
    # At every sampled temperature, both forms reduce to the direct rung values; this includes the endpoint-normalization check.
    for j,g in enumerate(data.beta):
        diff=g-base.design.BETA
        assert abs(itp.value(diff)-itp.s.spin[j])<2e-9
        assert abs(itp.value(diff,"FK")-itp.s.fk[j])<2e-8
    means={a:q.mean() for a,q in groups.items()}
    centered=values(itp,means);parts=[]
    bracket_lo,bracket_hi=qualified_bracket(groups)
    if bracket_hi is None:raise ValueError("no tested hot endpoint clearly below half")
    caps=[]
    for j,sub_states in enumerate(states[1:]):
        local=[];cs=[]
        for r,st in enumerate(sub_states):
            picks=[take]*base.K;picks[j]=np.delete(take,r)
            one=Interpolation(data,st,picks);local.append(values(one,means));cs.append(one.rectangle(bracket_hi,2*bracket_hi))
        parts.append(local);caps.append(cs)
    for a,vals in groups.items():
        rows=[]
        for q in vals:
            copy=dict(means);copy[a]=(vals.sum()-q)/(len(vals)-1);rows.append(values(itp,copy))
        parts.append(rows)
    result={"L":L,"h":data.h,**centered}
    for k in centered:
        se,df=base.se_from([[r[k] for r in group] for group in parts])
        result[k+"_se"]=se
        if k in ("d_quadratic","d_log","d_both"):result[k+"_lower95"]=max(0.,centered[k]-student.ppf(.95,df)*se)
    lo,hi=bracket_lo,bracket_hi
    # Once the activity samples select this endpoint, the bridge chains supplying A remain independent.
    cap=itp.rectangle(hi,2*hi);error,cap_df=base.se_from(caps)
    result.update(delta_qualified_lo=lo,delta_qualified_hi=hi,qualified_A_cap=cap,qualified_A_cap_se=error,
                  qualified_d_log=base.gaussian_cost(.75)/cap,
                  qualified_d_lower=base.gaussian_cost(.75)/(cap+student.ppf(1-.05/6,cap_df)*error))
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--sides",nargs="+",type=int);p.add_argument("--suffix",default="")
    a=p.parse_args();groups=data_archive()
    sides=a.sides or [item[0] for item in base.design.CASES[1:]]
    rows=[summarize(l,groups[l]) for l in sides]
    base.write("half"+a.suffix+".csv",rows)
    for r in rows:print(r["L"],r["delta_half"],r["A"],r["A_se"],r["d_log"],r["qualified_d_lower"])
