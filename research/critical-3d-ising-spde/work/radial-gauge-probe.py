"""Matched binary bond observations of a pure finite 3D Ising model."""
import argparse
from collections import Counter,defaultdict,deque
import csv
from fractions import Fraction
import gzip
import io
from itertools import combinations,permutations,product
import math
import os
from pathlib import Path
import random
import resource
from statistics import fmean,stdev
import subprocess
import tempfile
import time


HERE=Path(__file__).resolve().parent;OUT=HERE.parent/"output"
STEM="radial-gauge-probe";CAP=1800;BITS=80;BETA=Fraction(221654626,10**9)
SHAPES=("path4","ring4","star4","2x2x2","2x2x3","2x2x4")
TIMES=(.25,.5,1.,2.,4.)
SCOLS=("graph","code","multiplicity","frustrated_squares","Z","E_Q","E_M4","E_Q2","E_neg_kappa4","negative_part","negative_probability_lo","negative_probability_hi","positive_part","triangle","triangle_distinct","triangle_separated","triangle_separated_negative_part","slope","split_curvature")
TCOLS=("graph","code","t","frozen_one","both_mobile","one_in_representative","triangle","triangle_distinct","triangle_separated")
PCOLS=("graph","V","fourth","slope","separated_triples")
CCOLS=("stage","graph","classes","cpu_seconds","wall_seconds")


def path(suffix):return OUT/(STEM+"."+suffix)


def dyadic(x,up=False):
    scale=1<<180;q,r=divmod(x.numerator*scale,x.denominator)
    return Fraction(q+int(up and r>0),scale)


def sqrt_bracket(x):
    scale=1<<180;p=math.isqrt((x.numerator*scale*scale)//x.denominator)
    return Fraction(p,scale),Fraction(p+1,scale)


def powers(m):
    z=2*BETA;term=Fraction(1);partial=term
    for j in range(1,81):term*=z/j;partial+=term
    residue=term*z/81/(1-z/82)
    lo,hi=dyadic(partial),dyadic(partial+residue,True)
    s0=sqrt_bracket(lo*lo-1)[0];s1=sqrt_bracket(hi*hi-1)[1]
    bases=((1/hi,1/lo),(1/(hi+s1),1/(lo+s0)))
    tables=[]
    for a,b in bases:
        row=[]
        for j in range(m+1):
            lower=(1<<BITS)*a**j;upper=(1<<BITS)*b**j
            x=int(lower)
            if int(upper)!=x:raise ArithmeticError("fixed-point weight was not certified")
            row.append(x)
        tables.append(row)
    return tables


class Graph:
    def __init__(self,shape):
        self.shape=shape
        if "x" in shape:
            dims=tuple(map(int,shape.split("x")));pos=list(product(*(range(n) for n in dims)))
            ids={p:i for i,p in enumerate(pos)};self.n=len(pos)
            edges=[(i,j) for i,j in combinations(range(self.n),2) if sum(abs(a-b) for a,b in zip(pos[i],pos[j],strict=True))==1]
            maps=[]
            for axes in permutations(range(3)):
                if tuple(dims[i] for i in axes)!=dims:continue
                for flips in product((0,1),repeat=3):
                    maps.append(tuple(ids[tuple(dims[d]-1-p[a] if f else p[a] for d,(a,f) in enumerate(zip(axes,flips,strict=True)))] for p in pos))
        else:
            self.n=4;edges={"path4":[(0,1),(1,2),(2,3)],"ring4":[(0,1),(0,3),(1,2),(2,3)],"star4":[(0,1),(0,2),(0,3)]}[shape]
            edge_set=set(edges)
            maps=[f for f in permutations(range(4)) if {tuple(sorted((f[i],f[j]))) for i,j in edges}==edge_set]
        self.edges=sorted(edges);self.m=len(edges);edge_id={e:i for i,e in enumerate(self.edges)}
        adj=defaultdict(list)
        for e,(i,j) in enumerate(self.edges):adj[i].append((j,e));adj[j].append((i,e))
        queue=deque([0]);seen={0};self.tree=[]
        while queue:
            i=queue.popleft()
            for j,e in adj[i]:
                if j not in seen:self.tree.append((i,j,e));seen.add(j);queue.append(j)
        tree_edges={e for i,j,e in self.tree};self.chords=[e for e in range(self.m) if e not in tree_edges]
        squares=set()
        for i in range(self.n):
            for j,e in adj[i]:
                for k,b in adj[j]:
                    if k==i:continue
                    for h,c in adj[k]:
                        a=edge_id.get(tuple(sorted((i,h))))
                        if h!=j and a is not None:squares.add((1<<e)|(1<<a)|(1<<b)|(1<<c))
        self.squares=squares
        actions=[]
        for f in maps:
            acts=[]
            for e in self.chords:
                i,j=self.edges[e];new=edge_id[tuple(sorted((f[i],f[j])))]
                acts.append(self.gauge(1<<new))
            actions.append(acts)
        self.representative={};self.classes=[]
        for v in range(1<<len(self.chords)):
            if v in self.representative:continue
            orbit=set()
            for action in actions:
                u=0
                for j,b in enumerate(action):
                    if v>>j&1:u^=b
                orbit.add(u)
            if min(orbit)!=v:raise ArithmeticError("automorphism orbit mismatch")
            for u in orbit:self.representative[u]=v
            mask=sum(1<<e for j,e in enumerate(self.chords) if v>>j&1)
            self.classes.append((v,mask,len(orbit),sum((mask&f).bit_count()%2 for f in squares)))
        self.tables=powers(self.m)

    def gauge(self,mask):
        s=[0]*self.n
        for i,j,e in self.tree:s[j]=s[i]^(mask>>e&1)
        return sum(((mask>>e&1)^s[self.edges[e][0]]^s[self.edges[e][1]])<<l for l,e in enumerate(self.chords))

    def payload(self,classes):
        lines=[f"{self.n} {self.m} {len(classes)}",*(f"{i} {j}" for i,j in self.edges),
               *(" ".join(map(str,tab)) for tab in self.tables),*(" ".join(map(str,c)) for c in classes)]
        return "\n".join(lines)+"\n"

    def sample(self,n):
        # Independent true disorder draws: exact finite prior, then conditionally independent reports.
        import bisect
        rng=random.Random(86274116500413);cumulative=[];total=0;cuts=[]
        for x in range(1<<self.n):
            cut=sum((((x>>i)^(x>>j))&1)<<e for e,(i,j) in enumerate(self.edges));cuts.append(cut)
            total+=self.tables[0][cut.bit_count()];cumulative.append(total)
        counts=Counter();pminus=self.tables[1][2]/((1<<BITS)+self.tables[1][2]);cutoff=int(pminus*2**64)
        for _ in range(n):
            s=cuts[bisect.bisect_right(cumulative,rng.randrange(total))];q=0
            for e in range(self.m):q|=((rng.getrandbits(1) if s>>e&1 else int(rng.getrandbits(64)<cutoff))<<e)
            counts[self.representative[self.gauge(q)]]+=1
        return counts


def cpu():
    a=resource.getrusage(resource.RUSAGE_SELF);b=resource.getrusage(resource.RUSAGE_CHILDREN)
    return a.ru_utime+a.ru_stime+b.ru_utime+b.ru_stime


def write(name,head,rows):
    p=path(name)
    with tempfile.NamedTemporaryFile("wb",dir=p.parent,delete=False) as tmp:
        if p.suffix==".gz":packed=gzip.GzipFile(filename="",mode="wb",fileobj=tmp,mtime=0)
        else:packed=tmp
        with io.TextIOWrapper(packed,encoding="utf8",newline="") as f:
            csvout=csv.writer(f,lineterminator="\n");csvout.writerow(head);csvout.writerows(rows)
        name=tmp.name
    os.chmod(name,0o644);os.replace(name,p)


def read(suffix):
    p=path(suffix);op=gzip.open if p.suffix==".gz" else open
    with op(p,"rt",newline="") as f:return list(csv.DictReader(f))


def compute():
    if any(path(x).exists() for x in ("sector.csv.gz","lag.csv.gz","cost.csv")):raise ValueError("numerical archives already exist")
    start=cpu();expenses=[];S=[];T=[];P=[];sample=[]
    def charge(op,graph,n,tic):
        z=(op,graph,n,cpu()-tic[0],time.monotonic()-tic[1]);expenses.append(z)
        print(f"{op} {graph} {n} classes: {z[3]:.3f} CPU seconds",flush=True)
        return z[3]
    def invoke(exe,g,mode,classes,retain=True):
        tic=cpu(),time.monotonic();limit=int(CAP-(cpu()-start)-10)
        if limit<1:raise RuntimeError("CPU cap exhausted")
        p=subprocess.run([str(exe),mode,str(limit)],input=g.payload(classes),text=True,capture_output=True,check=True)
        if retain:
            for row in csv.reader(p.stdout.splitlines()):
                a={"S":S,"T":T,"P":P}[row[0]]
                if row[0]!="P" or not any(x[0]==g.shape for x in P):a.append((g.shape,*row[1:]))
        return charge(mode,g.shape,len(classes),tic)
    with tempfile.TemporaryDirectory(prefix="ising-radial-gauge-") as temp:
        exe=Path(temp)/"radial-gauge";tic=cpu(),time.monotonic()
        subprocess.run([os.environ.get("CXX","c++"),"-O3","-ffp-contract=off","-std=c++20",str(HERE/(STEM+".cpp")),"-o",str(exe)],check=True)
        charge("compile","all",0,tic)
        for shape in SHAPES:
            g=Graph(shape);invoke(exe,g,"both" if g.n<=12 else "static",g.classes)
        write("sector.csv.gz",SCOLS,S);write("pure.csv",PCOLS,P);write("cost.csv",CCOLS,expenses)
        # Look only at runtime before deciding whether to exhaust the final graph's lag orbit.
        timed=invoke(exe,g,"benchmark",[g.classes[len(g.classes)//2]],False)
        remaining=CAP-(cpu()-start)-35
        if 1.35*timed*(len(g.classes)+1)<=remaining:
            invoke(exe,g,"dynamic",g.classes);sample=[("all",len(g.classes),0)]
        else:
            n=min(256,16*int(remaining/(1.45*timed*16))-16)
            if n<16:raise RuntimeError("no budget for independent lag observations")
            frequency=g.sample(n);selected=[c for c in g.classes if c[0] in frequency]
            invoke(exe,g,"dynamic",selected);sample=[("iid",j,nj) for j,nj in sorted(frequency.items())]
        write("lag.csv.gz",TCOLS,T);write("lag-design.csv",("mode","code_or_classes","count"),sample);write("cost.csv",CCOLS,expenses)


def sector_data():
    data=defaultdict(list)
    for row in read("sector.csv.gz"):
        data[row["graph"]].append({k:float(v) for k,v in row.items() if k!="graph"})
    for shape,rows in data.items():
        g=Graph(shape)
        if [(int(x["code"]),int(x["multiplicity"]),int(x["frustrated_squares"])) for x in rows]!=[(c,n,f) for c,m,n,f in g.classes]:raise ValueError("missing gauge or spatial orbit")
        mass=math.fsum(x["multiplicity"]*x["Z"]**2 for x in rows)
        for x in rows:x["p"]=x["multiplicity"]*x["Z"]**2/mass
    if set(data)!=set(SHAPES):raise ValueError("missing geometry")
    return data


def static_summary(data):
    pure={z["graph"]:z for z in read("pure.csv")};rows_out=[];flux=[]
    extra={(z["graph"],int(z["code"])):z for z in read("curvature.csv.gz")} if path("curvature.csv.gz").exists() else {}
    for shape in SHAPES:
        rows=data[shape];g=Graph(shape);ref=pure[shape]
        av=lambda function:math.fsum(x["p"]*function(x) for x in rows)
        one=av(lambda x:x["E_Q"]);four=av(lambda x:x["E_M4"]);q2=av(lambda x:x["E_Q2"])
        clean=3-float(ref["fourth"]);cond=av(lambda x:x["E_neg_kappa4"]);v=q2-one**2
        swap=av(lambda x:x["E_Q2"]-x["E_Q"]**2);cycle=av(lambda x:(x["E_Q"]-one)**2)
        neg_lo=av(lambda x:x["negative_probability_lo"]);neg_hi=av(lambda x:x["negative_probability_hi"])
        def flip_bounds(x):
            lo,hi=x["negative_probability_lo"],x["negative_probability_hi"]
            f=lambda p:2*p*(1-p)
            return min(f(lo),f(hi)),.5 if lo<=.5<=hi else max(f(lo),f(hi))
        result={"binder":clean,"thermal":cond,"negative_disorder":-3*v,"gauge_swap":swap,"flux_variance":cycle,
                "gauge_share":swap/v,"negative_probability_lo":neg_lo,"negative_probability_hi":neg_hi,
                "sign_change_lo":av(lambda x:flip_bounds(x)[0]),"sign_change_hi":av(lambda x:flip_bounds(x)[1]),
                "positive_contribution":av(lambda x:x["positive_part"]),"negative_amplitude":av(lambda x:x["negative_part"]),
                "p_unfrustrated":av(lambda x:x["frustrated_squares"]==0),"V":float(ref["V"]),
                "clean_slope":float(ref["slope"]),"separated_triples":int(ref["separated_triples"]),
                **{k:av(lambda x:x[k]) for k in ("triangle","triangle_distinct","triangle_separated","triangle_separated_negative_part","slope","split_curvature")}}
        if extra:
            for col in ("linear_curvature","nonlinear_curvature"):
                result[col]=av(lambda x:float(extra[shape,int(x["code"])][col]))
            result["inverse_residual"]=max(float(extra[shape,int(x["code"])]["inverse_residual"]) for x in rows)
            if abs(result["linear_curvature"]+result["nonlinear_curvature"]-result["split_curvature"])>1e-9 or result["inverse_residual"]>1e-12:raise ArithmeticError("spin projection residual")
            if "far_t3" in next(iter(extra.values())):
                result["far_t3"]=av(lambda x:float(extra[shape,int(x["code"])]["far_t3"]))
                result["early_derivative_error"]=max(float(extra[shape,int(x["code"])]["early_derivative_error"]) for x in rows)
                if result["early_derivative_error"]>2e-9:raise ArithmeticError("graph-distance propagation mismatch")
        residual=max(abs(one-1),abs(four-float(ref["fourth"])),abs(clean-cond+3*v),abs(v-swap-cycle))
        if residual>2e-9:raise ArithmeticError("conditional decomposition failed")
        rows_out.append((shape,g.n,g.m,len(g.chords),len(rows),*result.values(),residual))
        for f in sorted({int(x["frustrated_squares"]) for x in rows}):
            subset=[x for x in rows if x["frustrated_squares"]==f];mass=math.fsum(x["p"] for x in subset)
            means=[math.fsum(x["p"]*x[k] for x in subset)/mass for k in ("E_Q","E_neg_kappa4","negative_probability_lo","triangle","triangle_separated","slope","split_curvature")]
            flux.append((shape,f,mass,*means))
        print(f"{shape} D={clean:.8f} = {cond:.8f} - {3*v:.8f}; gauge share={swap/v:.6f}, triangle={result['triangle']:.8f}, dynamic curvature={result['split_curvature']:.9f}")
    write("summary.csv",("graph","vertices","edges","cycles","classes",*result,"closure_error"),rows_out)
    write("frustration.csv",("graph","frustrated_squares","probability","Q","neg_kappa4","negative_probability","triangle","separated_triangle","slope","split_curvature"),flux)


def lag_summary(data):
    all_lags=defaultdict(lambda:defaultdict(dict))
    for r in read("lag.csv.gz"):
        c=int(r["code"]);t=float(r["t"]);g=all_lags[r["graph"]][c]
        if t in g:raise ValueError("duplicate lag")
        g[t]={k:float(r[k]) for k in TCOLS[3:]}
    design=read("lag-design.csv");full=design[0]["mode"]=="all"
    out=[]
    for shape in SHAPES:
        st={int(x["code"]):x for x in data[shape]};raw=all_lags[shape];pure=raw[-1]
        exact=shape!="2x2x4" or full
        if exact:w={c:r["p"] for c,r in st.items()};ns=0
        else:
            cnt={int(x["code_or_classes"]):int(x["count"]) for x in design};ns=sum(cnt.values());w={c:q/ns for c,q in cnt.items()}
        if set(raw)!={-1,*w} or any(set(z)!=set(TIMES) for z in raw.values()):raise ValueError("incomplete time table")
        for t in TIMES:
            obs={c:{"held":raw[c][t]["frozen_one"],"mobile":raw[c][t]["both_mobile"],"triangle":raw[c][t]["triangle"],
                    "distinct_triangle":raw[c][t]["triangle_distinct"],"separated_triangle":raw[c][t]["triangle_separated"],
                    "held_minus_clean":raw[c][t]["frozen_one"]-pure[t]["one_in_representative"]} for c in w}
            if t<4:
                for c in w:obs[c]["clock_split"]=raw[c][2*t]["frozen_one"]-raw[c][t]["both_mobile"]
                if min(z["clock_split"] for z in obs.values())<-2e-9:raise ArithmeticError("negative commutator norm")
            out.append((shape,t,"clean",pure[t]["one_in_representative"],0.))
            for key in next(iter(obs.values())):
                mean=math.fsum(w[c]*obs[c][key] for c in w)
                se=0. if exact else math.sqrt(math.fsum(w[c]*(obs[c][key]-mean)**2 for c in w)/(ns-1))
                out.append((shape,t,key,mean,se))
            if t==1:print(f"{shape} lag 1: "+", ".join(f"{a[2]}={a[3]:.8f}" for a in out[-8:]))
    write("lag-summary.csv",("graph","t","observable","estimate","disorder_se"),out)


def direct():
    """Independently pair every physical cube report with all 256 planted spin configurations."""
    g=Graph("2x2x2");states=1<<g.n;reports=1<<g.m;raw=g.tables[1]
    cut=[sum((((s>>i)^(s>>j))&1)<<e for e,(i,j) in enumerate(g.edges)) for s in range(states)]
    obs=[g.n-2*s.bit_count() for s in range(states)]
    V=math.fsum(g.tables[0][z.bit_count()]*v*v for z,v in zip(cut,obs,strict=True))/sum(g.tables[0][z.bit_count()] for z in cut)
    q2=[];c4=[];mass=[]
    for q in range(reports):
        cond=[raw[(q^s).bit_count()] for s in cut];Z=sum(cond)
        a=sum(w*v*v for w,v in zip(cond,obs,strict=True))/(Z*V)
        b=sum(w*v**4 for w,v in zip(cond,obs,strict=True))/(Z*V**2)
        q2.append(a);c4.append(3*a*a-b);mass.append(raw[q.bit_count()]*Z)
    total=sum(mass);J=[];F=[];H=[];fc=[]
    for q in range(reports):
        base=raw[q.bit_count()];j=flip=h=changed=0.
        for s in cut:
            other=q^s;weight=base*raw[other.bit_count()]/total
            j+=weight*(q2[q]-q2[other])**2/2;flip+=weight*((c4[q]<0)!=(c4[other]<0))
            h+=weight*s.bit_count()/g.m;changed+=weight*(other!=q)
        J.append(j);F.append(flip);H.append(h);fc.append(changed)
    results=dict(thermal=math.fsum(m*x/total for m,x in zip(mass,c4,strict=True)),
                 negative_disorder=-3*(math.fsum(m*x*x/total for m,x in zip(mass,q2,strict=True))-1),
                 gauge_swap=math.fsum(J),sign_change_lo=math.fsum(F),swapped_bond_fraction=math.fsum(H),nonidentity_probability=math.fsum(fc))
    ref=next(x for x in read("summary.csv") if x["graph"]==g.shape)
    for k in ("thermal","negative_disorder","gauge_swap","sign_change_lo"):
        if abs(results[k]-float(ref[k]))>2e-10:raise ArithmeticError("direct planted swap mismatch")
    # Separate complete FK disclosure on this same graph. The posterior colors of
    # open clusters are independent fair signs, so its conditional deficit is nonnegative.
    fk=[];v=math.expm1(2*float(BETA))
    for mask in range(1<<g.m):
        parent=list(range(g.n))
        def root(j):
            while j!=parent[j]:j=parent[j]
            return j
        for e,(i,j) in enumerate(g.edges):
            if mask>>e&1:parent[root(i)]=root(j)
        sizes=list(Counter(root(j) for j in range(g.n)).values());w=v**mask.bit_count()*2**len(sizes)
        fk.append((w,sum(s*s for s in sizes)/V,2*sum(s**4 for s in sizes)/V**2,sum(s**3 for s in sizes)/V**1.5))
    z=math.fsum(y[0] for y in fk);mean=math.fsum(w*q for w,q,k,t in fk)/z
    results["fk_thermal"]=math.fsum(w*k for w,q,k,t in fk)/z
    results["fk_negative_disorder"]=-3*math.fsum(w*(q-mean)**2 for w,q,k,t in fk)/z
    results["fk_triangle"]=math.fsum(w*t for w,q,k,t in fk)/z
    if abs(results["fk_thermal"]+results["fk_negative_disorder"]-float(ref["binder"]))>2e-10:raise ArithmeticError("FK posterior mismatch")
    six=next(mask for code,mask,mult,nf in g.classes if nf==6);edges=set(g.edges)
    far=[tri for tri in combinations(range(g.n),3) if all(e not in edges for e in combinations(tri,2))]
    far_pairs={e for tri in far for e in combinations(tri,2)}
    for i,j in far_pairs:
        coeff=[0]*(g.m+1)
        for s,e in enumerate(cut):coeff[(e^six).bit_count()]+=1-2*(((s>>i)^(s>>j))&1)
        if any(coeff):raise ArithmeticError("nonzero face diagonal in the fully frustrated cube")
    results["zero_diagonal_polynomials"]=len(far_pairs)
    print(f"cube: {reports} reports x {states} planted spins",results)
    write("direct.csv",("graph","disorders","planted_spins",*results),[(g.shape,reports,states,*results.values())])


def finish():
    previous=read("cost.csv");stages={r["stage"] for r in previous}
    if "dynamic" not in stages:raise ValueError("wait for the full production archive")
    if "independent_cube" in stages or "leakage" in stages:raise ValueError("supplement already completed")
    spent=math.fsum(float(r["cpu_seconds"]) for r in previous);start=cpu();tic=cpu(),time.monotonic()
    rows=[]
    with tempfile.TemporaryDirectory(prefix="ising-gauge-local-") as td:
        exe=Path(td)/"radial-gauge"
        subprocess.run([os.environ.get("CXX","c++"),"-O3","-ffp-contract=off","-std=c++20",str(HERE/(STEM+".cpp")),"-o",str(exe)],check=True)
        for shape in SHAPES:
            limit=int(CAP-spent-(cpu()-start)-3);g=Graph(shape)
            if limit<1:raise RuntimeError("no CPU time for the spin-space response")
            p=subprocess.run([str(exe),"leakage",str(limit)],input=g.payload(g.classes),text=True,capture_output=True,check=True)
            for r in csv.reader(p.stdout.splitlines()):
                if r[0]!="L":raise ValueError("unexpected response")
                rows.append((shape,*r[1:]))
    write("curvature.csv.gz",("graph","code","slope","total","linear_curvature","nonlinear_curvature","inverse_residual"),rows)
    static_summary(sector_data())
    extra=[("leakage","all",len(rows),cpu()-tic[0],time.monotonic()-tic[1])]
    tic=cpu(),time.monotonic();direct();extra.append(("independent_cube","2x2x2",4096,cpu()-tic[0],time.monotonic()-tic[1]))
    write("cost.csv",CCOLS,[tuple(r[c] for c in CCOLS) for r in previous]+extra)


def transport():
    prior=read("cost.csv");old=read("curvature.csv.gz");start=cpu(),time.monotonic()
    if "far_t3" in old[0] or any(r["stage"]=="distance" for r in prior):raise ValueError("distance archive already present")
    spent=sum(float(r["cpu_seconds"]) for r in prior);tab={}
    with tempfile.TemporaryDirectory(prefix="ising-gauge-distance-") as tmp:
        exe=Path(tmp)/"radial-gauge"
        subprocess.run([os.environ.get("CXX","c++"),"-O3","-ffp-contract=off","-std=c++20",str(HERE/(STEM+".cpp")),"-o",str(exe)],check=True)
        for shape in SHAPES:
            g=Graph(shape);remaining=int(CAP-spent-(cpu()-start[0])-3)
            if remaining<1:raise RuntimeError("distance work reached the CPU cap")
            p=subprocess.run([str(exe),"distance",str(remaining)],input=g.payload(g.classes),text=True,capture_output=True,check=True)
            for tag,code,third,err in csv.reader(p.stdout.splitlines()):
                if tag!="D":raise ValueError("unexpected distance observable")
                tab[shape,code]=(third,err)
    cols=tuple(old[0]);write("curvature.csv.gz",(*cols,"far_t3","early_derivative_error"),[(*[r[k] for k in cols],*tab[r["graph"],r["code"]]) for r in old])
    extra=("distance","all",len(old),cpu()-start[0],time.monotonic()-start[1]);write("cost.csv",CCOLS,[tuple(r[c] for c in CCOLS) for r in prior]+[extra])
    print("separated triangle cubic coefficient and exact propagation zeros retained")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("action",choices=("compute","summary","direct","finish","transport"));p.add_argument("--out-dir",type=Path,default=OUT);args=p.parse_args()
    OUT=args.out_dir
    if args.action=="compute":OUT.mkdir(parents=True,exist_ok=True)
    if args.action=="compute":compute()
    elif args.action=="summary":
        data=sector_data();static_summary(data)
        if path("lag.csv.gz").exists():lag_summary(data)
    elif args.action=="direct":direct()
    elif args.action=="finish":finish()
    elif args.action=="transport":transport()
