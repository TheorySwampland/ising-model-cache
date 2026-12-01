# /// script
# dependencies = ["python-flint","numpy"]
# ///
"""256-bit positive posterior replay, contact threshold and interval sums on the entire Lex cube."""
import base64,csv,gzip,importlib.util,itertools,math,time
from collections import defaultdict
from functools import cache
from pathlib import Path
from flint import arb,ctx
def local(module,file):
    spec=importlib.util.spec_from_file_location(module,Path(__file__).with_name(file));p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p);return p
forest=local("physical_cert","forest-chain-probe.py")
cube=local("cube_analysis","chain-contact-probe-cube.py")
ctx.prec=256;zero=arb(0);one=arb(1);LEVEL=(arb(1),arb(3)/2,arb(2),arb(4));th=[(-s).exp() for s in LEVEL]
pairs=cube.PAIRS;SITE=range(8);pid={p:i for i,p in enumerate(pairs)};times=range(5)
def proof(original_parity=False):
    coords,edges,spin,_,Y,mu,V,_,_=forest.cube_model("flat");y2=[a*a for a in Y];tr=[]
    with gzip.open(cube.ROOT/"output"/"forest-chain-probe.tree.csv.gz","rt") as f:
        tr=base64.b64decode(next(a["actions_base64"] for a in csv.DictReader(f) if a["box"]=="2x2x2" and a["probe"]=="flat" and a["policy"]=="lex"))
    @cache
    def groups(h,u,v):
        bits=[int(q[h]*q[u]<0)+2*int(q[h]*q[v]<0) for q in spin]
        return [tuple(i for i,k in enumerate(bits) if k==j) for j in range(4)],bits
    cycle=forest.BETA.tanh();model=[];original=[];old_masks=[];pairs_for_mask=[];native=[];norm=defaultdict(lambda:zero)
    for eta in range(4096):
        bd=0;adj=[0]*8
        for k,(a,b) in enumerate(edges):
            if eta>>k&1:bd^=(1<<a)|(1<<b);adj[a]|=1<<b;adj[b]|=1<<a
        nb=bd.bit_count()
        if nb not in (0,2):continue
        p=tuple(i for i in SITE if bd>>i&1);w=cycle**eta.bit_count();norm[p]+=w
        if p:
            root=1<<p[0]
            while True:
                new=root
                for i in SITE:
                    if root>>i&1:new|=adj[i]
                if new==root:break
                root=new
            model.append((eta,p,root,w))
    for mask,p,o,w in model:old_masks.append(mask);pairs_for_mask.append(pid[p]);native.append(o);original.append(w/norm[p])
    if original_parity:native=old_masks
    G=[norm[p]/norm[()] for p in pairs]
    total=defaultdict(lambda:zero);leaves=0;at=0;lowest=[[math.inf]*8 for p in pairs];highest=[[math.inf]*8 for p in pairs]
    gaps=[1.]*4;beta=forest.BETA
    def visit(h,active,J,expr,path,heat,sp,wt):
        nonlocal leaves,at
        adj=sorted(v for v in active if v!=h and tuple(sorted((h,v))) in J)
        if len(adj)==1:
            v=adj[0];k=tuple(sorted((h,v)));visit(v,active-{h},J,expr,(*path,h),(*heat,J[k].tanh()),sp,wt);return
        if not adj:
            leaves+=1;path=(*path,h);pos={v:k for k,v in enumerate(path)};source=defaultdict(lambda:zero)
            bins=[];im=[];mass=sum(sp)
            for j,(x,y) in enumerate(pairs):
                a,b=sorted((pos[x],pos[y]));inner=sum(1<<z for z in path[a+1:b])
                val=math.prod(heat[a:b]);cut=4
                for k,c in enumerate(th):
                    if val>c:cut=k;break
                    assert val<c
                lower,upper=forest.ends(-val.log())
                for k,v in enumerate((1.,1.5,2.,4.)):gaps[k]=min(gaps[k],max(v-upper,lower-v,0.))
                for z in path[a+1:b]:lowest[j][z]=min(lowest[j][z],lower);highest[j][z]=min(highest[j][z],upper)
                bins.append(cut);im.append(inner)
                source[j]=mass*val/G[j]
            # All original parities are carried with the *same actual* record probabilities.
            sums=[zero]*28
            for j,o,w in zip(pairs_for_mask,native,wt):
                total[j,bins[j],im[j],o]+=w;sums[j]+=w
            assert all((s-source[j]).contains(0) for j,s in enumerate(sums))
            return
        u,v=adj[:2];assert tr[at]==16*u+v;at+=1
        groups01,sp_bits=groups(h,u,v)
        mass=[sum(sp[i] for i in inds) for inds in groups01]
        mag=[sum(sp[i]*y2[i] for i in inds) for inds in groups01];full=sum(mass)
        def T(bit):
            a,b=([0,2],[1,3]) if not bit else ([0,1],[2,3])
            p=sum(mass[i] for i in a);q=sum(mass[i] for i in b)
            return 2*(p/full)*(q/full)*(sum(mag[i] for i in a)/p-sum(mag[i] for i in b)/q)
        tx,ty=T(0),T(1);c=ty/(tx+ty);cp=tx/(tx+ty)
        edge=lambda a,b:tuple(sorted((a,b)))
        ku,kv,uv=edge(h,u),edge(h,v),edge(u,v)
        def root(eta,cut):
            z=(2*J[cut]).tanh()
            return 2*z/((1-eta)+((1-eta)**2*(1-z**2)+(1+eta)**2*z**2).sqrt())
        params=(root(c-cp,kv),root(cp-c,ku))
        xx,yy=expr[ku],expr[kv];bits=[((i&xx).bit_count()&1)+2*((i&yy).bit_count()&1) for i in old_masks]
        norm_kernel=[]
        for positive,t,prior,keep,drop in [(True,params[0],params[1]/sum(params),ku,kv),(False,-params[1],params[0]/sum(params),kv,ku)]:
            delta=c-cp;et=delta*t
            inc=(t.atanh()+et.atanh())/2 if positive else (et.atanh()-t.atanh())/2
            link=((1-et*et)/(1-t*t)).log()/4;assert inc>0 and link>0, (at,h,u,v,positive,str(t),str(c),str(cp),str(inc),str(link))
            jj=J.copy();del jj[drop];jj[keep]+=inc;jj[uv]=jj.get(uv,zero)+link
            ee=expr.copy();ee[uv]=ee.get(uv,0)^ee[drop];ee[keep]^=ee[drop];del ee[drop]
            sf=[prior*(1+t*(c*(1-2*(b&1))-cp*(1-2*(b>>1)))) for b in range(4)]
            U=J[ku].tanh();W=J[kv].tanh()
            factors=[prior*(1+t*(c*U**(1-2*(b&1))-cp*W**(1-2*(b>>1)))) for b in range(4)]
            assert min(factors)>0 and min(sf)>0;norm_kernel.append(factors)
            visit(h,active,jj,ee,path,heat,[w*sf[b] for b,w in zip(sp_bits,sp)],[w*factors[b] for b,w in zip(bits,wt)])
        assert all((p+q).contains(1) for p,q in zip(*norm_kernel))
    visit(0,set(SITE),dict.fromkeys(edges,beta),{e:1<<j for j,e in enumerate(edges)},(),(),mu,original)
    assert leaves==2867 and at==2866 and len(tr)==at
    return total,G,V,lowest,highest,gaps,leaves

def supersets(hist):
    for b in range(8):
        mask=1<<b
        for s in range(256):
            if not s&mask:hist[s]+=hist[s|mask]
def bounds(z):
    if z.is_zero():return 0.,0.
    return forest.ends(z)
def finish(data,cpu):
    law,G,V,low,high,gaps,leaves=data
    # Compare complete finite joint support with the separately implemented double Walsh ratio.
    worst=0.;n=0;lookup=dict(law)
    with gzip.open(cube.target("spectrum.csv.gz"),"rt") as f:
        for row in csv.DictReader(f):
            p=(int(row["x"]),int(row["y"]));k=(pid[p],int(row["heat_bin"]),int(row["interval_interior"]),int(row["odd_root"]))
            r=lookup.pop(k);assert r>0;worst=max(worst,float(abs(r/arb(float(row["mass"]))-1).upper()));n+=1
    assert not lookup
    hist=[[[[zero]*256 for _ in range(3)] for t in times] for p in pairs]
    for (j,b,i,o),w in law.items():
        for t in range(b,5):
            for what,mask in enumerate((i,o,i&o)):hist[j][t][what][mask]+=w
    for row in hist:
        for t in times:
            for hh in row[t]:supersets(hh)
    for j in range(28):assert hist[j][4][0][0].contains(1)
    firsts=[];geo=defaultdict(list);allrows=[];groups=[]
    choice={"01|67","01|46","03|47","07|16"}
    def one(pp):
        e,f=pp;k,l=pid[e],pid[f];allowed=sum(1<<z for z in SITE if z not in e+f)
        onset=sorted((max(low[k][z],low[l][z]),max(high[k][z],high[l][z]),z) for z in SITE if allowed>>z&1)
        best=min(onset,key=lambda w:w[1]);worst=min(z[0] for z in onset)
        firsts.append(dict(pairing=cube.textpair(pp),class_key=cube.textpair(cube.group_key(pp)),thermal_onset_lo=worst,thermal_onset_hi=best[1],witness=best[2],
               first_pair_thermal_lo=low[k][best[2]],first_pair_thermal_hi=high[k][best[2]],second_pair_thermal_lo=low[l][best[2]],second_pair_thermal_hi=high[l][best[2]]))
        if not math.isfinite(best[1]):raise ArithmeticError("no witness")
        weights=[]
        for t in times:
            hp=hist[k][t];hq=hist[l][t];v=[hp[0][0]*hq[0][0],zero,zero,zero,zero]
            subset=allowed
            while subset:
                sig=1 if subset.bit_count()%2 else -1
                for a,col in [(0,1),(2,2),(1,4)]:v[col]+=sig*hp[a][subset]*hq[a][subset]
                v[3]+=sig*hp[0][subset]*hq[0][subset]*hist[k][4][1][subset]*hist[l][4][1][subset]
                subset=(subset-1)&allowed
            for col in range(1,5):
                # An all-zero sum has exact zero addends if the indicator is impossible.
                if v[col].contains(0):assert v[col].is_zero()
                else:assert v[col]>0
            weights.append(v)
        prob=8*G[k]*G[l]/V**2
        return weights,prob
    for e,f in itertools.combinations(pairs,2):
        if set(e)&set(f):continue
        pp=(e,f);w,prob=one(pp);pstr=cube.textpair(pp);key=cube.textpair(cube.group_key(pp))
        geo[key].append((w,prob));geo["all_four_distinct"].append((w,prob))
        if pstr in choice:groups.append(("fixed",pstr,[(w,prob)]))
    groups+=[("orbit" if key!="all_four_distinct" else "flat_distinct",key,z) for key,z in sorted(geo.items())]
    for label,key,ww in groups:
        mass=sum(p for w,p in ww)
        for t,cut in enumerate(cube.LEVEL):
            z=[sum(a[t][k]*p for a,p in ww)/mass for k in range(5)];row=dict(scope=label,pairing=key,heat_cut=cut,precision_bits=ctx.prec)
            quantities=dict(both_short=z[0],interval_hit=z[1],retained_hit=z[2],retained_with_independent_odd=z[3],odd_inner_hit=z[4])
            if z[1]>0:quantities.update(retained_given_candidate=z[2]/z[1],detached_retained_given_candidate=z[3]/z[1])
            else:quantities.update(retained_given_candidate=None,detached_retained_given_candidate=None)
            for name,value in quantities.items():row[name+"_lo"],row[name+"_hi"]=bounds(value) if value is not None else ("","")
            allrows.append(row)
    cube.write(cube.target("interval.csv"),allrows);cube.write(cube.target("onset.csv"),firsts)
    n_sig=sum(1 for r in firsts if r["thermal_onset_lo"]<=1)
    check=dict(precision_bits=ctx.prec,leaves=leaves,positive_joint_cells=n,maximum_double_joint_relative_discrepancy=worst,unit_candidate_admissible_pairings=n_sig,
               minimum_onset_lo=min(r["thermal_onset_lo"] for r in firsts),minimum_onset_hi=min(r["thermal_onset_hi"] for r in firsts),
               minimum_classification_gap=min(gaps),single_core_cpu_s=time.process_time()-cpu)
    cube.write(cube.target("interval-check.csv"),[check]);print(check,flush=True)
if __name__=="__main__":
    started=time.process_time();finish(proof(),started)
