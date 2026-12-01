"""Frozen independent stationary trajectories of the reversible sharp angular Ising grid."""
import argparse
from collections import defaultdict
from contextlib import ExitStack
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
import io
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


HERE=Path(__file__).resolve().parent;OUT=HERE.parent/"output";STEM="rotor-trajectory-probe";CAP=3600
VOL=runpy.run_path(str(HERE/"quenched-volume.py"));SCREEN=VOL["SCALE"]["SCREEN"]
MESHES={6:(8,16,32),8:(8,16),12:(8,16)}
PLAN={6:(8192,((8,4096,1024),(16,4096,1024),(32,2048,512))),8:(6144,((8,3072,768),(16,3072,768))),12:(6144,((8,2048,512),(16,2048,512)))}
HEAD={"T":("R","m","path","u","t","Z0","Z","Y0","Y","A","B2","B3","B4","Q2","Q32","Q33","L2","L4","J4","J6","mid4","Az2","Ito3","Jz2","G0"),
      "W":("R","m","path","t","w2","w4","b","b2","w2b"),
      "S":("R","m","path","S","hard2","hard4","harmonic2","harmonic4","g2","g2sq","g32","g33","lead2","lead4","jump4","mid_jump4","fk2","fk4","jump6"),
      "I":("R","path","cftp_sweeps"),
      "B":("R","m","paths","u","init_cpu","static_cpu","trajectory_cpu","jumps")}
SUFFIX={"T":"csv.gz","W":"winding.csv.gz","S":"static.csv.gz","I":"initial.csv.gz"}
COST=("stage","R","paths","cpu_seconds","wall_seconds")


def path(s):return OUT/(STEM+"."+s)


def cpu():
    a=resource.getrusage(resource.RUSAGE_SELF);b=resource.getrusage(resource.RUSAGE_CHILDREN)
    return a.ru_utime+a.ru_stime+b.ru_utime+b.ru_stime


def read(p):
    op=gzip.open if p.suffix==".gz" else open
    with op(p,"rt",newline="") as f:return list(csv.DictReader(f))


def write(p,head,rows):
    SCREEN["BILAYER"]["write_csv"](p,head,[dict(zip(head,r,strict=True)) for r in rows])


def charge(stage,R,n,start):
    p=path("cost.csv");old=read(p) if p.is_file() else []
    z=(stage,R,n,cpu()-start[0],time.monotonic()-start[1]);write(p,COST,[tuple(r[k] for k in COST) for r in old]+[z]);return z[3:]


def data(R):
    if R==0:return ([[1.]],[1.],{0:(1,1.)},{0:(0,0,0)})
    if R==-1:
        V=2*(1+math.tanh(.221654626))
        return ([[1.,1.]],[V],{0:(1,1.),1:(1,1.)},{0:(0,0,0),1:(1,0,0)})
    if R in (6,8):return SCREEN["calibration"](R,R)
    b=VOL["BOXES"][R];return VOL["read_cal"](b,b.archive(".cal.csv"))


def payload(R,design):
    w,V,meta,xyz=data(R)
    rows=[f"{len(meta)} {V[0]}",*(" ".join(map(str,(*xyz[j],z[1]))) for j,z in sorted(meta.items())),str(len(design)),*(f"{m} {n} {late}" for m,n,late in design)]
    return "\n".join(rows)+"\n"


def binary(tmp):
    exe=Path(tmp)/STEM;subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++20",str(HERE/(STEM+".cpp")),"-o",str(exe)],check=True);return exe


def run_one(exe,mode,R,first,count,nstatic,u,limit,table):
    args=(exe,mode,R,first,count,nstatic,u,max(1,int(limit)))
    z=subprocess.run(list(map(str,args)),input=table,text=True,capture_output=True,check=True)
    return csv.reader(z.stdout.splitlines())


def bench():
    if path("timing.csv").exists():raise ValueError("blind timing already archived")
    init=cpu(),time.monotonic();rows=[]
    with tempfile.TemporaryDirectory(prefix="rotor-clock-timing-") as tmp:
        exe=binary(tmp);charge("compile_timing",0,0,init)
        for R,ms in MESHES.items():
            tic=cpu(),time.monotonic();q=payload(R,[(m,0,0) for m in ms]);ns=4
            r=list(run_one(exe,"bench",R,500000,ns,0,2,120,q));rows.extend(x[1:] for x in r)
            charge("timing",R,ns,tic);print(R,r,flush=True)
    write(path("timing.csv"),HEAD["B"],rows)


def budget():
    timer={(int(z["R"]),int(z["m"])):z for z in read(path("timing.csv"))};total=0
    for R,(ns,plan) in PLAN.items():
        prior=timer[R,plan[0][0]];init=ns*float(prior["init_cpu"])/int(prior["paths"]);static=dynamic=0.
        for m,n,late in plan:
            z=timer[R,m];p=int(z["paths"]);static+=ns*float(z["static_cpu"])/p
            dynamic+=(4*n+12*late)*float(z["trajectory_cpu"])/(p*float(z["u"]))
        total+=init+static+dynamic;print(f"R={R}: independent initialization={init:.1f}s, static={static:.1f}s, rotor={dynamic:.1f}s")
    print(f"locked nominal CPU={total:.2f}s ({total/3600:.3f} core hours)")


def append_archive(p,member):
    with tempfile.NamedTemporaryFile("wb",dir=p.parent,delete=False) as tmp:
        if p.exists():
            with p.open("rb") as old:shutil.copyfileobj(old,tmp)
        with member.open("rb") as new:shutil.copyfileobj(new,tmp)
        name=tmp.name
    os.chmod(name,0o644);os.replace(name,p)


def run():
    budget();previous=read(path("cost.csv"));done={int(r['R']) for r in previous if r['stage']=='production'}
    if done==set(PLAN):raise ValueError("all trajectories are already archived")
    if any(path(x).exists()!=bool(done) for x in SUFFIX.values()) or any(r['stage']=='partial' for r in previous):raise ValueError("incomplete or unmatched trajectory archives")
    prior=sum(float(r['cpu_seconds']) for r in previous);start=cpu(),time.monotonic()
    with tempfile.TemporaryDirectory(prefix="rotor-clock-main-") as td,ThreadPoolExecutor(2) as pool:
        tmp=Path(td);exe=binary(tmp);charge('production_compile',0,0,start)
        for R,(ns,design) in PLAN.items():
            if R in done:continue
            tic=cpu(),time.monotonic();q=payload(R,design);batch=16 if R==12 else 32;completed=0
            with ExitStack() as stack:
                writers={}
                for tag,suffix in SUFFIX.items():
                    stream=stack.enter_context(gzip.open(tmp/(tag+'.gz'),'wt',newline='',compresslevel=4));writers[tag]=csv.writer(stream,lineterminator='\n')
                    if not path(suffix).exists():writers[tag].writerow(HEAD[tag])
                for i in range(0,ns,2*batch):
                    remaining=CAP-prior-(cpu()-start[0])-30
                    if remaining<4:break
                    chunks=[(j,min(batch,ns-j)) for j in (i,i+batch) if j<ns]
                    futures=[pool.submit(run_one,exe,'run',R,j,n,ns,0,remaining/len(chunks),q) for j,n in chunks]
                    try:records=[tuple(f.result()) for f in futures]
                    except subprocess.CalledProcessError as e:
                        if e.returncode not in (-9,-24):raise
                        for f in futures:
                            try:f.result()
                            except subprocess.CalledProcessError:pass
                        break
                    for batchrows in records:
                        for tag,*row in batchrows:
                            if len(row)!=len(HEAD[tag]):raise ValueError(f"malformed {tag} row")
                            writers[tag].writerow(row)
                    completed+=sum(n for j,n in chunks)
                    if completed%max(128,ns//8)==0 or completed==ns:print(f"R={R} {completed}/{ns} independent starts",flush=True)
            for tag,suffix in SUFFIX.items():append_archive(path(suffix),tmp/(tag+'.gz'))
            used,elapsed=charge('production' if completed==ns else 'partial',R,completed,tic)
            print(f"R={R} archived {used:.1f} CPU seconds, {elapsed:.1f}s elapsed",flush=True)
            if completed!=ns:raise RuntimeError("CPU ceiling; complete initial states retained")


def calibration():
    rows=[]
    for R in MESHES:
        w,V,meta,xyz=data(R);b2=sum(n*b*b for n,b in meta.values());s=b2/V[0];sigma=SCREEN['BILAYER']['jack'](V[1:]);e=max(1.,max(V[1:])/V[0])*SCREEN['BILAYER']['jack']([V[0]/v for v in V[1:]])
        ef=max(1.,V[0]/min(V[1:]))*SCREEN['BILAYER']['jack']([v/V[0] for v in V[1:]])
        rows.append((R,V[0],sigma,s,1/s,e,ef,max(abs(V[0]/v-1) for v in V[1:])))
    write(path('calibration.csv'),('R','V','V_se','S','one_over_S','relative_increment_calibration_se_bound','relative_cancellation_calibration_se_bound','largest_delete_one_relative_change'),rows)


def pair_reference(mesh):
    """Positive uniformization of the enumerated interacting two-site generator."""
    theta=math.tanh(.221654626)
    angles=[mesh*math.sin(math.pi/mesh)*math.sin(2*math.pi*(j+.5)/mesh)/2 for j in range(mesh)]
    states=[(j,k) for j in range(mesh) for k in range(mesh)]
    source=1/math.sqrt(2*(1+theta))
    sign=[1 if j<mesh//2 else -1 for j in range(mesh)]
    prob=[(1+theta*sign[j]*sign[k])/mesh**2 for j,k in states]
    z=[source*(angles[j]+angles[k]) for j,k in states]
    v=math.fsum(p*y*y for p,y in zip(prob,z))
    hermite=[y**3-3*v*y for y in z]
    neighbors=[(((j+1)%mesh)*mesh+k,((j-1)%mesh)*mesh+k,j*mesh+(k+1)%mesh,j*mesh+(k-1)%mesh) for j,k in states]
    rate=[mesh**2*math.pi**-4/(1+theta*sign[j]*sign[k]) for j,k in states]
    maximum=4*max(rate)
    def bracket(f):
        return math.fsum(p*r*sum((f[l]-f[s])**2 for l in near) for s,(p,r,near) in enumerate(zip(prob,rate,neighbors)))
    gamma=bracket(z);gamma_h=bracket(hermite)
    reference={}
    for u in (.0625,.25,1.,4.):
        t=u*(1+theta);a=t*maximum;w=math.exp(-a);power=z.copy();flow=[w*y for y in z]
        for step in range(1,1000):
            power=[y+r/maximum*(sum(power[l] for l in near)-4*y) for y,r,near in zip(power,rate,neighbors)]
            w*=a/step
            for i,y in enumerate(power):flow[i]+=w*y
            if step>a+1 and w*a/(step+1-a)<2e-17:break
        else:raise ArithmeticError("two-site Poisson sum did not converge")
        lag=math.fsum(p*y*f for p,y,f in zip(prob,z,flow))
        lag_h=math.fsum(p*y*f for p,y,f in zip(prob,hermite,flow));d=2*(v-lag);b=t*gamma
        reference[u]=dict(delta_second=d,noise_second=b,restoring_second=b-d,noise_restoring=b-d,
                          predictable=b,cubic_bracket=gamma_h*t,cubic_lag=lag_h,quartic_jump_martingale=0.)
    return v,reference


def check():
    previous=read(path('cost.csv'))
    if any(r['stage'] in ('single_site','small_graph') for r in previous):raise ValueError("small graph comparisons already archived")
    prior=sum(float(r['cpu_seconds']) for r in previous);start=cpu(),time.monotonic();n=4096;store=defaultdict(list);truth={}
    c0=math.pi**-4
    def save(sites,m,t,key,x,ref):store[sites,m,t,key].append(x);truth[sites,m,t,key]=ref
    with tempfile.TemporaryDirectory(prefix='rotor-clock-one-') as root:
        exe=binary(root);table=payload(0,[(8,n,0),(16,n,0)])
        for i in range(0,n,64):
            available=CAP-prior-(cpu()-start[0])-2
            if available<2:raise RuntimeError("no checking time left")
            for tag,*row in run_one(exe,'run',0,i,64,n,0,available,table):
                if tag=='I':continue
                x={k:float(v) for k,v in zip(HEAD[tag],row,strict=True)};m=int(x['m']);alpha=m*math.sin(math.pi/m)/2;v=alpha**2/2
                if tag=='W':
                    t=x['t'];save(1,m,t,'winding_second',x['w2'],1.);save(1,m,t,'winding_fourth',x['w4'],4.);save(1,m,t,'winding_bracket',x['b'],1.);continue
                if tag=='S':continue
                t=x['t'];z,z0=x['Z'],x['Z0'];d=z-z0;a=x['A'];noise=d+a;lam=4*m*m*math.sin(math.pi/m)**2*c0
                lag=v*math.exp(-lam*t);inc=2*(v-lag);b=2*v*lam*t
                zring=[alpha*math.sin(2*math.pi*(j+.5)/m) for j in range(m)];herm=[y**3-3*v*y for y in zring]
                qh=2*c0*m*m*fmean((herm[(j+1)%m]-herm[j])**2 for j in range(m))*t
                d4=fmean(y**4 for y in zring)-3*v*v
                obs={'delta_second':(d*d,inc),'noise_second':(noise**2,b),'restoring_second':(a*a,b-inc),'noise_restoring':(noise*a,b-inc),
                     'predictable':(x['B2'],b),'cubic_bracket':(x['Q33']-6*v*x['Q32']+9*v*v*x['Q2'],qh),
                     'cubic_lag':(((z0**3-3*v*z0)*z+(z**3-3*v*z)*z0)/2,d4*math.exp(-lam*t)),
                     'quartic_jump_martingale':(noise**4-6*noise*noise*x['B2']+3*x['B2']**2-4*noise*x['B3']-x['B4'],0.)}
                for key,(value,ref) in obs.items():save(1,m,t,key,value,ref)
        refs={m:pair_reference(m) for m in (8,16)}
        table=payload(-1,[(8,n,0),(16,n,0)])
        for i in range(0,n,64):
            available=CAP-prior-(cpu()-start[0])-2
            if available<2:raise RuntimeError("two-site checking time exhausted")
            for tag,*row in run_one(exe,'run',-1,i,64,n,0,available,table):
                if tag!='T':continue
                x={k:float(v) for k,v in zip(HEAD[tag],row,strict=True)}
                m=int(x['m']);v,ref=refs[m];t=x['t']
                z,z0=x['Z'],x['Z0'];delta=z-z0;force=x['A'];noise=delta+force;b=x['B2']
                obs=dict(delta_second=delta**2,noise_second=noise**2,restoring_second=force**2,
                         noise_restoring=noise*force,predictable=b,
                         cubic_bracket=x['Q33']-6*v*x['Q32']+9*v*v*x['Q2'],
                         cubic_lag=((z0**3-3*v*z0)*z+(z**3-3*v*z)*z0)/2,
                         quartic_jump_martingale=noise**4-6*noise**2*b+3*b*b-4*noise*x['B3']-x['B4'])
                for key,value in obs.items():save(2,m,t,key,value,ref[x['u']][key])
    results=[]
    for key,seq in sorted(store.items()):
        value=fmean(seq);err=stdev(seq)/math.sqrt(len(seq));ref=truth[key]
        if abs(value-ref)>6.4*err+2e-10:raise ArithmeticError(f"exact small graph disagreement for {key}: {value}, {ref}, {err}")
        results.append((*key,ref,value,err,len(seq)))
    write(path('check.csv'),('sites','m','t','observable','exact','measured','se','paths'),results);charge('small_graph',0,2*n,start)
    print(f"Two angular meshes and two graphs: {len(results)} exact generator comparisons passed")


def summary():
    runpy.run_path(str(HERE/(STEM+'-summary.py')))['summarize'](path(SUFFIX['T']),path(SUFFIX['S']),path(SUFFIX['W']),path('summary.csv'))
    clock=runpy.run_path(str(HERE/(STEM+'-clock.py')))
    clock['summarize'](path(SUFFIX['T']),path('clock.csv'))
    clock['mixture'](path(SUFFIX['T']),path('clock-mixture.csv'))
    clock['area'](path(SUFFIX['T']),path('area.csv'))
    calibration()


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("action",choices=("bench","budget","run","summary","check"));p.add_argument("--out-dir",type=Path,default=OUT);a=p.parse_args();OUT=a.out_dir
    if a.action=="bench":OUT.mkdir(parents=True,exist_ok=True);bench()
    elif a.action=="budget":budget()
    elif a.action=="run":run();calibration()
    elif a.action=="check":check()
    elif a.action=="summary":summary()
