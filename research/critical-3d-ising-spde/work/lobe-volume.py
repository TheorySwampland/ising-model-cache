"""Separate a change of free wall from a change of smooth source scale in a 57^3 box."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
import csv
import gzip
import io
import math
import os
from pathlib import Path
import random
import resource
import runpy
import signal
from statistics import covariance, fmean, stdev, variance
import subprocess
import tempfile
import time


HERE=Path(__file__).resolve().parent
OUT=HERE.parent/"output"
BASE=runpy.run_path(str(HERE/"lobe-cumulant.py"))
BILAYER=BASE["VOLUME"]["BILAYER"]
H=28
RADII=(20,28)
CAL_CHAINS,CAL_BURN,CAL_BLOCKS,CAL_DRAWS=12,1024,8,1536
CAL_SEED=63780261130000
RECT_BASE=10000
PILOT_RECTS=6
CAL=OUT/"lobe-volume-cal.csv.gz"
LEDGER=OUT/"lobe-volume-cost.csv"
COST_COLUMNS=("stage","R","H","units","scans","cpu_seconds","wall_seconds")
CPU_CAP=21600.
THIN=4
FIXED=OUT/"lobe-volume-fixed-input.csv.gz"
CONTROL=(.0026,.0023)


def cpu_time():
    own=resource.getrusage(resource.RUSAGE_SELF)
    kids=resource.getrusage(resource.RUSAGE_CHILDREN)
    return own.ru_utime+own.ru_stime+kids.ru_utime+kids.ru_stime


def cost_rows(path):
    if not path.exists():
        return []
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def record_cost(ledger,stage,R,units,scans,start):
    cpu,wall=cpu_time()-start[0],time.monotonic()-start[1]
    rows=cost_rows(ledger)
    rows.append(dict(zip(COST_COLUMNS,(stage,R,H,units,scans,f"{cpu:.3f}",f"{wall:.3f}"),strict=True)))
    BILAYER["write_csv"](ledger,COST_COLUMNS,rows)
    print(f"{stage} R={R} H={H}: CPU={cpu:.1f}s wall={wall:.1f}s",flush=True)


def binary(tmp):
    exe=Path(tmp)/"lobe-volume"
    subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++20",str(HERE/"lobe-volume.cpp"),"-o",str(exe)],check=True)
    return exe


def open_archive(tmp,header):
    packed=gzip.GzipFile(filename="",mode="wb",fileobj=tmp,mtime=0)
    stream=io.TextIOWrapper(packed,encoding="utf8",newline="")
    writer=csv.writer(stream,lineterminator="\n")
    writer.writerow(header)
    return stream,writer


def table(path,R):
    with gzip.open(path,"rt",newline="") as f:
        rows=[r for r in csv.DictReader(f) if int(r["R"])==R]
    if not rows or any(int(r["H"])!=H or int(r["seed"])!=CAL_SEED+int(r["chain"]) for r in rows):
        raise ValueError("unexpected common zero-field calibration")
    w,V,meta=BILAYER["calibration"](rows)
    if len(rows)!=CAL_CHAINS*CAL_BLOCKS*len(meta) or len(V)!=1+CAL_CHAINS:
        raise ValueError("incomplete common zero-field calibration")
    xyz={int(r["orbit"]):[int(r[k]) for k in ("x","y","z")] for r in rows}
    return w,V,meta,xyz


def jack_cov(x,y):
    return (len(x)-1)**2/len(x)*covariance(x,y)


def cal_summary(path):
    paired={r:table(path,r) for r in RADII}
    old=BASE["VOLUME"]["read_cal"](BASE["VOLUME"]["BOXES"][20],BASE["VOLUME"]["BOXES"][20].archive(".cal.csv"))
    def shape(data):
        return {tuple(data[3][j]):v for j,v in data[2].items()}
    if shape(paired[20])!=shape(old):
        raise ValueError("the fixed-R20 source changed while moving the wall")
    for r,(w,V,m,xyz) in paired.items():
        W=[sum(n*row[j] for j,(n,b) in m.items()) for row in w]
        print(f"R={r}, H={H}, sites={sum(n for n,b in m.values())}, orbits={len(m)}, "
              f"V={V[0]:.8f} ({BILAYER['jack'](V[1:]):.8f}), "
              f"sum_w={W[0]:.7f} ({BILAYER['jack'](W[1:]):.7f})")
    x,y=(paired[r][1][1:] for r in RADII)
    cov=jack_cov(x,y)
    print(f"paired variance calibration covariance {cov:.10g}; correlation {cov/(BILAYER['jack'](x)*BILAYER['jack'](y)):.6f}")
    new=paired[20]
    old_map={tuple(x):j for j,x in old[3].items()}
    ratios=[]; distance=0.; field_dist=0.
    log_second=0.
    for j,xyz in new[3].items():
        i=old_map[tuple(xyz)]
        w0,w1=old[0][0][i],new[0][0][j]
        n,b=new[2][j]
        ratios.append(w1/w0)
        field_dist+=n*(math.sqrt(w1)-math.sqrt(w0))**2
        distance+=n*b*b*(1/math.sqrt(new[1][0]*w1)-1/math.sqrt(old[1][0]*w0))**2
        q=w1/w0
        log_second+=n*(math.log(q)-.5*math.log(2*q-1)) if q>.5 else math.inf
    def fixed_a(i,j):
        return sum(new[2][p][0]*(math.sqrt(new[0][j][p])-math.sqrt(old[0][i][old_map[tuple(xyz)]]))**2
                   for p,xyz in new[3].items())
    fixed_se=math.hypot(BILAYER["jack"]([fixed_a(i,0) for i in range(1,13)]),
                        BILAYER["jack"]([fixed_a(0,j) for j in range(1,13)]))
    M=max(1.,max(abs(1+2*(1/math.sqrt(q)-1)) for q in ratios))
    print(f"fixed source weight ratios range [{min(ratios):.7f},{max(ratios):.7f}], "
          f"E||h_new-h_old||^2={field_dist:.8g} ({fixed_se:.8g}), 1-u_new.u_old={distance/2:.8g}")
    print(f"outer Gaussian E r^2={math.exp(log_second):.8g}, ESS proxy={math.exp(-log_second):.8g}, "
          f"M={M:.8g}, conservative physical E log R2={(1+4*M**4)*field_dist:.8g}, "
          f"physical ESS bound={math.exp(-(1+4*M**4)*field_dist):.8g}")
    x,y=(paired[r] for r in RADII)
    left={tuple(c):i for i,c in x[3].items()}
    right={tuple(c):i for i,c in y[3].items()}
    parts=[]
    for v in range(13):
        stats=dict(shared=0.,only20=0.,only28=0.,overlap=0.,spin_lower=0.,missing_window=0.)
        counts=dict(shared=0,only20=0,only28=0)
        for coord in left.keys()|right.keys():
            i,j=left.get(coord),right.get(coord)
            a=math.sqrt(x[0][v][i]) if i is not None else 0.
            b=math.sqrt(y[0][v][j]) if j is not None else 0.
            n=x[2][i][0] if i is not None else y[2][j][0]
            key="only28" if i is None else "only20" if j is None else "shared"
            stats[key]+=n*(a-b)**2;counts[key]+=n
            if key=="shared":
                if n!=y[2][j][0]: raise ValueError("shared orbit changed multiplicity")
                stats["overlap"]+=n*x[2][i][1]*y[2][j][1]/(a*b*math.sqrt(x[1][v]*y[1][v]))
                stats["spin_lower"]+=n*x[2][i][1]*y[2][j][1]/(b*b*math.sqrt(x[1][v]*y[1][v]))
            elif key=="only20":
                stats["missing_window"]+=n*x[2][i][1]/math.sqrt(x[1][v])
        stats["total"]=sum(stats[k] for k in counts)
        stats["spin_upper"]=stats["spin_lower"]+stats["missing_window"]
        parts.append(stats)
    print("same-box support counts",counts)
    for key,value in parts[0].items():
        print(f"same-box {key}={value:.8f} paired_calibration_se={BILAYER['jack']([p[key] for p in parts[1:]]):.8f}")


def calibrate(path,jobs,ledger):
    start=cpu_time(),time.monotonic()
    with tempfile.TemporaryDirectory(prefix="ising-volume-cal-") as tmp, ThreadPoolExecutor(jobs) as pool:
        exe=binary(tmp)
        def one(c):
            seed=CAL_SEED+c
            run=subprocess.run(list(map(str,[exe,"cal",seed,CAL_BURN,CAL_BLOCKS,CAL_DRAWS])),
                               text=True,capture_output=True,check=True)
            return [(R,H,c,seed,CAL_DRAWS,*row) for R,*row in csv.reader(run.stdout.splitlines())]
        futures=[pool.submit(one,c) for c in range(CAL_CHAINS)]
        with tempfile.NamedTemporaryFile("wb",dir=path.parent,delete=False) as f:
            name=f.name
            stream,writer=open_archive(f,BILAYER["CAL_COLUMNS"])
            with stream:
                for i,job in enumerate(futures,1):
                    writer.writerows(job.result())
                    print(f"shared zero-field chain {i}/{CAL_CHAINS}",flush=True)
    os.chmod(name,0o644)
    os.replace(name,path)
    for R in RADII:
        data=table(path,R)
        print(f"R={R}, sites={sum(n for n,b in data[2].values())}, orbits={len(data[2])}, "
              f"V={data[1][0]:.8f} ({BILAYER['jack'](data[1][1:]):.8f})",flush=True)
    record_cost(ledger,"cal","both",CAL_CHAINS,CAL_CHAINS*(CAL_BURN+CAL_BLOCKS*CAL_DRAWS),start)


def output(R,stage):
    return OUT/f"lobe-volume-{stage}-{R}.csv.gz"


def checked_archive(path,R,stage):
    ids=set()
    with gzip.open(path,"rt",newline="") as f:
        for row in csv.DictReader(f):
            j=int(row["rect"])
            if int(row["H"])!=H or int(row["radius"])!=R or row["stage"]!=stage or j<RECT_BASE:
                raise ValueError("unexpected source, wall, or field-seed namespace")
            ids.add(j)
    if ids!=set(range(RECT_BASE,RECT_BASE+len(ids))) or not ids:
        raise ValueError("nonconsecutive rectangle groups")
    return len(ids)


def controlled_values(path):
    vals,halves,ess=BASE["read"](path)
    coords={}
    with gzip.open(path,"rt",newline="") as f:
        for row in csv.DictReader(f):
            if row["chain"]!="0": continue
            j,i,k,v=(int(row[a]) for a in ("rect","left","right","variant"))
            coords.setdefault((v,j),{})[i,k]=float(row["U_left"]),float(row["U_right"])
    for v,records in vals.items():
        keys=sorted(j for variant,j in coords if variant==v)
        for rec,j in zip(records,keys,strict=True):
            us=list(coords[v,j].values())
            z1=fmean(l*l+r*r-1 for l,r in us)
            z2=fmean(l*r for l,r in us)
            rec["control_radius"]=z1
            rec["control_product"]=z2
            rec["controlled_direct"]=rec["direct"]-CONTROL[0]*z1-CONTROL[1]*z2
            rec["controlled_minus_stein"]=rec["controlled_direct"]-rec["stein"]
    return vals,halves,ess


def control_summary(path):
    vals,_,_=controlled_values(path)
    for key in ("controlled_direct","controlled_minus_stein"):
        x=[row[key] for row in vals[0]]
        p=stdev(x)/math.sqrt(len(x))
        c=BILAYER["jack"]([fmean(row[key] for row in v) for k,v in vals.items() if k])
        print(f"{key}: mean={fmean(x):.8f} production_se={p:.8f}, calibration_se={c:.8f}, total_se={math.hypot(p,c):.8f}")
    a=[r["controlled_direct"] for r in vals[0]]; b=[r["stein"] for r in vals[0]]
    ac=[fmean(r["controlled_direct"] for r in v) for k,v in vals.items() if k]
    bc=[fmean(r["stein"] for r in v) for k,v in vals.items() if k]
    print(f"controlled/Stein covariance of means: production={covariance(a,b)/len(a):.10g}, "
          f"calibration={jack_cov(ac,bc):.10g}, correlation={covariance(a,b)/(stdev(a)*stdev(b)):.5f}")


def budget(ledger):
    charges=[r for r in cost_rows(ledger) if r["stage"] in ("cal","pilot","check")]
    spent=sum(float(r["cpu_seconds"]) for r in charges)
    wall_spent=sum(float(r["wall_seconds"]) for r in charges)
    old=controlled_values(BASE["output"](20,"production"))[0]
    reference=[r["controlled_direct"] for r in old[0]]
    original=[r["direct"] for r in old[0]]
    z1=[r["control_radius"] for r in old[0]];z2=[r["control_product"] for r in old[0]]
    a,b,c=variance(z1),covariance(z1,z2),variance(z2)
    d,e=covariance(z1,original),covariance(z2,original)
    print(f"old independent-training coefficients: {(c*d-b*e)/(a*c-b*b):.9f}, {(a*e-b*d)/(a*c-b*b):.9f}")
    old_se=math.sqrt(variance(original)/len(original)+BILAYER["jack"](
        [fmean(r["direct"] for r in v) for k,v in old.items() if k])**2)
    nominal=[]; guarded=[]
    for R in RADII:
        vals=controlled_values(output(R,"pilot"))[0]
        x=[r["controlled_direct"] for r in vals[0]]
        charge=[r for r in charges if r["stage"]=="pilot" and int(r["R"])==R][-1]
        n=schedule(R,"production")[0]
        nominal.append(stdev(x)/math.sqrt(n))
        guarded.append(1.15*max(stdev(x),.9*stdev(reference))/math.sqrt(n))
        surcharge=1.08 if R==20 else 1.
        spent+=1.06*surcharge*n*float(charge["cpu_seconds"])/int(charge["units"])
        wall_spent+=1.025*surcharge*n*float(charge["wall_seconds"])/int(charge["units"])
        print(f"R={R}: locked rectangles={n}, direct SD={stdev(r['direct'] for r in vals[0]):.8f}, "
              f"controlled SD={stdev(x):.8f}, nominal individual SE={nominal[-1]:.7f}")
    for name,scales in (("nominal",nominal),("guarded",guarded)):
        print(f"{name} wall/source SE: {math.hypot(scales[0],old_se):.7f}, {math.hypot(*scales):.7f}")
    print(f"locked buffered CPU={spent/3600:.3f} core hours, pilot wall-time projection={wall_spent/60:.1f} min")


def comparison(dirpath,cal,key="controlled_direct"):
    datasets=[]
    old=BASE["output"](20,"production")
    old_values=BASE["read"](old)[0]
    for rows in old_values.values():
        for row in rows: row["controlled_direct"]=row["direct"]
    datasets.append(old_values)
    for r in RADII:
        path=dirpath/output(r,"production").name
        checked_archive(path,r,"production")
        datasets.append(controlled_values(path)[0])
    central=[]; prod=[]; variants=[]
    for vals in datasets:
        x=[q[key] for q in vals[0]]
        central.append(fmean(x))
        prod.append(variance(x)/len(x))
        variants.append([fmean(row[key] for row in vals[j]) for j in range(1,13)])
    ca,cb,cc=[jack_cov(s,s) for s in variants]
    cbc=jack_cov(variants[1],variants[2])
    wa,so=central[1]-central[0],central[2]-central[1]
    pwa,pso=prod[0]+prod[1],prod[1]+prod[2]
    jwa,jso=ca+cb,cb+cc-2*cbc
    va,vb=pwa+jwa,pso+jso
    off=-prod[1]+cbc-cb
    q=(vb*wa**2-2*off*wa*so+va*so**2)/(va*vb-off**2)
    print(f"{key} (20,20), (20,28), (28,28):",", ".join(f"{x:.8f}" for x in central))
    for name,mean,p,c in (("wall",wa,pwa,jwa),("source",so,pso,jso),("endpoint",wa+so,prod[0]+prod[2],ca+cc),
                          ("source_minus_wall",so-wa,prod[0]+4*prod[1]+prod[2],ca+4*cb+cc-4*cbc)):
        se=math.sqrt(p+c)
        print(f"{name}: difference={mean:.8f} production_se={math.sqrt(p):.8f} calibration_se={math.sqrt(c):.8f} "
              f"total_se={se:.8f} interval=[{mean-1.96*se:.8f},{mean+1.96*se:.8f}]")
    print(f"wall/source covariance: production={-prod[1]:.10g} calibration={cbc-cb:.10g} total={off:.10g} "
          f"correlation={off/math.sqrt(va*vb):.6f} joint_W={q:.5f} approximate_joint_p={math.exp(-q/2):.6g}")
    print(f"shared box source calibrations: covariance={cbc:.10g}, correlation={cbc/math.sqrt(cb*cc):.6f}")
    if key=="controlled_direct":
        small_data=BASE["VOLUME"]["read_cal"](BASE["VOLUME"]["BOXES"][20],BASE["VOLUME"]["BOXES"][20].archive(".cal.csv"))
        big_data=table(cal,20)
        va,vb=small_data[1],big_data[1]
        lam=(vb[0]/va[0])**2
        for name in ("normalization","old_magnetization_units"):
            def component(a,b,x,y):
                ratio=(y/x)**2
                return (1-ratio)*b if name=="normalization" else ratio*b-a
            val=component(central[0],central[1],va[0],vb[0])
            pa,pb=(0.,1-lam) if name=="normalization" else (-1.,lam)
            sp=math.sqrt(pa*pa*prod[0]+pb*pb*prod[1])
            sc=math.hypot(BILAYER["jack"]([component(a,central[1],x,vb[0]) for a,x in zip(variants[0],va[1:],strict=True)]),
                          BILAYER["jack"]([component(central[0],b,va[0],y) for b,y in zip(variants[1],vb[1:],strict=True)]))
            print(f"wall {name}: difference={val:.8f} production_se={sp:.8f} calibration_se={sc:.8f} total_se={math.hypot(sp,sc):.8f}")


def schedule(R,stage):
    if stage=="pilot":
        return PILOT_RECTS,512,512
    if stage=="production":
        return (32 if R==20 else 40),512,512
    raise ValueError("unknown sampling stage")


def paired_corner(exe,R,stage,j,i,k,half,burn,steps,payload,old_payload):
    offset=R*1000000+(0 if stage=="pilot" else 100000)+4*j
    left_seed=BASE["FIELD_SEED"]+offset+i
    right_seed=BASE["FIELD_SEED"]+offset+2+k
    left,right=random.Random(left_seed),random.Random(right_seed)
    g=[left.gauss(0,1) for _ in range(half)]+[right.gauss(0,1) for _ in range(half)]
    printed=" ".join(map(str,g))
    seed=BASE["HEAT_SEED"]+8*(offset+2*i+k)
    both="\n".join((payload,printed,old_payload,printed))
    args=[exe,R,seed,burn,CAL_BLOCKS,steps//CAL_BLOCKS,THIN]
    proc=subprocess.run(list(map(str,args)),input=both,text=True,capture_output=True,check=True)
    prefix=(R,stage,j,i,k,left_seed,right_seed,seed,burn,steps)
    return [(*prefix,*r) for r in csv.reader(proc.stdout.splitlines())]


def check_pair(cal,ledger):
    start=cpu_time(),time.monotonic()
    data=table(cal,20)
    design=BASE["VOLUME"]["BOXES"][20]
    old=BASE["VOLUME"]["read_cal"](design,design.archive(".cal.csv"))
    by_xyz={tuple(x):j for j,x in data[3].items()}
    identity=[data[0][0][by_xyz[tuple(x)]] for j,x in sorted(old[3].items())]
    trial=([*old[0][:-1],identity],[*old[1][:-1],data[1][0]],old[2],old[3])
    payload,test=[BASE["SCALE"]["SCREEN"]["table"](d) for d in (data,trial)]
    half=sum(n for n,b in data[2].values())//2
    common=(20,"pilot",RECT_BASE,0,0,half,8,64,payload)
    with tempfile.TemporaryDirectory(prefix="ising-volume-check-") as tmp:
        exe=binary(tmp)
        plain=BASE["corner"](exe,*common)
        paired=paired_corner(exe,*common,test)
    primary=[r for r in paired if int(r[11])<13]
    if len(primary)!=len(plain) or any(a[:13]!=b[:13] or
        any(abs(float(v)-float(w))>2e-12 for v,w in zip(a[13:],b[13:],strict=True))
        for a,b in zip(plain,primary,strict=True)):
        raise ArithmeticError("supplement changed the primary chain or moments")
    for c in range(4):
        sparse=[r for r in paired if int(r[10])==c and int(r[11])==26]
        unit=[r for r in paired if int(r[10])==c and int(r[11])==25][0]
        if any(abs(fmean(float(r[k]) for r in sparse)-float(unit[k]))>2e-12 for k in range(13,len(unit))):
            raise ArithmeticError("zero relative field shift did not reproduce the sparse primary blocks")
    print("Primary FK sequence and eleven mixed moments match. Zero sparse field shift matches every chain.")
    record_cost(ledger,"check",20,1,2*4*(8+64),start)


def sample(R,stage,path,cal,jobs,ledger,fixed=None):
    n,burn,steps=schedule(R,stage)
    start=cpu_time(),time.monotonic()
    old_cost=sum(float(r["cpu_seconds"]) for r in cost_rows(ledger))
    data=table(cal,R)
    half=sum(k for k,b in data[2].values())//2
    payload=BASE["SCALE"]["SCREEN"]["table"](data)
    paired=stage=="production" and R==20
    if paired:
        old_design=BASE["VOLUME"]["BOXES"][20]
        old_data=BASE["VOLUME"]["read_cal"](old_design,old_design.archive(".cal.csv"))
        old_payload=BASE["SCALE"]["SCREEN"]["table"](old_data)
        if fixed is None:
            fixed=FIXED if path==output(20,"production") else path.with_name(path.name+".fixed.csv.gz")
    done=0
    cpu_per_rect=[]
    with tempfile.TemporaryDirectory(prefix="ising-volume-field-") as tmp, ThreadPoolExecutor(jobs) as pool:
        exe=binary(tmp)
        with ExitStack() as saved:
            f=saved.enter_context(tempfile.NamedTemporaryFile("wb",dir=path.parent,delete=False))
            name=f.name
            stream,writer=open_archive(f,(*BASE["HEADER"],"H"))
            if paired:
                extra=saved.enter_context(tempfile.NamedTemporaryFile("wb",dir=fixed.parent,delete=False))
                extra_name=extra.name
                extra_stream,extra_writer=open_archive(extra,(*BASE["HEADER"],"H","thin"))
                saved.enter_context(extra_stream)
            with stream:
                for group in range(0,n,2):
                    count=min(2,n-group)
                    predicted=count*(1.35*max(cpu_per_rect) if cpu_per_rect else 170.)
                    available=CPU_CAP-old_cost-(cpu_time()-start[0])-45.
                    if predicted>available:
                        print("No further rectangle group fits the batch CPU cap.",flush=True)
                        break
                    tic=cpu_time()
                    previous=os.environ.get("ISING_LOBE_VOLUME_CPU_LIMIT")
                    os.environ["ISING_LOBE_VOLUME_CPU_LIMIT"]=str(math.floor(available/(4*count))-1)
                    try:
                        corner=paired_corner if paired else BASE["corner"]
                        tables=(payload,old_payload) if paired else (payload,)
                        tasks=[pool.submit(corner,exe,R,stage,RECT_BASE+j,i,k,half,burn,steps,*tables)
                               for j in range(group,group+count) for i in (0,1) for k in (0,1)]
                        group_results=[job.result() for job in tasks]
                    except subprocess.CalledProcessError as exc:
                        if exc.returncode not in (-signal.SIGKILL,-signal.SIGXCPU): raise
                        for job in tasks:
                            if not job.cancel():
                                try: job.result()
                                except subprocess.CalledProcessError: pass
                        print("A thermal worker reached its CPU reservation.",flush=True)
                        break
                    finally:
                        if previous is None: os.environ.pop("ISING_LOBE_VOLUME_CPU_LIMIT",None)
                        else: os.environ["ISING_LOBE_VOLUME_CPU_LIMIT"]=previous
                    for rows in group_results:
                        for row in rows:
                            tag=int(row[11])
                            if tag<13: writer.writerow((*row,H))
                            else:
                                extra_writer.writerow((*row[:11],-1 if tag==26 else tag-13,*row[12:],H,THIN))
                    cpu_per_rect.append((cpu_time()-tic)/count)
                    done+=count
                    if done%8==0 or done==n: print(f"{stage} R={R} H={H}: {done}/{n} rectangles",flush=True)
    os.chmod(name,0o644)
    os.replace(name,path)
    if paired:
        os.chmod(extra_name,0o644)
        os.replace(extra_name,fixed)
    record_cost(ledger,stage,R,done,done*16*(burn+steps),start)
    if done!=n:
        raise RuntimeError("CPU ceiling reached; complete rectangles archived")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("calibrate","calstats","pilot","pilotstats","budget","run","summary","comparison","check"))
    p.add_argument("--radius",type=int,choices=RADII)
    p.add_argument("--raw",type=Path)
    p.add_argument("--cal",type=Path,default=CAL)
    p.add_argument("--ledger",type=Path,default=LEDGER)
    p.add_argument("--fixed",type=Path)
    p.add_argument("--jobs",type=int,choices=range(1,5),default=4)
    args=p.parse_args()
    if args.action=="calibrate":
        calibrate(args.cal,args.jobs,args.ledger)
    elif args.action=="calstats":
        cal_summary(args.cal)
    elif args.action=="budget":
        budget(args.ledger)
    elif args.action=="check":
        check_pair(args.cal,args.ledger)
    elif args.action=="comparison":
        comparison(args.raw or OUT,args.cal)
        comparison(args.raw or OUT,args.cal,"direct")
    else:
        if args.radius is None: p.error("--radius is required")
        stage="pilot" if args.action in ("pilot","pilotstats") else "production"
        raw=args.raw or output(args.radius,stage)
        if args.action in ("pilot","run"): sample(args.radius,stage,raw,args.cal,args.jobs,args.ledger,args.fixed)
        else:
            checked_archive(raw,args.radius,stage)
            BASE["summary"](raw,stage=="pilot")
            if stage=="production": control_summary(raw)
