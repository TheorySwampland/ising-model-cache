# /// script
# dependencies = ["numpy","matplotlib"]
# ///
"""Check small exact laws, weak-bridge coefficients and finite edge envelopes; draw the two physical comparisons."""
import csv,importlib.util,io,json,math,sys
from pathlib import Path
import numpy as np
from fractions import Fraction as Q
f=Path(__file__).with_name("ghost-noise-window-probe-analysis.py")
s=importlib.util.spec_from_file_location("ghost_window_seal_base",f);a=importlib.util.module_from_spec(s);sys.modules[s.name]=a;s.loader.exec_module(a)
def audit():
    weak=[];env=[];errors=[];mirror=[];symmetry=[]
    listed=a.read("exact.csv")
    for r in listed:
        if r["case"].split("-")[-3]=="double" and float(r["ratio"])==1 and float(r["beta"])>0:
            symmetry.append(abs(float(r["gap"])))
    for meta,W,G,H in a.inputs():
        xy=tuple(int(meta[v]) for v in ('Lx','Ly','Lz'))
        ij,ax=a.edges(*xy,meta['bc']);i,j=ij
        R=float(meta['R']);K=int(meta['K']);ep=Q(1,K**5);field=np.array([1.,.5,0.])
        weights=W@field;gs=G@field
        h=H@np.array([p*field[x]*field[y]*field[z] for (x,y,z),p in zip(a.TRIP,a.PERM)])
        V=np.dot(weights,gs);c=(h/(V*gs)-1)/2;positive=weights>0;support=W[:,2]>0;N=int(support.sum())
        eligible=support[i]&support[j];face=positive[i]^positive[j];br=~positive[i]&~positive[j]
        base=R**2*N*gs[i]*gs[j]*(c[i]-c[j])**2/(V*V*c[i]*c[j])
        aa=base*weights[i]*weights[j];ab=base*(weights[i]*W[j,2]+weights[j]*W[i,2]);bb=base*W[i,2]*W[j,2]
        weak.append(dict(geo=meta["key"],R=R,K=K,N_positive=N,N_zero=int(positive.sum()),amp_positive_limit=aa[eligible].sum(),
                     amp_at_zero=aa[eligible].sum()*positive.sum()/N,interface_derivative=ab[eligible&face].sum(),
                     bridge_quadratic=bb[eligible&br].sum()))
        if support.all():
            q,roots=a.physical(meta,W,G,H,a.NU,"double",Q(1,2),ep)
            c=np.array([k['c'] for k in roots]);g=np.array([k['g'] for k in roots]);w=np.array([k['w'] for k in roots])
            C=max(w.max(),R*np.abs(w[i]-w[j]).max());diff=np.abs(c[i]-c[j]);pi=np.array([k['pi'] for k in roots])
            deg=np.bincount(np.r_[i,j],minlength=len(w))
            t1=R*g[i]*diff/(C*G[i,2]*math.sqrt(q["d"]));t2=R*g[j]*diff/(C*G[j,2]*math.sqrt(q["d"]))
            env.append(dict(geo=meta['key'],R=R,K=K,epsilon=float(ep),C=C,max_ratio=max(t1.max(),t2.max()),
                weighted_rms=math.sqrt(np.sum(pi[i]/deg[i]*t1**2+pi[j]/deg[j]*t2**2))))
        if meta['key']=="check-2x2x3":
            n=W.shape[0];cfg=2*((np.arange(1<<n,dtype=np.uint32)[:,None]>>np.arange(n))&1).astype(float)-1.
            Energy=(cfg[:,i]*cfg[:,j]).sum(1);P=np.exp(a.NU*Energy);P/=P.sum()
            marks=cfg@W
            exactg=cfg.T@(P[:,None]*marks)
            exacth=np.stack([cfg.T@(P*marks[:,u]*marks[:,v]*marks[:,v2]) for u,v,v2 in a.TRIP],axis=1)
            errors.append(dict(geo=meta['key'],all_states=len(P),max_abs_g=np.max(np.abs(G-exactg)),max_abs_h=np.max(np.abs(H-exacth))))
        ref=next(r for r in listed if r['geo']==meta['key'] and float(r['ratio'])==.5 and float(r['beta'])>0 and abs(float(r["epsilon"])-float(ep))<1e-20)
        test=next((r for r in listed if r['geo']==meta['key'] and float(r['ratio'])==2. and float(r['beta'])>0),None)
        if test:mirror.append(abs(float(test["V_amp"])-float(ref["V_amp"])))
    a.write("weak.csv",weak);a.write("envelope.csv",env)
    checks=dict(enumeration=errors,equal_source_max_abs_gap=max(symmetry),mirror_plus_rescaling_energy_max_error=max(mirror))
    assert checks['enumeration'][0]['max_abs_h']<1e-9 and max(symmetry)<1e-8 and max(mirror)<1e-8
    a.path('checks.json').write_text(json.dumps(checks,indent=2)+"\n")
def figure():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    def rr(name):
        with (a.OUT/f"ghost-noise-window-probe{name}").open() as f:return list(csv.DictReader(f))
    ex=a.read("exact.csv");flow=rr("-flow.csv")
    def loc(geo):return next(v for v in ex if v['geo']==geo and float(v['beta'])>0 and float(v['ratio'])==.5 and math.isclose(float(v['epsilon']),1/int(v['K'])**5,abs_tol=1e-20))
    free=rr("-free.summary.csv");per=rr("-mc-summary.csv")
    def pick(rows):return [r for r in rows if math.isclose(float(r['epsilon']),4.**-5)]
    free,per=pick(free),pick(per);geo=[loc("similar-w"+str(w)) for w in (2,3,4)]+[a.read("wide.csv")[-1]]
    fig,axes=plt.subplots(1,2,figsize=(9.1,3.8),constrained_layout=True)
    cols=['#244d67','#bf6036','#32876f'];right=axes[1];left=axes[0]
    for number,values,amp,se,label,mark in [(0,free,"E","E_se","Free cube (8R+1)","o"),(1,per,"amp","amp_se","Periodic cube (8R)","s")]:
        left.errorbar([float(r['R']) for r in values],[float(r[amp]) for r in values],yerr=[float(r[se]) for r in values],
                      marker=mark,mfc='white',capsize=2,color=cols[number],lw=1.2,label=label)
    left.plot([float(r['R']) for r in geo],[float(r['V_amp']) for r in geo],'^-',mfc='white',color=cols[2],lw=1.2,label='Free prism (2R × 2R × 8R)')
    left.set_yscale('log');left.set_xticks([1,1.5,2,2.5,3,4]);left.set_xlabel('Window scale R');left.set_ylabel('Amplified variance');left.set_title('Fixed center distance 4R',loc='left',fontsize=11)
    kk=[2,3,4,6,8,12,16];sel=[loc('similar-w4' if k==4 else 'distance-K'+str(k)) for k in kk]
    bound=[float(next(s['forced_lo'] for s in flow if s['case']==r['case'] and s['kind']=='observed')) for r in sel]
    for v,lab,col,mark in [([float(q['V_amp']) for q in sel],'All nearest neighbours',cols[0],'o'),([float(q['E_bridge']) for q in sel],'Both sites on bridge',cols[2],'^'),(bound,'Forced by window means',cols[1],'s')]:
        right.plot(kk,v,mark+'-',mfc='white',lw=1.2,label=lab,color=col)
    right.set_yscale('log');right.set_xticks([2,4,8,12,16]);right.set_xlabel('Center separation K (units of R)');right.set_ylabel('Amplified variance contribution')
    right.set_title('Free 4 × 4 prism, R = 2',loc='left',fontsize=11)
    for ax in axes:
        ax.legend(frameon=False,fontsize=8);ax.grid(axis='y',alpha=.2);ax.spines[['top','right']].set_visible(False)
    fig.savefig(a.path('png'),dpi=200)
if __name__=="__main__":audit();figure()
