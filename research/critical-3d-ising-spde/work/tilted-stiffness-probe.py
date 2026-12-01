# /// script
# dependencies = ["python-flint"]
# ///
"""All source spins of the unpinned 2 x 2 x 8 box, with an exact exterior slice sum."""
import argparse
import itertools
import math
from collections import defaultdict
from flint import arb, arb_mat, ctx
ctx.prec=144
L=8
R=L
N=4*L
E=4*L+4*(L-1)
CELLS=128
TEMP=(2164200,2294000,10000000)
NOMINAL=arb(221654626)/10**9
KS=(1,4,16)
P=tuple(tuple(1-2*((s>>i)&1) for i in range(4)) for s in range(16))
BONDS=((0,1),(0,2),(1,3),(2,3))
HC=[sum(row[i]!=row[j] for i,j in BONDS) for row in P]
BASIS=tuple(tuple(1-2*((mode&i).bit_count()%2) for i in range(4)) for mode in range(4))
MODES=tuple(tuple(sum(w*q for w,q in zip(mode,s))//2 for mode in BASIS) for s in P)
def degree_distribution():
    tails=[{0:1} for _ in P]
    for _ in range(L-2):
        new=[]
        for s in range(16):
            counts=defaultdict(int)
            for r in range(16):
                shift=(s^r).bit_count()+HC[r]
                for e,count in tails[r].items():counts[e+shift]+=count
            new.append(dict(counts))
        tails=new
    states=[]
    for s in range(0,16,2):
        for r in range(16):
            shift=HC[s]+(s^r).bit_count()+HC[r]
            coeff=tuple((e+shift,num) for e,num in tails[r].items())
            assert sum(num for e,num in coeff)==1<<(N-8)
            states.append((s,r,coeff))
    return states
STATES=degree_distribution()
def grid(j):
    lo,hi,den=TEMP
    return (arb(lo)*CELLS+arb(hi-lo)*j)/(den*CELLS)
def average(weights,values):
    # Centering is exact and avoids width from a constant part of the observable.
    c=arb(sum(float(w)*float(v) for w,v in zip(weights,values))/sum(map(float,weights)))
    return c+sum(w*(v-c) for w,v in zip(weights,values))/sum(weights)
def endpoint(beta):
    u=(-2*beta).exp();powers=[u**e for e in range(E+1)]
    raw=[sum(powers[e]*c for e,c in hist) for _,_,hist in STATES]
    ms=[sum(P[s])+sum(P[t]) for s,t,_ in STATES]
    v=average(raw,[arb(m*m) for m in ms])
    fourth=average(raw,[arb(m**4) for m in ms])
    legs=[average(raw,[arb(sum(P[state[h]])*m)/4 for state,m in zip(STATES,ms)]) for h in (0,1)]
    assert (4*sum(legs)-v).contains(0)
    return raw,v,fourth,legs
def combine(left,right):
    lo,v0,f0,l0=left;hi,v1,f1,l1=right
    v=v0.union(v1)
    p=(l0[0]/v1).union(l1[0]/v0)
    other=(l0[1]/v1).union(l1[1]/v0)
    p=p.intersection(arb(1)/4-other);p1=arb(1)/4-p
    assert p1>p>0
    d=(3-f1/v0**2).union(3-f0/v1**2)
    # Each fixed-source-state partition has nonnegative coefficients in exp(-2 beta).
    raw=[a.union(b) for a,b in zip(lo,hi)]
    return raw,v,d,p,p1
def mat2(k,p0,p1,pout,lam):
    """Integrate planes 7 to 2, leaving the two-by-two inverse on the active planes."""
    last=k*(1+lam)+pout
    for _ in range(L-3):last=k*(2+lam)+pout-k*k/last
    a=k*(1+lam)+p0;b=k*(2+lam)+p1-k*k/last
    det=a*b-k*k
    assert det>0
    return (b/det,k/det,a/det)
def quad(block,a,b):
    return block[0]*(a*a)+block[1]*(2*a*b)+block[2]*(b*b)
def phi(z):return (1+(z/arb(2).sqrt()).erf())/2
def audit_dense(k,p0,p1,which,v,energies,common):
    m=N;pi=[(p0 if i<4 else p1) if i<8 else arb(0) for i in range(m)]
    uniform=arb(1)/m;p=pi if which=='pi' else [uniform]*m
    entries=[[arb(0) for j in range(m)] for i in range(m)]
    for i in range(m):
        entries[i][i]+=p[i]
        for j in range(i):
            if abs(i%2-j%2)+abs(i//2%2-j//2%2)+abs(i//4-j//4)==1:
                entries[i][i]+=k;entries[j][j]+=k;entries[i][j]-=k;entries[j][i]-=k
    C=arb_mat(entries).inv()
    for h,(s,t,_) in enumerate(STATES):
        a=list(P[s]+P[t])+[0]*(m-8);M=sum(a)
        val=sum((C[i,j]-1)*a[i]*a[j] for i in range(8) for j in range(8))/v
        assert (val-energies[h]).contains(0)
        if which=='pi':
            mask=[a[i]-M*uniform for i in range(m)]
            mean=sum(mask[i]*C[i,j]*a[j] for i in range(m) for j in range(8))/v
            var=sum(mask[i]*C[i,j]*mask[j] for i in range(m) for j in range(m))/v
            assert (mean-common[h][0]).contains(0) and (var-common[h][1]).contains(0)
def evaluate(base,knum,dense=False):
    raw,v,d,p0,p1=base;k=arb(knum)/R;uniform=arb(1)/N
    ms=[sum(P[s])+sum(P[t]) for s,t,_ in STATES]
    nu=[w*(m*m/(2*v)).exp() for w,m in zip(raw,ms)]
    keyvals=dict(d=d,pi0=p0,pi1=p1,Znu=sum(nu)/sum(raw),Y2nu=average(nu,[m*m/v for m in ms]),
                 aligned_under_nu=nu[0]/sum(nu))
    locs={}
    for which in ['uniform','pi']:
        a,b,out=(uniform,uniform,uniform) if which=='uniform' else (p0,p1,arb(0))
        blocks=[mat2(k,a,b,out,j) for j in [0,2,2,4]]
        if which=='uniform':
            uniform_long=blocks[0]
            long=tuple(g-4 for g in blocks[0])
            coherence=quad(long,2*p0,2*p1)
        else:
            coherence=arb(0)
            keyvals['matrix_witness_3_minus_4']=quad(uniform_long,3,-4)-quad(blocks[0],3,-4)
            # For L=8 the uniform charge in the six source-free planes reaches plane 1.
            den=k*(a+b)+a*b
            h0=((k+b)*uniform+k*7*uniform)/den
            h1=(k*uniform+(k+a)*7*uniform)/den
            field=[h0,h1];gradient=6*uniform/k
            for j in range(2,L):
                field.append(field[-1]+gradient);gradient-=uniform/k
            ugu=4*uniform*sum(field)
        energies=[];common=[];weights=[];pzero=[];pone=[]
        for idx,(s,t,_) in enumerate(STATES):
            l,r=MODES[s],MODES[t];m=ms[idx]
            if which=='uniform':q=quad(long,l[0],r[0])
            else:q=16*(p1*l[0]-p0*r[0])**2/(k+4*p0*p1)
            q+=sum(quad(blocks[h],l[h],r[h]) for h in range(1,4))
            q/=v;assert q>0
            energies.append(q);weights.append(nu[idx]*(q/2).exp())
            pzero.append(phi(q.sqrt()));pone.append(phi(q.sqrt()-1))
            if which=='pi':
                actual=q+m*m/v
                mixed=m*(h0*sum(P[s])+h1*sum(P[t]))/v
                mean=actual-mixed;var=actual-2*mixed+(m*m/v)*ugu;assert var>0
                common.append((mean,var))
        if dense:audit_dense(k,p0,p1,which,v,energies,common)
        ratio=average(nu,[(x/2).exp() for x in energies])
        measured=average(weights,pzero);hit1=average(weights,pone)
        locs[which]=(energies,weights)
        keyvals.update({which+'_ratio':ratio,which+'_hit0':measured,which+'_hit1':hit1,
                        which+'_coherent':coherence,which+'_D':average(nu,[q/2 for q in energies]),
                        which+'_min_D':min((q/2 for q in energies),key=lambda w:float(w.lower())),
                        which+'_aligned_D':energies[0]/2,which+'_aligned_probability':weights[0]/sum(weights)})
        if which=='pi':
            uu=locs['uniform'][0]
            shared_sign=[phi(m/h.sqrt()) for m,h in common]
            same=[phi((m-q.sqrt())/h.sqrt()) for (m,h),q in zip(common,uu)]
            keyvals['pi_common_hit0']=average(weights,shared_sign)
            keyvals['common_hit0_advantage']=keyvals['uniform_hit0']-keyvals['pi_common_hit0']
            keyvals['pi_common_hit1']=average(weights,same)
            keyvals['common_hit1_advantage']=keyvals['uniform_hit1']-keyvals['pi_common_hit1']
    diffs=[(a-b)/2 for a,b in zip(locs['uniform'][0],locs['pi'][0])]
    keyvals['least_pointwise_D_gap']=min(diffs,key=lambda v:float(v.lower()))
    keyvals['native_hit_advantage']=keyvals['uniform_hit0']-keyvals['pi_hit0']
    return keyvals
def bound(samples):
    out={}
    for k in samples[0]:
        if all(v[k].is_zero() for v in samples):
            out[k]=(0.,0.)
        else:
            out[k]=(math.nextafter(min(float(v[k].lower()) for v in samples),-math.inf),
                    math.nextafter(max(float(v[k].upper()) for v in samples),math.inf))
    return out
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--points',action='store_true',help='only the nominal temperature')
    ap.add_argument('--csv',action='store_true',help='print every enclosed observable as CSV')
    args=ap.parse_args()
    star=endpoint(NOMINAL);nom=combine(star,star)
    pairs=[] if args.points else list(itertools.pairwise(endpoint(grid(i)) for i in range(CELLS+1)))
    if args.csv:print('k,temperature,observable,lo,hi')
    for k in KS:
        for label,values in [('nominal',[evaluate(nom,k,True)])]+([('critical interval',[evaluate(combine(a,b),k) for a,b in pairs])] if pairs else []):
            rows=bound(values)
            assert all(rows[key][0]>0 for key in ('least_pointwise_D_gap','native_hit_advantage','common_hit0_advantage','common_hit1_advantage'))
            if args.csv:
                for name,(lo,hi) in rows.items():print(k,label,name,lo,hi,sep=',')
            else:
                print(label,k,[(key,rows[key]) for key in ['d','pi0','uniform_ratio','pi_ratio','uniform_hit0','pi_hit0','common_hit1_advantage']],flush=True)
if __name__=='__main__':main()
