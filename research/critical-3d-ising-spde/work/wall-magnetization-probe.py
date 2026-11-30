"""Hard exterior wall magnetization, physical-time brackets and common-disorder comparisons."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
from functools import lru_cache
import gzip
import io
from itertools import groupby,product
import math
import os
from pathlib import Path
import resource
import runpy
import shutil
from statistics import fmean,stdev
import subprocess
import tempfile
import time


HERE=Path(__file__).resolve().parent
OUT=HERE.parent/"output"
VOLUME=runpy.run_path(str(HERE/"lobe-volume.py"))
SMALL=runpy.run_path(str(HERE/"quenched-volume.py"))
SCREEN=SMALL["SCALE"]["SCREEN"]
RAW=OUT/"wall-magnetization-probe.csv.gz"
TIME=OUT/"wall-magnetization-probe.time.csv.gz"
COST=OUT/"wall-magnetization-probe.cost.csv"
STATS=OUT/"wall-magnetization-probe.summary.csv"
FLAT=OUT/"wall-magnetization-probe.flat.csv.gz"
SEED_F,SEED_H=781320774316000,984180774316000
CAP=5040
GEOMETRIES=((6,"taper"),(6,"uniform"),(12,"taper"),(20,"taper"),(28,"taper"))
PLAN={(6,"taper"):512,(6,"uniform"):512,(12,"taper"):384,(20,"taper"):256,(28,"taper"):96}
COST_COLS=("stage","R","shape","trial","timelines","horizon","all_coalesced","cpu","wall")
OBS=("zero","base","width0","width1","rp","rm","wp","wm","wp2","wm2")
ID=("R","shape","field","chain","field_seed","heat_seed")
RAW_COLS=(*ID,"block","variant","horizon","full",*OBS)
TIME_COLS=(*ID,"elapsed_units",*(f"y{j}" for j in range(8)))


def cpu():
    own=resource.getrusage(resource.RUSAGE_SELF);child=resource.getrusage(resource.RUSAGE_CHILDREN)
    return own.ru_utime+own.ru_stime+child.ru_utime+child.ru_stime


def costs(path):
    if path.exists():
        with path.open(newline="") as f:return list(csv.DictReader(f))
    return []


def charge(path,stage,R,shape,trial,count,horizon,full,start):
    rows=costs(path);used=cpu()-start[0];wall=time.monotonic()-start[1]
    vals=(stage,R,shape,trial,count,horizon,full,f"{used:.5f}",f"{wall:.5f}")
    rows.append(dict(zip(COST_COLS,vals,strict=True)))
    SCREEN["BILAYER"]["write_csv"](path,COST_COLS,rows)
    return used,wall


def calibration(R):
    if R==6:return SCREEN["calibration"](6,6)
    if R==28:return VOLUME["table"](VOLUME["CAL"],28)
    b=SMALL["BOXES"][R];return SMALL["read_cal"](b,b.archive(".cal.csv"))


def uniform_cal():
    with (OUT/"annular-probe.ext-cal.csv").open(newline="") as f:
        row=next(r for r in csv.DictReader(f) if r["R"]=="6")
    return float(row["chi_used"]),float(row["se"])


def binary(tmp):
    exe=Path(tmp)/"wall-magnetization"
    subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++20",str(HERE/"wall-magnetization-probe.cpp"),"-o",str(exe)],check=True)
    return exe


def seeds(R,i,c):
    z=R*100000+i
    return SEED_F+z,SEED_H+8*z+c


def trial(exe,R,shape,i,c,table,limit,horizon_cap=128):
    field,heat=seeds(R,i,c);chi,se=uniform_cal()
    args=(exe,R,shape,field,heat,chi,se,8,horizon_cap,max(1,math.floor(limit)))
    p=subprocess.run(list(map(str,args)),input=table,text=True,capture_output=True,check=True)
    raw=[];hist=[]
    for row in csv.reader(p.stdout.splitlines()):
        ident=(R,shape,i,c,field,heat)
        if row[0]=="time":hist.append((*ident,*row[1:]))
        else:raw.append((*ident,*row))
    return raw,hist,int(raw[0][8]),int(raw[0][9])


def benchmark(cost):
    if costs(cost):raise ValueError("use a fresh cost file for a new benchmark")
    with tempfile.TemporaryDirectory(prefix="ising-wall-m-") as tmp:
        start=cpu(),time.monotonic();exe=binary(tmp);charge(cost,"compile",0,"none",0,0,0,0,start)
        for R,shape in GEOMETRIES:
            tab=SCREEN["table"](calibration(R))
            for j in range(2):
                start=cpu(),time.monotonic()
                _,_,h,co=trial(exe,R,shape,80001+j,0,tab,210,64)
                used,elapsed=charge(cost,"blind",R,shape,j,1,h,co,start)
                print(f"R={R} {shape}: CPU {used:.3f}s, elapsed {elapsed:.3f}s, CFTP depth {h} blocks, full {co}",flush=True)


def budget(cost):
    by=defaultdict(list)
    for r in costs(cost):
        if r["stage"]=="blind":by[int(r["R"]),r["shape"]].append(float(r["cpu"]))
    if any(len(by[k])!=2 for k in PLAN):raise ValueError("incomplete blind timers")
    return sum(2*n*fmean(by[k]) for k,n in PLAN.items()),sum(2*n*max(by[k]) for k,n in PLAN.items())


def compact(rows):
    alt=defaultdict(list);out=[]
    for row in rows:
        b,v=map(int,row[6:8]);
        if not v:out.append(row)
        else:alt[b//4,v].append(row)
    for (half,v),seq in sorted(alt.items()):
        if len(seq)!=4:raise ValueError("incomplete thermal block")
        means=[fmean(map(float,z)) for z in zip(*(r[10:] for r in seq),strict=True)]
        out.append((*seq[0][:6],-1-half,v,*seq[0][8:10],*means))
    return out


def append_archive(path,member):
    # Only complete field groups are visible. Python gzip reads all concatenated members.
    with tempfile.NamedTemporaryFile("wb",dir=path.parent,delete=False) as f:
        if path.exists():
            with path.open("rb") as old:shutil.copyfileobj(old,f)
        with member.open("rb") as added:shutil.copyfileobj(added,f)
        name=f.name
    os.chmod(name,0o644);os.replace(name,path)


def production(raw,physical,cost):
    budget(cost);initial=costs(cost)
    done={(int(r["R"]),r["shape"]) for r in initial if r["stage"]=="production"}
    if any(r["stage"]=="partial" for r in initial):raise RuntimeError("budget already ended with partial output")
    if bool(done)!=raw.is_file() or raw.is_file()!=physical.is_file():raise ValueError("cost and data archives disagree")
    if done==set(PLAN):raise ValueError("all locked groups are already archived")
    prior=sum(float(r["cpu"]) for r in initial);start=cpu(),time.monotonic()
    with tempfile.TemporaryDirectory(prefix="ising-wall-m-") as root,ThreadPoolExecutor(2) as pool:
        tmp=Path(root);exe=binary(tmp);charge(cost,"production_compile",0,"none",0,0,0,0,start)
        for (R,shape),n in PLAN.items():
            if (R,shape) in done:continue
            tic=cpu(),time.monotonic();table=SCREEN["table"](calibration(R));max_h=coalesced=completed=0
            mr,mp=tmp/"raw.gz",tmp/"physical.gz"
            with gzip.open(mr,"wt",newline="",compresslevel=5) as f,gzip.open(mp,"wt",newline="",compresslevel=5) as h:
                rw=csv.writer(f,lineterminator="\n");tw=csv.writer(h,lineterminator="\n")
                if not raw.exists():rw.writerow(RAW_COLS);tw.writerow(TIME_COLS)
                for i in range(n):
                    remaining=CAP-prior-(cpu()-start[0])-35
                    if remaining<2:break
                    tasks=[pool.submit(trial,exe,R,shape,i,c,table,remaining/2) for c in (0,1)]
                    try:runs=[job.result() for job in tasks]
                    except subprocess.CalledProcessError as err:
                        if err.returncode not in (-9,-24):raise
                        for job in tasks:
                            try:job.result()
                            except subprocess.CalledProcessError:pass
                        break
                    for values,history,horizon,full in runs:
                        rw.writerows(compact(values));tw.writerows(history)
                        max_h=max(max_h,horizon);coalesced+=full
                    completed+=1
                    if (i+1)%max(16,n//4)==0 or i+1==n:
                        print(f"R={R} {shape}: {i+1}/{n} fields, {coalesced}/{2*completed} CFTP maps fully coalesced",flush=True)
            append_archive(raw,mr);append_archive(physical,mp)
            stage="production" if completed==n else "partial"
            used,wall=charge(cost,stage,R,shape,completed,completed*2,max_h,coalesced,tic)
            print(f"R={R} {shape} sealed: {used:.2f} CPU s, {wall:.2f} elapsed s",flush=True)
            if completed!=n:raise RuntimeError("CPU ceiling; completed fields retained")


def archive(path,cost):
    complete={(int(r["R"]),r["shape"]):int(r["trial"]) for r in costs(cost) if r["stage"] in ("production","partial")}
    groups=defaultdict(lambda:defaultdict(dict));minimum={}
    with gzip.open(path,"rt",newline="") as f:
        key=lambda r:(int(r["R"]),r["shape"],int(r["field"]),int(r["chain"]))
        for (R,shape,i,c),seq in groupby(csv.DictReader(f),key):
            records=defaultdict(list);nv=15 if shape=="uniform" else 13
            for r in seq:
                if (int(r["field_seed"]),int(r["heat_seed"]))!=seeds(R,i,c):raise ValueError("wrong field seed")
                v=int(r["variant"]);b=int(r["block"])
                if b!=(len(records[v]) if v==0 else -1-len(records[v])):raise ValueError("wrong calibration window")
                z=tuple(float(r[k]) for k in OBS)
                if not all(map(math.isfinite,z)) or min(z[6:])<=0:raise ValueError("invalid weight")
                if int(r["full"]) and max(abs(z[2]),abs(z[3]))>1e-12:raise ValueError("coalesced sample has nonzero width")
                records[v].append(z)
            if set(records)!=set(range(nv)) or any(len(z)!=(2 if v else 8) for v,z in records.items()):
                raise ValueError("incomplete calibrated chain")
            by={v:tuple(map(fmean,zip(*rs,strict=True))) for v,rs in records.items()}
            minimum[R,shape]=min(minimum.get((R,shape),1.),min(min(z[6]**2/z[8],z[7]**2/z[9]) for z in by.values()))
            if c in groups[R,shape][i]:raise ValueError("duplicate thermal path")
            groups[R,shape][i][c]=by
    if set(groups)!=set(complete):raise ValueError("unmatched cost or raw group")
    for k,field in groups.items():
        if set(field)!=set(range(complete[k])) or any(set(z)!={0,1} for z in field.values()):raise ValueError("incomplete disorder group")
    return groups,minimum


def field_values(pair,v):
    z=[pair[c][v] for c in (0,1)]
    def observation(row):
        zero,base,w0,w1,rp,rm,wp,wm,_,_=row
        p,m=rp/wp,rm/wm
        h=(p-m)/2 if v else base
        return dict(zero=zero,field=h,plus=p,minus=m,width0=w0,width1=w1)
    a,b=map(observation,z)
    mid={k:(a[k]+b[k])/2 for k in a}
    if v:
        # Combine independent histories in each physical partition-function ratio,
        # then remove its leading inverse-sample-size bias with the two halves.
        for name,iw,iq in (("plus",6,4),("minus",7,5)):
            pooled=(z[0][iq]+z[1][iq])/(z[0][iw]+z[1][iw])
            mid[name]=2*pooled-mid[name]
        mid["field"]=(mid["plus"]-mid["minus"])/2
    return mid,(a,b)


def quantities(z):
    zero=z["zero"];h=z["field"]
    return dict(zero=(zero,1),field=(h,1),change=(h-zero,1),relative=(h-zero,zero),
                plus=(z["plus"],1),minus=(z["minus"],1),center=((z["plus"]+z["minus"])/2,1),
                width0=(z["width0"],1),width1=(z["width1"],1))


def stats(centers,pairs):
    den=fmean(z[1] for z in centers);value=fmean(z[0] for z in centers)/den
    score=lambda z:(z[0]-value*z[1])/den
    n=len(centers);prod=stdev(map(score,centers))/math.sqrt(n)
    thermal=math.sqrt(fmean((score(a)-score(b))**2/4 for a,b in pairs)/n)
    return value,prod,thermal,math.sqrt(max(0.,prod**2-thermal**2))


def variation(records):
    # Center the cross-history product by the same two per-history estimators,
    # including when their calibration weights require thermal normalization.
    x=[(a["field"]+b["field"])/2 for m,(a,b) in records];n=len(x)
    square=(sum(x)**2-sum(v*v for v in x))/(n*(n-1))
    return fmean(a["field"]*b["field"] for m,(a,b) in records)-square


def calibration_error(variants,shape):
    jack=SCREEN["BILAYER"]["jack"](variants[1:13])
    external=abs(variants[13]-variants[14])/2 if shape=="uniform" else 0.
    return math.hypot(jack,external),jack,external


def static_series(fields,shape):
    nv=15 if shape=="uniform" else 13
    series=[];values={};stored={}
    for v in range(nv):
        records=[field_values(pair,v) for j,pair in sorted(fields.items())]
        center=[quantities(z) for z,_ in records]
        if v==0:
            pairs=[(quantities(a),quantities(b)) for m,(a,b) in records]
            for k in center[0]: stored[k]=stats([z[k] for z in center],[(a[k],b[k]) for a,b in pairs])
            est=variation(records)
            sigma=SCREEN["BILAYER"]["jack"]([variation(records[:j]+records[j+1:]) for j in range(len(records))])
            stored["disorder_variance"]=(est,sigma,None,None)
            stored["zero"]=(stored["zero"][0],stored["zero"][1],stored["zero"][1],0.)
        row={k:fmean(z[k][0] for z in center)/fmean(z[k][1] for z in center) for k in center[0]}
        row["disorder_variance"]=variation(records);series.append(row)
    for k,(point,prod,thermal,disorder) in stored.items():
        cal,source,chi=calibration_error([a[k] for a in series],shape)
        values[k]=(point,prod,thermal,disorder,cal,source,chi,math.hypot(prod,cal))
    return values


def time_series(path,cost,stationary=None):
    completed={(int(r["R"]),r["shape"]):int(r["trial"]) for r in costs(cost) if r["stage"] in ("production","partial")}
    groups=defaultdict(lambda:defaultdict(dict))
    with gzip.open(path,"rt",newline="") as f:
        for r in csv.DictReader(f):
            R,shape,i,c,j=int(r["R"]),r["shape"],int(r["field"]),int(r["chain"]),int(r["elapsed_units"])
            if (int(r["field_seed"]),int(r["heat_seed"]))!=seeds(R,i,c):raise ValueError("wrong path history")
            y=[float(r[f"y{k}"]) for k in range(8)]
            z={}
            for t,p in (("zero",0),("field",4)):
                low=(y[p]-y[p+3])/2;up=(y[p+1]-y[p+2])/2
                if up<low-1e-12:raise ValueError("inverted monotone bounds")
                z[t+"_low"],z[t+"_up"],z[t+"_width"]=low,up,up-low
                if stationary is not None:
                    equilibrium=stationary[R,shape][i][c][0][int(t=="field")]
                    z[t+"_upper_excess"]=up-equilibrium
                    z[t+"_equilibrium_above_lower"]=equilibrium-low
            if c in groups[R,shape,j][i]:raise ValueError("repeated physical path")
            groups[R,shape,j][i][c]=z
    for (R,shape,j),fs in groups.items():
        if j not in (1,2,4,8) or set(fs)!=set(range(completed[R,shape])):raise ValueError("incomplete physical window")
    if len(groups)!=4*len(completed):raise ValueError("missing physical time")
    result={}
    for k,fields in groups.items():
        result[k]={}
        for metric in next(iter(fields.values()))[0]:
            p=[((z[0][metric],1),(z[1][metric],1)) for z in fields.values()]
            m=[((a[0]+b[0])/2,1) for a,b in p]
            value,prod,thermal,disorder=stats(m,p)
            if metric.startswith("zero"):thermal,disorder=prod,0.
            result[k][metric]=(value,prod,thermal,disorder,None,None,None,prod)
    return result


def uniform_contrast(groups):
    a=groups[6,"taper"];b=groups[6,"uniform"]
    if a.keys()!=b.keys():raise ValueError("unpaired uniform fields")
    collected={"field":[],"relative":[]};noise={}
    for v in range(15):
        centers={k:[] for k in collected};pairs={k:[] for k in collected}
        for i in a:
            p,ps=field_values(a[i],v if v<13 else 0);q,qs=field_values(b[i],v)
            if v==0 and abs(p["zero"]-q["zero"])>1e-12:raise ValueError("common zero-field clock disagreement")
            for k in centers:
                den=lambda x:x["zero"] if k=="relative" else 1.
                centers[k].append((q["field"]-p["field"],den(p)))
                pairs[k].append(tuple((y["field"]-x["field"],den(x)) for x,y in zip(ps,qs,strict=True)))
        for k in centers:
            z=stats(centers[k],pairs[k]);collected[k].append(z[0]);
            if v==0:noise[k]=z
    out={}
    for k,series in collected.items():
        val,prod,thermal,disorder=noise[k];cal,source,chi=calibration_error(series,"uniform")
        out[k]=(val,prod,thermal,disorder,cal,source,chi,math.hypot(prod,cal))
    return out


def flat_task(exe,i,c,table,reference,limit):
    field,heat=seeds(6,i,c);chi,se=uniform_cal()
    args=(exe,6,"uniform-flat",field,heat,chi,se,8,128,max(1,math.floor(limit)))
    p=subprocess.run(list(map(str,args)),input=table,text=True,capture_output=True,check=True)
    out=defaultdict(list);checked=set();snapshot=None
    for r in csv.reader(p.stdout.splitlines()):
        if r[0]=="time":continue
        if r[0]=="spin-count":
            n=int(r[1]);vals=list(map(int,r[2:]));
            if len(vals)!=4+4*n or snapshot is not None:raise ValueError("invalid spin count")
            snapshot=(*vals[:4],*(" ".join(map(str,vals[4+j::4])) for j in range(4)))
            continue
        if r[0]=="flat":
            b,v,h,co=map(int,r[1:5]);out[v].append(tuple(map(float,r[5:])))
            if co!=1 or b!=len(out[v])-1:raise ValueError("flat replay changed thermal schedule")
        elif int(r[1])==0:
            b=int(r[0]);old=reference[i,c,b]
            if tuple(map(float,r[2:]))!=old:raise ValueError("replayed original magnetization blocks differ")
            checked.add(b)
    if checked!=set(range(8)) or set(out)!=set(range(3)) or any(len(z)!=8 for z in out.values()) or snapshot is None:raise ValueError("incomplete replay")
    return [(i,c,field,heat,v,*map(fmean,zip(*rows,strict=True)),*(snapshot if v==0 else ("",)*8)) for v,rows in sorted(out.items())]


def flat_replay(raw,path,cost):
    old=costs(cost)
    if path.exists() or any(r["stage"]=="flat_replay" for r in old):raise ValueError("flat readout already archived")
    start=cpu(),time.monotonic();prior=sum(float(r["cpu"]) for r in old);reference={}
    with gzip.open(raw,"rt",newline="") as f:
        for r in csv.DictReader(f):
            if r["R"]=="6" and r["shape"]=="uniform" and r["variant"]=="0":
                key=tuple(int(r[k]) for k in ("field","chain","block"))
                reference[key]=tuple(float(r[k]) for k in ("horizon","full",*OBS))
    n=PLAN[6,"uniform"]
    if len(reference)!=n*2*8:raise ValueError("need the entire original R6 uniform archive")
    table=SCREEN["table"](calibration(6));rows=[]
    with tempfile.TemporaryDirectory(prefix="ising-wall-flat-") as tmp,ThreadPoolExecutor(2) as pool:
        exe=binary(tmp)
        for i in range(n):
            available=(CAP-prior-(cpu()-start[0])-3)/2
            if available<1:raise RuntimeError("no replay budget remains")
            futures=[pool.submit(flat_task,exe,i,c,table,reference,available) for c in (0,1)]
            for f in futures:rows.extend(f.result())
    labels=("zero_plus","zero_minus","field_plus","field_minus")
    cols=("field","chain","field_seed","heat_seed","variant",*OBS,*("M_"+k for k in labels),*("orbit_"+k for k in labels))
    with tempfile.NamedTemporaryFile("wb",dir=path.parent,delete=False) as f:
        with gzip.GzipFile(filename="",mode="wb",fileobj=f,mtime=0) as packed:
            with io.TextIOWrapper(packed,encoding="utf8",newline="") as stream:
                w=csv.writer(stream,lineterminator="\n");w.writerow(cols);w.writerows(rows)
        name=f.name
    os.chmod(name,0o644);os.replace(name,path)
    charge(cost,"flat_replay",6,"uniform",n,2*n,0,2*n,start)
    print(f"Verified all {n*2*8} original nominal blocks bit for bit; the flat readouts use the same paths.")


def flat_summary(path):
    fs=defaultdict(lambda:defaultdict(dict))
    with gzip.open(path,"rt",newline="") as f:
        for r in csv.DictReader(f):
            i,c,v=(int(r[k]) for k in ("field","chain","variant"));fs[i][c][v]=tuple(float(r[k]) for k in OBS)
            if (int(r["field_seed"]),int(r["heat_seed"]))!=seeds(6,i,c):raise ValueError("flat-replay seed mismatch")
    if set(fs)!=set(range(PLAN[6,"uniform"])):raise ValueError("incomplete flat replay")
    result={};estimate=defaultdict(list)
    for v in (0,1,2):
        centers=defaultdict(list);pairs=defaultdict(list)
        for i,cs in sorted(fs.items()):
            z=[cs[c][v] for c in (0,1)];midzero=(z[0][0]+z[1][0])/2
            per=[(x[0],x[1] if not v else x[4]/x[6]-x[5]/x[7]) for x in z]
            field=(per[0][1]+per[1][1])/2
            if v:field=2*((z[0][4]+z[1][4])/(z[0][6]+z[1][6])-(z[0][5]+z[1][5])/(z[0][7]+z[1][7]))-field
            def metrics(a,b):return dict(zero=(a,1.),field=(b,1.),change=(b-a,1.),relative=(b-a,a))
            full=metrics(midzero,field);a,b=[metrics(*s) for s in per]
            for k,y in full.items():centers[k].append(y);pairs[k].append((a[k],b[k]))
        for k,vs in centers.items():
            value,prod,thermal,disorder=stats(vs,pairs[k]);estimate[k].append(value)
            if not v:result[k]=(value,prod,prod if k=="zero" else thermal,0. if k=="zero" else disorder)
    for k,z in list(result.items()):
        cal=abs(estimate[k][1]-estimate[k][2])/2
        result[k]=(*z,cal,0.,cal,math.hypot(z[1],cal))
    return result


@lru_cache(maxsize=None)
def binomial_interval(k,n):
    """Two-sided equal-tail Clopper–Pearson limits, by inversion of the binomial law."""
    logs=[math.lgamma(n+1)-math.lgamma(i+1)-math.lgamma(n-i+1) for i in range(n+1)]
    def inverse(lo,hi,increasing):
        left,right=0.,1.
        for _ in range(48):
            p=(left+right)/2;lp,lq=math.log(p),math.log1p(-p)
            val=sum(math.exp(logs[i]+i*lp+(n-i)*lq) for i in range(lo,hi+1))
            if (val<.025)==increasing:left=p
            else:right=p
        return (left+right)/2
    return 0. if not k else inverse(k,n,True),1. if k==n else inverse(0,k,False)


def reversals(raw,physical,flat,output):
    envelopes=defaultdict(lambda:defaultdict(dict))
    with gzip.open(physical,"rt",newline="") as f:
        for r in csv.DictReader(f):
            if r["elapsed_units"]=="8":
                key=int(r["R"]),r["shape"]
                envelopes[key][int(r["field"])][int(r["chain"])]=[float(r[f"y{k}"]) for k in range(8)]
    first=defaultdict(lambda:defaultdict(dict))
    with gzip.open(raw,"rt",newline="") as f:
        for r in csv.DictReader(f):
            if r["variant"]=="0" and r["block"]=="0":
                first[int(r["R"]),r["shape"]][int(r["field"])][int(r["chain"])]=(float(r["rp"]),float(r["rm"]),int(r["full"]))
    rows=[]
    for (R,shape),fields in envelopes.items():
        d=calibration(R);total=sum(n*b for n,b in d[2].values())/math.sqrt(d[1][0]);sites=sum(n for n,b in d[2].values())
        tol=4*sites*2**-52*total
        for t,offset in ((0,0),(1,4)):
            lower=upper=0
            for cs in fields.values():
                plus,minus=cs[0],cs[1]
                lower+=plus[offset+1]<minus[offset+2]-tol
                upper+=plus[offset]<=minus[offset+3]+tol
            n=len(fields);lo=binomial_interval(lower,n)[0];hi=binomial_interval(upper,n)[1]
            rows.append((R,shape,t,"core","time_R2_bracket",n,"","",lower,upper,"",lo,hi))
        blocks=first[R,shape]
        if blocks.keys()!=fields.keys():raise ValueError("unmatched equilibrium block and physical fields")
        crossed=sum(x[0][2] and x[1][2] and x[0][0]<x[1][1]-tol for x in blocks.values())
        n=len(blocks);lo=binomial_interval(crossed,n)[0]/8
        rows.append((R,shape,1,"core","first_equilibrium_block_union_bound",n,"","",crossed,"","",lo,1.))
    if flat.is_file():
        snapshots=defaultdict(dict)
        with gzip.open(flat,"rt",newline="") as f:
            for r in csv.DictReader(f):
                if r["variant"]=="0":snapshots[int(r["field"])][int(r["chain"])]=r
        meta=calibration(6)[2];fractions=[meta[j][1].as_integer_ratio() for j in range(len(meta))]
        den=max(q for p,q in fractions);weights=[p*(den//q) for p,q in fractions]
        for t,tag in ((0,"zero"),(1,"field")):
            for readout in ("flat","core"):
                lt=eq=0
                for cs in snapshots.values():
                    plus,minus=cs[0],cs[1]
                    if readout=="flat":delta=int(plus["M_"+tag+"_plus"])-int(minus["M_"+tag+"_minus"])
                    else:
                        p=map(int,plus["orbit_"+tag+"_plus"].split());m=map(int,minus["orbit_"+tag+"_minus"].split())
                        delta=sum(w*(x-y) for w,x,y in zip(weights,p,m,strict=True))
                    lt+=delta<0;eq+=delta==0
                n=len(snapshots);k=lt+eq;lo,hi=binomial_interval(k,n)
                rows.append((6,"uniform",t,readout,"independent_equilibria",n,lt,eq,k,k,k/n,lo,hi))
    if output:
        cols=("R","field_profile","t","source","measurement","fields","strictly_less","equal","definite","possible","estimate","lower95","upper95")
        SCREEN["BILAYER"]["write_csv"](output,cols,[dict(zip(cols,r,strict=True)) for r in rows])
    for r in rows:print(f"reversal R={r[0]} {r[1]} t={r[2]} {r[3]} {r[4]}: {r[8]}--{r[9]}/{r[5]}, interval [{r[-2]:.6f},{r[-1]:.6f}], ties={r[7]}")


def summary(raw,physical,cost,output,field_output=None,flat=FLAT):
    groups,minimum=archive(raw,cost);timed=time_series(physical,cost,groups);rows=[];scale={}
    columns=("R","shape","enlarged_R","time_over_R2","metric","estimate","production_se","thermal_se","disorder_se","calibration_se","source_calibration_se","chi_calibration_se","se")
    for (R,shape),fields in groups.items():
        values=static_series(fields,shape)
        if shape=="taper":scale[R]=values
        print(f"R={R} {shape} fields {len(fields)} minimum reweighting ESS {minimum[R,shape]:.6f}",
              " ".join(f"{k}={values[k][0]:.7f}({values[k][-1]:.7f})" for k in ("zero","field","change","relative","disorder_variance")))
        rows.extend((R,shape,"","equilibrium",k,*z) for k,z in values.items())
        for j in (1,2,4,8):rows.extend((R,shape,"",j/8,k,*z) for k,z in timed[R,shape,j].items())
    if (6,"uniform") in groups and (6,"taper") in groups:
        for k,z in uniform_contrast(groups).items():
            rows.append((6,"uniform_minus_taper","","equilibrium",k,*z));print(f"paired uniform-taper {k} {z[0]:.7f} ({z[-1]:.7f})")
    if flat.is_file():
        for k,z in flat_summary(flat).items():
            rows.append((6,"uniform_flat_full_gain","","equilibrium",k,*z));print(f"R6 flat full gain {k} {z[0]:.7f} ({z[-1]:.7f})")
    for a,b in zip(sorted(scale)[:-1],sorted(scale)[1:],strict=True):
        for k in ("zero","field","change","relative"):
            p,q=scale[a][k],scale[b][k];diff=q[0]-p[0]
            er=[math.hypot(x,y) for x,y in zip(p[1:],q[1:],strict=True)]
            rows.append((a,"scale_difference",b,"equilibrium",k,diff,*er));print(f"R{b}-R{a} {k} {diff:.7f} ({er[-1]:.7f})")
    if output:SCREEN["BILAYER"]["write_csv"](output,columns,[dict(zip(columns,r,strict=True)) for r in rows])
    if field_output:
        with tempfile.NamedTemporaryFile("wb",dir=field_output.parent,delete=False) as f:
            with gzip.GzipFile(filename="",mode="wb",fileobj=f,mtime=0) as packed:
                with io.TextIOWrapper(packed,encoding="utf8",newline="") as stream:
                    w=csv.writer(stream,lineterminator="\n")
                    w.writerow(("R","shape","field","field_seed","heat_0","heat_1","zero_0","zero_1","A_0","A_1","A","A_minus_zero","mu_plus","mu_minus"))
                    for (R,shape),fs in groups.items():
                        for i,cs in sorted(fs.items()):
                            m,(a,b)=field_values(cs,0);s0,h0=seeds(R,i,0);_,h1=seeds(R,i,1)
                            w.writerow((R,shape,i,s0,h0,h1,a["zero"],b["zero"],a["field"],b["field"],m["field"],m["field"]-m["zero"],m["plus"],m["minus"]))
            name=f.name
        os.chmod(name,0o644);os.replace(name,field_output)


def square_normals(seed):
    mask=(1<<64)-1
    def uniform():
        nonlocal seed
        seed=(seed+0x9e3779b97f4a7c15)&mask;x=seed
        x=((x^(x>>30))*0xbf58476d1ce4e5b9)&mask
        x=((x^(x>>27))*0x94d049bb133111eb)&mask
        return (((x^(x>>31))>>12)+.5)*2**-52
    out=[]
    for _ in range(2):
        r=math.sqrt(-2*math.log(uniform()));phi=2*math.pi*uniform();out.extend((r*math.cos(phi),r*math.sin(phi)))
    return out


def square_targets():
    states=list(product((-1,1),repeat=4)); beta=.221654626
    E=[beta*sum(s[i]*s[(i+1)%4] for i in range(4)) for s in states]
    m=[sum(s)/4 for s in states];free=[math.exp(e) for e in E]
    V=sum(w*y*y for w,y in zip(free,m,strict=True))/sum(free); w=.25/V
    g=square_normals(SEED_F+8871);target={};transient={}
    for tag,h,norm in (("zero",[0.]*4,V),("field",[z*math.sqrt(w) for z in g],V),("variant",[z*math.sqrt(.8*w) for z in g],1.04*V)):
        Y=[a/math.sqrt(norm) for a in m]
        thermal=[];paths={j:[] for j in (1,2,4,8)}
        for wall in (1,-1):
            H=[x+4*beta*wall for x in h]
            pi=[math.exp(e+sum(a*b for a,b in zip(s,H,strict=True))) for s,e in zip(states,E,strict=True)]
            thermal.append(sum(p*y for p,y in zip(pi,Y,strict=True))/sum(pi))
            if tag=="variant":continue
            P=[[0.]*16 for _ in states]
            for j,s in enumerate(states):
                for k in range(4):
                    plus=1/(1+math.exp(-2*(H[k]+beta*(s[(k-1)%4]+s[(k+1)%4]))))
                    idx=1<<(3-k);P[j][j|idx]+=plus/4;P[j][j&~idx]+=(1-plus)/4
            powers=[Y]
            for n in range(100):powers.append([sum(p*z for p,z in zip(row,powers[-1],strict=True)) for row in P])
            for j in paths:
                nbar=4*(j/2);mass=math.exp(-nbar);res=[0.,0.]
                for n,y in enumerate(powers):
                    res[0]+=mass*y[0];res[1]+=mass*y[-1];mass*=nbar/(n+1)
                paths[j].extend(res)
        target[tag]=(thermal[0]-thermal[1])/2
        if tag!="variant":
            for j,(p0,p1,m0,m1) in paths.items():transient[tag,j]=((p0-m1)/2,(p1-m0)/2)
    table=SCREEN["table"](([[w],[.8*w]],[V,1.04*V],{0:(4,.25)},{0:(0,0,0)}))
    return table,target,transient


def check_square(cost):
    old=costs(cost)
    if any(r["stage"]=="square" for r in old):raise ValueError("square already in this cost ledger")
    start=cpu(),time.monotonic();prior=sum(float(r["cpu"]) for r in old)
    tab,exact,transient=square_targets();res=defaultdict(list);dyn=defaultdict(list);variants=[]
    n=256;full=0
    with tempfile.TemporaryDirectory(prefix="ising-wall-square-") as tmp:
        exe=binary(tmp)
        for j in range(n):
            lim=CAP-prior-(cpu()-start[0])-3
            if lim<1:raise RuntimeError("no remaining CPU time")
            args=(exe,0,"taper",SEED_F+8871,SEED_H+16*j,1,0,8,128,math.floor(lim))
            p=subprocess.run(list(map(str,args)),input=tab,text=True,capture_output=True,check=True)
            base=[];other=[]
            for r in csv.reader(p.stdout.splitlines()):
                if r[0]=="time":
                    t=int(r[1]);y=list(map(float,r[2:]));
                    for tag,k in (("zero",0),("field",4)):
                        dyn[tag,t,0].append((y[k]-y[k+3])/2);dyn[tag,t,1].append((y[k+1]-y[k+2])/2)
                else:
                    b,v,h,co=map(int,r[:4]);z=list(map(float,r[4:]))
                    (other if v else base).append(z)
            full+=co
            for tag,k in (("zero",0),("field",1)):res[tag].append(fmean(z[k] for z in base))
            variants.append(tuple(fmean(z[k] for z in other) for k in (4,5,6,7)))
    def validate(tag,est,se,ref):
        print(f"{tag}: exact={ref:.8f} sampled={est:.8f} se={se:.8f}")
        if abs(est-ref)>6*se+.0002:raise ArithmeticError("exact wall check failed")
    for k,x in res.items():validate(k,fmean(x),stdev(x)/math.sqrt(n),exact[k])
    def weighted(seq):
        rp,rm,wp,wm=map(fmean,zip(*seq,strict=True));return (rp/wp-rm/wm)/2
    jack=SCREEN["BILAYER"]["jack"]
    validate("changed source and physical field",weighted(variants),jack([weighted(variants[:j]+variants[j+1:]) for j in range(n)]),exact["variant"])
    for (tag,j,k),x in sorted(dyn.items()):validate(f"{tag} physical {j/2} {'upper' if k else 'lower'}",fmean(x),stdev(x)/math.sqrt(n),transient[tag,j][k])
    charge(cost,"square",0,"taper",n,n,128,full,start)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("benchmark","budget","run","summary","square","flat","reversals"));p.add_argument("--raw",type=Path,default=RAW)
    p.add_argument("--time",type=Path,default=TIME);p.add_argument("--cost",type=Path,default=COST);p.add_argument("--stats",type=Path)
    p.add_argument("--fields",type=Path)
    p.add_argument("--flat",type=Path,default=FLAT)
    p.add_argument("--reversal",type=Path)
    args=p.parse_args()
    if args.action=="benchmark":benchmark(args.cost)
    elif args.action=="budget":print(PLAN,budget(args.cost))
    elif args.action=="run":production(args.raw,args.time,args.cost)
    elif args.action=="summary":summary(args.raw,args.time,args.cost,args.stats,args.fields,args.flat)
    elif args.action=="square":check_square(args.cost)
    elif args.action=="flat":flat_replay(args.raw,args.flat,args.cost)
    elif args.action=="reversals":reversals(args.raw,args.time,args.flat,args.reversal)
