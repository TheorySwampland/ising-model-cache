# /// script
# dependencies = ["numpy","scipy"]
# ///
"""Optimize both thermal legs on a common 0.05-h mesh using the training subset and multihistogram inference."""
import argparse,importlib.util,json,math,sys
from pathlib import Path
import numpy as np
from scipy.special import logsumexp
from scipy.stats import t as student
file=Path(__file__).with_name("bridge-pressure-probe-analysis.py")
spec=importlib.util.spec_from_file_location("bridge_analysis",file);base=importlib.util.module_from_spec(spec);sys.modules[spec.name]=base;spec.loader.exec_module(base)

class Multistate:
    def __init__(self,data,st,mode):
        self.d=data;self.mode=mode
        fk=mode=="FK"
        hist=data.fkh if fk else data.spinh
        grid=np.log(np.expm1(2*data.beta)) if fk else data.beta
        self.origin=grid[base.ZERO]
        self.support=np.unique(np.concatenate([h.support for h in hist]))
        self.mass=np.zeros(len(self.support))
        self.moment=np.zeros_like(self.mass);self.fourth=np.zeros_like(self.mass)
        self.strata=[]
        for h in hist:
            index=np.searchsorted(self.support,h.support)
            count=h.count/h.count.sum(1)[:,None]
            obs=h.summed/h.count.sum(1)[:,None]
            self.mass[index]+=count.mean(0)
            self.moment[index]+=obs.mean(0)
            self.fourth[index]+=(h.fourth/h.count.sum(1)[:,None]).mean(0)
            self.strata.append((index,count,obs))
        href=np.dot(self.mass,self.support)/len(grid);self.coord=self.support-href
        U=(grid-self.origin)[:,None]*self.coord
        slope=st.row[base.ZERO,base.F["E"]]+(data.m if fk else 0.)
        f=(st.fk if fk else st.spin)+slope*(data.beta-base.design.BETA)-href*(grid-self.origin)
        self.free=np.where(np.arange(len(grid))!=base.ZERO)[0]
        for it in range(25):
            logden=logsumexp(U-f[:,None],axis=0)
            weights=np.exp(U-f[:,None]-logden)
            pi=weights*self.mass
            grad=1-pi.sum(1)
            H=np.diag(pi.sum(1))-pi@weights.T
            if np.max(np.abs(grad))<3e-11:break
            step=np.linalg.solve(H[np.ix_(self.free,self.free)],grad[self.free])
            f[self.free]-=step
        else:raise RuntimeError("MBAR Newton iteration did not converge")
        self.error=np.max(np.abs(grad));self.den=logden;self.F=f;self.posterior=weights
        HH=H[np.ix_(self.free,self.free)]
        self.dF=[]
        for index,count,obs in self.strata:
            # Score for replacing one whole temperature stratum by a single trajectory distribution.
            fluct=count-count.mean(0)
            change=np.zeros((len(count),len(grid)))
            change[:,self.free]=np.linalg.solve(HH,(fluct@weights[self.free][:,index].T).T).T
            self.dF.append(change)
    def target(self,x,influence=False):
        beta=base.design.BETA+self.d.h*x
        t=math.log(math.expm1(2*beta)) if self.mode=="FK" else beta
        logu=(t-self.origin)*self.coord-self.den
        logZ=logsumexp(logu,b=self.mass)
        u=np.exp(logu-logZ)
        fk=self.mode=="FK"
        v=np.dot(self.moment,u) if fk else logZ
        if not influence:return v
        density=u*(self.moment-v*self.mass) if fk else self.mass*u
        response=self.posterior@density
        shifts=[]
        for (index,count,obs),dF in zip(self.strata,self.dF):
            direct=(obs-v*count)@u[index] if fk else count@u[index]
            shifts.append(direct-direct.mean()+dF@response)
        return v,shifts

def model(L,reps):
    data=base.read(L,which=reps);st=base.state(data,np.arange(len(reps)))
    return data,Multistate(data,st,"spin"),Multistate(data,st,"FK")

def metrics(a,b,pm,pp,vmraw,vpraw,chi):
    w=b/(a+b);A=w*pm+(1-w)*pp
    vm=vmraw/chi;vp=vpraw/chi
    v=vm/w;eff=1/(w/vm+(1-w)/vp)
    return dict(A=A,v_minus=vm,v_plus=vp,v_eff=eff,d_one=base.gaussian_cost(v)/A,
                d_both=base.gaussian_cost(eff)/A,d_one_quadratic=1.5*max(0.,1-v)**2/A)

WARM=np.arange(10,141)/20
COLD=np.arange(10,91)/20
RULES=(("symmetric",0,True),("asymmetric",0,False),("harmonic",1,False),
       ("symmetric_quadratic",2,True),("asymmetric_quadratic",2,False))
def surfaces(P,M,chi):
    a=WARM[:,None];b=COLD[None,:];w=b/(a+b)
    pm=np.array([P.target(-x) for x in WARM])[:,None];pp=np.array([P.target(x) for x in COLD])[None,:]
    vm=np.array([M.target(-x)/chi for x in WARM])[:,None];vp=np.array([M.target(x)/chi for x in COLD])[None,:]
    A=w*pm+(1-w)*pp
    def evaluate(v,A):return np.where(v<1,3*((v-1)-np.log(v))/A,0.)
    def quad(v,A):return 1.5*np.maximum(0.,1-v)**2/A
    one=vm/w;both=1/(w/vm+(1-w)/vp)
    low=np.stack([evaluate(one,A),evaluate(both,A),quad(one,A)])
    # Deterministic cell upper inequalities at the population corners, by pressure and chi monotonicity.
    wx=b[:,1:]/(a[:-1,:]+b[:,1:]);small_A=A[:-1,:-1]
    one=vm[1:,:]/wx;both=1/(wx/vm[1:,:]+(1-wx)/vp[:,:-1])
    upper=np.stack([evaluate(one,small_A),evaluate(both,small_A),quad(one,small_A)])
    mid=np.arange(len(COLD)-1);fixed_lower=A[mid,mid];v=2*vm[mid+1,0]
    sym_upper=np.stack([evaluate(v,fixed_lower),np.zeros(len(v)),quad(v,fixed_lower)])
    return low,upper,sym_upper

def aggregate(surfs):
    def gm(i):return np.exp(np.mean(np.log(np.maximum(1e-30,[s[i] for s in surfs])),axis=0))
    score,up,up_sym=gm(0),gm(1),gm(2);out={}
    for name,f,sym in RULES:
        criterion=score[f].copy()
        if sym:criterion[np.abs(WARM[:,None]-COLD[None,:])>1e-9]=-1.
        i,j=np.unravel_index(np.argmax(criterion),criterion.shape)
        out[name]=dict(x_hot=float(WARM[i]),x_cold=float(COLD[j]),geomean=float(criterion[i,j]),
                       corner_upper=float(np.max(up_sym[f] if sym else up[f])),
                       per_size=[float(s[0][f,i,j]) for s in surfs])
    return out

def fit():
    sides=(9,17,25,33);grids=[]
    for L in sides:
        data,P,M=model(L,range(4));grids.append(surfaces(P,M,M.target(0)))
    rules=aggregate(grids)
    base.out("continuous-choice.json").write_text(json.dumps(dict(training_sides=sides,reps=list(range(4)),step=.05,rules=rules),indent=2)+"\n")
    print(rules)

def evaluate(sides):
    rules=json.loads(base.out("continuous-choice.json").read_text())["rules"]
    by_size=base.archive_chains();output=[];envelopes=[]
    for L in sides:
        data,P,M=model(L,range(4,12));group=by_size[L][base.ZERO];chi=group[:,0].mean()
        desc=aggregate([surfaces(P,M,chi)])
        for rule,choice in rules.items():
            envelopes.append(dict(L=L,rule=rule,x_hot_at_descriptive_max=desc[rule]["x_hot"],x_cold_at_descriptive_max=desc[rule]["x_cold"],
                descriptive_mesh_max=desc[rule]["geomean"],descriptive_cell_upper=desc[rule]["corner_upper"]))
            a,b=choice["x_hot"],choice["x_cold"]
            targets=[P.target(-a,True),P.target(b,True),M.target(-a,True),M.target(b,True)]
            vals=np.array([u for u,s in targets])
            full=metrics(a,b,*vals,chi)
            parts=[]
            for j in range(base.K):
                influences=np.array([z[j] for _,z in targets]).T
                parts.append([metrics(a,b,*(vals-impact/(len(influences)-1)),chi) for impact in influences])
            parts.append([metrics(a,b,*vals,(group[:,0].sum()-m)/(len(group)-1)) for m in group[:,0]])
            rec=dict(L=L,rule=rule,x_hot=a,x_cold=b,p=1+a/b,**full,spin_score_residual=P.error,FK_score_residual=M.error)
            for k in full:
                se,df=base.se_from([[r[k] for r in q] for q in parts])
                rec[k+"_se"]=se
                if k in ("d_one","d_both","d_one_quadratic"):
                    rec[k+"_lower95"]=max(0.,full[k]-student.ppf(.95,df)*se)
                    rec[k+"_lower95_six"]=max(0.,full[k]-student.ppf(1-.05/6,df)*se)
            output.append(rec)
    base.write("continuous.csv",output);base.write("continuous-envelope.csv",envelopes)
    for r in output:
        if r["rule"]=="harmonic":print(r["L"],r["A"],r["d_both"],r["d_both_se"])
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("mode",choices=["fit","evaluate"])
    p.add_argument("--sides",nargs="+",type=int);a=p.parse_args();base.configure_wide()
    if a.mode=="fit":fit()
    else:evaluate(a.sides or [i[0] for i in base.design.CASES[1:]])
