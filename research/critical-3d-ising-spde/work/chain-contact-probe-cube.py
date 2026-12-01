# /// script
# dependencies = ["numpy"]
# ///
"""Positive finite mask convolution for every disjoint terminal pairing of the simple 2³ cube."""
import argparse,base64,csv,gzip,itertools,math,shutil,subprocess,tempfile
from collections import defaultdict
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
PREFIX=ROOT/"output"/"chain-contact-probe-cube"
LEVEL=("1","1.5","2","4","inf")
PAIRS=list(itertools.combinations(range(8),2))
BETA=.221654626
FEATURES=("both_short","interval_hit","odd_inner_hit","odd_hit_any_site","interval_and_odd_inner_hit",
          "interval_and_odd_hit_any_site","retained_hit","interval_count","retained_count","retained_count2","all_candidates_retained_hit")

def target(suffix):
    return PREFIX.with_name(PREFIX.name+"-"+suffix)
def write(path,rows):
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def load(path):
    with path.open() as f:return list(csv.DictReader(f))
def mask_functions():
    x=np.arange(512);i=x&15;o=(x>>4)&15;flag=x>=256
    ca=i[:,None]&i[None,:];co=o[:,None]&o[None,:];s=ca&co
    pop=np.array([k.bit_count() for k in range(16)])
    ev=(ca!=0);native=co!=0;anyn=native|flag[:,None]|flag[None,:]
    values=(np.ones_like(ev),ev,native,anyn,ev&native,ev&anyn,s>0,pop[ca],pop[s],pop[s]**2,ev&(ca==s))
    return [v.astype(float) for v in values]
def read_spectra():
    out=defaultdict(list)
    with gzip.open(target("spectrum.csv.gz"),"rt") as f:
        for z in csv.DictReader(f):
            k=tuple(int(z[a]) for a in ("x","y"))
            out[k].append((int(z["heat_bin"]),int(z["interval_interior"]),int(z["odd_root"]),float(z["mass"])))
    return {k:np.asarray(v) for k,v in out.items()}
def compress_rec(spec,allowed,foreign):
    compressed=np.array([sum(bool(m>>k&1)<<n for n,k in enumerate(allowed)) for m in range(256)])
    cat,I,O=spec[:,:3].astype(int).T;w=spec[:,3]
    i=compressed[I];o=compressed[O]+16*((O&foreign)!=0)
    key=i+16*o
    full=np.bincount(cat*512+key,w,minlength=5*512).reshape(5,512).cumsum(0)
    # Original odd rooted component and endpoint-biased report are now independent marginals.
    interval=np.bincount(cat*16+i,w,minlength=5*16).reshape(5,16).cumsum(0)
    ow=np.bincount(o,w,minlength=32)
    prod=(interval[:,None,:]*ow[None,:,None]).reshape(5,512)
    return full,prod
def bilinear(spectra,features,order):
    e,f=order;ends=(*e,*f);free=[k for k in range(8) if k not in ends]
    bits=lambda x:sum(1<<k for k in x)
    x,baseline1=compress_rec(spectra[e],free,bits(f));y,baseline2=compress_rec(spectra[f],free,bits(e))
    terms=np.array([np.sum((x@A)*y,axis=1) for A in features]).T
    # Positive finite sums. Directly summing the nonzero indicator keeps rare exact zeros exact.
    dec=np.sum((baseline1@features[6])*baseline2,axis=1)
    return np.column_stack([terms,dec])
def group_key(pp):
    maps=[]
    for perm in itertools.permutations(range(3)):
        for flip in range(8):
            trans=lambda k:flip^sum(((k>>j)&1)<<i for i,j in enumerate(perm))
            maps.append(tuple(sorted(tuple(sorted(trans(x) for x in e)) for e in pp)))
    return min(maps)
def textpair(pp):return "|".join("".join(map(str,e)) for e in pp)
def describe(e,f):
    distances=lambda a,b:(a^b).bit_count()
    return (distances(*e),distances(*f),"/".join(str(x) for x in sorted(distances(i,j) for i in e for j in f)))
def ht():
    bsum=np.zeros(256);edges=[(i,j) for i,j in PAIRS if (i^j).bit_count()==1]
    t=math.tanh(BETA)
    for eta in range(4096):
        bd=0
        for k,(i,j) in enumerate(edges):
            if eta>>k&1:bd^=(1<<i)|(1<<j)
        bsum[bd]+=t**eta.bit_count()
    return bsum/bsum[0]
def raw_data(stem):
    with gzip.open(ROOT/"output"/"forest-chain-probe.tree.csv.gz","rt") as f:
        rec=next(r for r in csv.DictReader(f) if r["box"]=="2x2x2" and r["probe"]=="flat" and r["policy"]=="lex")
    if base64.b64decode(rec["actions_base64"])!=Path(stem+"-actions.bin").read_bytes():raise ArithmeticError("archived Lex tree changed")
    for suffix in ("audit.csv","pair.csv"):shutil.copyfile(stem+"-"+suffix,target(suffix))
    with open(stem+"-spectrum.csv","rb") as source,open(target("spectrum.csv.gz"),"wb") as sink:
        with gzip.GzipFile(filename="",fileobj=sink,mode="wb",mtime=0,compresslevel=9) as zipped:shutil.copyfileobj(source,zipped)
def produce():
    with tempfile.TemporaryDirectory(prefix="ising-chain-contact-cube-") as tmp:
        tmp=Path(tmp);binary=tmp/"cube";stem=str(tmp/"raw")
        subprocess.run(["c++","-std=c++20","-O3","-Wno-return-type",str(ROOT/"work"/"chain-contact-probe-cube.cpp"),"-o",str(binary)],check=True)
        subprocess.run([binary,stem],check=True);raw_data(stem)
def ratio(a,b):return a/b if b>0 else ""
def rows(pp,entries,g4):
    dz=describe(*pp) if pp else ("","","")
    dic=dict(pairing=textpair(pp) if pp else "all_four_distinct",distance1=dz[0],distance2=dz[1],cross_distance=dz[2],
             embedding_count=len(entries),flat_endpoint_mass=sum(x[1] for x in entries),integer_switch_prob=g4)
    tot=sum(x[1] for x in entries);vals=sum(weight*pr for pr,weight in entries)/tot
    for ix,c in enumerate(LEVEL):
        q,I,oi,oa,ioi,ioa,ao,count,kept,kept2,allgood,control=vals[ix]
        out=dict(**dic,heat_cut=c)
        for name,num in zip((*FEATURES,"retained_with_independent_odd"),vals[ix]):out[name]=num
        out.update(interval_hit_given_short=ratio(I,q),retained_hit_given_short=ratio(ao,q),odd_inner_given_short=ratio(oi,q),
                   odd_any_given_short=ratio(oa,q),retained_given_candidate=ratio(ao,I),odd_inner_given_candidate=ratio(ioi,I),
                   odd_any_given_candidate=ratio(ioa,I),all_retained_given_candidate=ratio(allgood,I),
                   retained_per_candidate=ratio(kept,count),candidate_count_given_hit=ratio(count,I),retained_count_given_candidate=ratio(kept,I),
                   conditional_count_second_moment_bound=ratio(kept**2,kept2*I),
                   detached_retained_given_candidate=ratio(control,I),lift_to_detached=ratio(ao,control))
        yield out
def run():
    s=read_spectra();K=mask_functions();cor=ht();pairidx=lambda p:sum(1<<v for v in p)
    G=lambda p:cor[pairidx(p)]
    v=8+2*sum(G(p) for p in PAIRS);summary=defaultdict(list);switch=defaultdict(list);records=[];global_entries=[];refs=[]
    for e,f in itertools.combinations(PAIRS,2):
        if len(set(e+f))<4:continue
        p=(e,f);key=group_key(p);vals=bilinear(s,K,p);wt=8*G(e)*G(f)/v**2
        j,k=e;l,m=f;connected=(G(e)*G(f)+G((j,l))*G((k,m))+G((j,m))*G((k,l))-cor[pairidx(e+f)])/(2*G(e)*G(f))
        if vals[-1,3]>connected+1e-12:raise ArithmeticError("integer switching bound")
        summary[key].append((vals,wt));switch[key].append(connected)
        records+=list(rows(p,[(vals,wt)],connected))
        global_entries.append((vals,wt));refs.append((wt,connected))
    grouped=[]
    for key,b in sorted(summary.items()):grouped+=list(rows(key,b,np.mean(switch[key])))
    grouped+=list(rows(None,global_entries,sum(p*q for p,q in refs)/sum(p for p,q in refs)))
    write(target("pairing.csv"),records);write(target("class.csv"),grouped)
    cases=defaultdict(float)
    for i,j,k,l in itertools.product(range(8),repeat=4):
        a={i,j};b={k,l};p=(1 if i==j else G((i,j)))*(1 if k==l else G((k,l)))/v**2
        cases[(int(i==j)+int(k==l),len(a&b),len(a|b))]+=p
    write(target("endpoint-case.csv"),[dict(diagonal_pairs=k[0],shared_endpoints=k[1],distinct_sites=k[2],magnetic_probability=p) for k,p in sorted(cases.items())])
    if not(abs(sum(cases.values())-1)<1e-12 and abs(cases[(0,0,4)]-sum(p for p,x in refs))<1e-12):raise ArithmeticError("mixed-endpoint marginal")
    print("pairings",len(global_entries),"orbits",len(summary),"complete source mass",v,"P(four distinct)",sum(w for w,_ in refs),flush=True)
    for r in grouped:
        if r["heat_cut"]=="1":
            print(r["pairing"],r["embedding_count"],"short",r["both_short"],"hit",r["interval_hit"],"same",r["retained_hit"],"ret",r["retained_given_candidate"],"detached",r["detached_retained_given_candidate"],flush=True)
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--existing",action="store_true");args=ap.parse_args()
    if not args.existing:produce()
    run()
