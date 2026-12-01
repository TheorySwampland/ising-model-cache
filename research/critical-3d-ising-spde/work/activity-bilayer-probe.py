"""Exact activity-tilt bilayer and ordinary cooling at finite-volume half variance."""
import argparse
import bisect
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
import hashlib
import math
import os
from pathlib import Path
import random
import resource
import runpy
import shutil
import statistics
import subprocess
import tempfile
import time

WORK=Path(__file__).resolve().parent
OUT=WORK.parent/'output'
NAME='activity-bilayer-probe'
CAP=5400
RADII=(4,8,12,16,24,32)
HEAD=('R','model','x','rep','block','steps','cross','auto','diff','chi4','spin_cross','align','source_chi','cpu',
      'start','depth','init_cpu','spin4','inner4','inner8','inner16','inner32','inner12','inner24','vertical_connection','spin_diff')
STAGES=('stage','cpu','wall','completed')

def file(suffix):return OUT/(NAME+'.'+suffix)

def read(path):
    op=gzip.open if path.suffix=='.gz' else open
    with op(path,'rt',newline='') as f:return list(csv.DictReader(f))

def write(path,header,records):
    op=gzip.open if path.suffix=='.gz' else open
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as tmp:tmpname=tmp.name
    try:
        with op(tmpname,'wt',newline='') as f:
            w=csv.DictWriter(f,fieldnames=header,lineterminator='\n');w.writeheader();w.writerows(records)
        os.chmod(tmpname,0o644);os.replace(tmpname,path)
    finally:
        if os.path.exists(tmpname):os.unlink(tmpname)

def cpu():
    a=resource.getrusage(resource.RUSAGE_SELF);b=resource.getrusage(resource.RUSAGE_CHILDREN)
    return a.ru_utime+a.ru_stime+b.ru_utime+b.ru_stime

def tick():return cpu(),time.monotonic()

def ledger(stage,start,n):
    path=file('cost.csv');old=read(path) if path.exists() else []
    row=dict(stage=stage,cpu=cpu()-start[0],wall=time.monotonic()-start[1],completed=n);write(path,STAGES,old+[row])
    print(f"{stage}: {row['cpu']:.1f} CPU s, {row['wall']:.1f}s elapsed",flush=True)

def spent():
    return sum(float(r['cpu']) for r in read(file('cost.csv'))) if file('cost.csv').exists() else 0.

def compile_binary():
    source=WORK/(NAME+'.cpp');include=WORK.parents[1]/'critical-3d-ising-current-numerics'/'work'/'fk.hpp'
    # The shared-header path also enters the build key when available.
    digest=hashlib.sha256(source.read_bytes()+(include.read_bytes() if include.exists() else b'')).hexdigest()[:16]
    root=Path(tempfile.gettempdir())/('ising-activity-bilayer-'+digest);root.mkdir(exist_ok=True);exe=root/'probe'
    if not exe.exists():subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++20',str(source),'-o',str(exe)],check=True)
    return exe

def seed(phase,R,model,idx,rep):
    key=f"activity-bilayer-v1/{phase}/{R}/{model}/{idx}/{rep}".encode()
    return int.from_bytes(hashlib.blake2b(key,digest_size=8).digest(),'little')

def one(exe,phase,R,model,x,idx,rep,start,burn,blocks,draws,limit):
    command=[exe,R,model,format(x,'.15g'),rep,seed(phase,R,model,idx,rep),start,burn,blocks,draws,max(2,int(limit)),phase]
    proc=subprocess.run(list(map(str,command)),text=True,capture_output=True,check=True)
    result=[dict(zip(HEAD,row,strict=True)) for row in csv.reader(proc.stdout.splitlines())]
    if len(result)!=blocks:raise RuntimeError('incomplete trajectory')
    return result

def pilot():
    dest=file('pilot.csv');start=tick();exe=compile_binary()
    finished=read(dest) if dest.exists() else []
    done={(int(r['R']),r['model'],int(r['rep'])) for r in finished}
    jobs=[]
    for R in RADII:
        scale=R**-1.5
        for model,slope in [('base',0.),('bilayer',.42),('cool',.16)]:
            for idx,mult in enumerate((1.,.42,2.4) if model!='base' else (1.,)):
                if (R,model,idx) in done:continue
                init='exact' if idx==0 else ('hot' if idx==1 else 'cold')
                burn=0 if init=='exact' else (128 if R<32 else 256)
                jobs.append((R,model,slope*scale*mult,idx,idx,init,burn,8,24 if R<32 else 16))
    if not jobs:raise ValueError('all pilot settings are already archived')
    with ThreadPoolExecutor(2) as pool:
        for i in range(0,len(jobs),2):
            pair=jobs[i:i+2];futures=[pool.submit(one,exe,'pilot',*j,135) for j in pair]
            for job,f in zip(pair,futures):
                try:rows=f.result()
                except subprocess.CalledProcessError as e:
                    if e.returncode not in (-24,-9):raise
                    R,model,x,idx,rep,init,burn,bn,draws=job
                    print(f"pilot exact limit R={R} {model}; dispersed initialization for timing",flush=True)
                    rows=one(exe,'pilot-fallback',R,model,x,idx,rep,'hot',256,bn,draws,90)
                finished.extend(rows)
                print(f"R={job[0]:2d} {job[1]:8s} x={job[2]:.7g} chi={statistics.fmean(float(r['cross']) for r in rows):.6g}, init {rows[0]['init_cpu']}s, per sweep {statistics.fmean(float(r['cpu'])/int(r['steps']) for r in rows):.6g}s",flush=True)
            write(dest,HEAD,finished)
    ledger('pilot',start,len(jobs))

# Frozen after the independent pilot. Replicates receive independent CFTP pasts and future FK seeds.
CENTERS={4:(.100,.018),8:(.041,.0075),12:(.0225,.0043),16:(.0142,.00265),24:(.0078,.00145),32:(.0053,.00102)}
MULTIPLIERS=(.60,.82,1.,1.20,1.55)
ORDER=(4,8,16,32,24,12)
def design(R):
    t0,d0=CENTERS[R]
    nbase={4:40,8:40,12:40,16:40,24:40,32:48}[R]
    jobs=[('base',0.,0,nbase,16,64)]
    for model,x0 in [('bilayer',t0),('cool',d0)]:
        for j,mult in enumerate(MULTIPLIERS):
            nr=(12,16,20,16,12)[j] if R>=24 else (20,24,32,24,20)[j]
            draws=(40 if j in (0,4) else 64) if R==32 else (48 if R==24 else 64)
            jobs.append((model,round(x0*mult,12),j,nr,16,draws))
    return jobs

def plan():
    q=defaultdict(list)
    for row in read(file('pilot.csv')):
        q[int(row['R']),row['model']].append(row)
    output=[]
    for R in RADII:
        for model,x,idx,n,blocks,draws in design(R):
            observations=q[R,model]
            per=statistics.median(float(r['cpu'])/int(r['steps']) for r in observations)
            init=statistics.median(float(r['init_cpu']) for r in observations if r['start']=='exact')
            output.append(dict(R=R,model=model,x=x,idx=idx,reps=n,blocks=blocks,draws=draws,start='exact',
                               predicted_cpu=n*(init+per*blocks*draws)))
    headers=('R','model','x','idx','reps','blocks','draws','start','predicted_cpu')
    if file('plan.csv').exists():raise ValueError('fixed plan already archived')
    write(file('plan.csv'),headers,output)
    print('prediction by box',[(R,round(sum(r['predicted_cpu'] for r in output if r['R']==R),1)) for R in RADII],flush=True)
    print('forecast total',sum(r['predicted_cpu'] for r in output),'CPU seconds',flush=True)

def append_member(dest,member):
    with tempfile.NamedTemporaryFile('wb',dir=dest.parent,delete=False) as f:
        if dest.exists():
            with dest.open('rb') as old:shutil.copyfileobj(old,f)
        with member.open('rb') as new:shutil.copyfileobj(new,f)
        name=f.name
    os.chmod(name,0o644);os.replace(name,dest)

def production():
    start=tick();prior=spent();rows=read(file('plan.csv'));exe=compile_binary();dest=file('csv.gz')
    costs=read(file('cost.csv'));done={int(r['stage'][5:]) for r in costs if r['stage'].startswith('box_R')}
    if done==set(RADII) or (bool(done)!=dest.exists()):raise RuntimeError('complete or unmatched production archive')
    with ThreadPoolExecutor(2) as pool,tempfile.TemporaryDirectory(prefix='bilayer-production-') as tmp:
        for R in ORDER:
            if R in done:continue
            tic=tick();cells=[r for r in rows if int(r['R'])==R];jobs=[]
            for rep in range(max(int(r['reps']) for r in cells)):
                for r in cells:
                    if rep<int(r['reps']):
                        jobs.append((R,r['model'],float(r['x']),int(r['idx']),rep,'exact',0,int(r['blocks']),int(r['draws'])))
            member=Path(tmp)/'chain.gz'
            with gzip.open(member,'wt',newline='') as f:
                writer=csv.DictWriter(f,fieldnames=HEAD,lineterminator='\n')
                if not dest.exists():writer.writeheader()
                for i in range(0,len(jobs),2):
                    remaining=CAP-prior-(cpu()-start[0])-20
                    if remaining<8:raise RuntimeError('fixed CPU ceiling')
                    batch=jobs[i:i+2]
                    futures=[pool.submit(one,exe,'formal',*j,remaining/len(batch)) for j in batch]
                    for fut in futures:writer.writerows(fut.result())
                    if (i+len(batch))%64==0:print(f'R={R} {i+len(batch)}/{len(jobs)} independent exact histories',flush=True)
            append_member(dest,member);ledger('box_R'+str(R),tic,len(jobs))

def validate():
    dest=file('check.csv')
    if dest.exists():raise ValueError('small graph measurements already archived')
    start=tick();exe=compile_binary();module=runpy.run_path(str(WORK/(NAME+'-summary.py')))
    cells=[('base',0.),('cool',.025),('bilayer',.025),('bilayer',.13),('bilayer',.7)]
    raw=[];comparisons=[]
    with ThreadPoolExecutor(1) as pool:
        for j,(model,x) in enumerate(cells):
            exact=module['exact_cube'](model,x)
            runs=list(pool.map(lambda rep:one(exe,'check',0,model,x,j,rep,'exact',0,4,128,20),range(24)))
            raw.extend(z for group in runs for z in group)
            for k,v in exact.items():
                if k not in HEAD:continue
                est=[statistics.fmean(float(row[k]) for row in group) for group in runs]
                val=statistics.fmean(est);se=statistics.stdev(est)/math.sqrt(len(est))
                if abs(val-v)>6.4*se+1e-9:raise ArithmeticError(f'cube disagreement {model},{x},{k}: {val},{v},{se}')
                comparisons.append(dict(model=model,x=x,metric=k,exact=v,estimate=val,se=se,reps=len(est)))
        # Fixing the surface of the 3^3 cube leaves a single spin in field 6J.
        base_tanh=math.tanh(6*.221654626);V=27
        exact={'cross':(26**2+1+52*base_tanh)/V,'source_chi':1+26*base_tanh,
               'chi4':(26**4+6*26**2+1+(4*26**3+4*26)*base_tanh)/V**2}
        runs=list(pool.map(lambda rep:one(exe,'wired-check',1,'wired',0.,0,rep,'exact',0,4,128,20),range(24)))
        raw.extend(z for group in runs for z in group)
        for k,v in exact.items():
            means=[statistics.fmean(float(row[k]) for row in group) for group in runs];est=statistics.fmean(means);se=statistics.stdev(means)/math.sqrt(len(means))
            if abs(est-v)>6.4*se+1e-9:raise ArithmeticError(f'wired graph disagreement {k}: {est},{v},{se}')
            comparisons.append(dict(model='wired',x=0,metric=k,exact=v,estimate=est,se=se,reps=len(means)))
    write(file('check-raw.csv.gz'),HEAD,raw)
    write(dest,('model','x','metric','exact','estimate','se','reps'),comparisons);ledger('cube_check',start,(len(cells)+1)*24)

def wired():
    dest=file('wired.csv.gz')
    if dest.exists():raise ValueError('wired normalization already archived')
    all_cost=read(file('cost.csv'));finished={int(r['stage'][5:]) for r in all_cost if r['stage'].startswith('box_R')}
    if finished!=set(RADII):raise RuntimeError('finish the primary boxes first')
    start=tick();exe=compile_binary();initial=spent()
    with ThreadPoolExecutor(2) as pool:
        test=list(pool.map(lambda rep:one(exe,'wired-timing',32,'wired',0.,0,rep,'exact',0,2,32,35),range(2)))
        init=max(float(rows[0]['init_cpu']) for rows in test)
        per=max(statistics.fmean(float(row['cpu'])/int(row['steps']) for row in rows) for rows in test)
        rate=1.25*(init+per*16*48)
        remaining=CAP-initial-(cpu()-start[0])-20
        n=min(32,int(remaining/rate))
        if n<8:raise RuntimeError('insufficient resources for the auxiliary wired normalization')
        write(file('wired-plan.csv'),('R','reps','blocks','draws','remaining_cpu','conservative_rep_cpu'),[dict(R=32,reps=n,blocks=16,draws=48,remaining_cpu=remaining,conservative_rep_cpu=rate)])
        data=[]
        print(f'wired reference: {n} independent paths locked after timing; {rate:.2f} CPU s each budgeted',flush=True)
        for j in range(0,n,2):
            left=CAP-initial-(cpu()-start[0])-10
            if left<3:break
            batch=range(j,min(n,j+2));futures=[pool.submit(one,exe,'wired-ref',32,'wired',0.,0,i,'exact',0,16,48,left/len(batch)) for i in batch]
            try:res=[z.result() for z in futures]
            except subprocess.CalledProcessError as e:
                if e.returncode not in (-24,-9):raise
                break
            for rows in res:data.extend(rows)
        if not data:raise RuntimeError('no wired calibration sampled')
        write(dest,HEAD,data);ledger('wired_reference',start,len(data)//16)
        if len(data)!=16*n:print('fixed CPU ceiling reached; completed independent references retained',flush=True)

def path_check():
    """Directly weighted original CTMC and a positive Feynman--Kac series on the free 2^3 cube."""
    if file('path-check.csv').exists():raise ValueError('path-level calibration already archived')
    start=tick();J=.221654626;V=8;states=range(1<<V);times=(.025,.13,.7);n=8192
    edges=[(i,i^axis) for i in range(V) for axis in (1,2,4) if not i&axis]
    spin=[tuple(1 if b>>i&1 else -1 for i in range(V)) for b in states]
    neighbors=[[j for j in range(V) if (i,j) in edges or (j,i) in edges] for i in range(V)]
    mag=[sum(q) for q in spin]
    gibbs=[math.exp(J*sum(q[i]*q[j] for i,j in edges)) for q in spin];partition=math.fsum(gibbs)
    gibbs=[w/partition for w in gibbs];thresholds=[];total=0.
    for w in gibbs:total+=w;thresholds.append(total)
    thresholds[-1]=1.
    rates=[[math.exp(-J*q[i]*sum(q[j] for j in neighbors[i])) for i in range(V)] for q in spin]
    totals=[sum(r) for r in rates]
    def evolution(t,f):
        out=[0.]*len(mag);term=list(map(float,f));prefactor=math.exp(-V*t);bound=1.
        for k in range(200):
            for i,y in enumerate(term):out[i]+=prefactor*y
            bound*=max(totals)*t/(k+1);prefactor*=t/(k+1)
            if (k+2)>max(totals)*t and bound*(1+max(map(abs,f)))/(1-max(totals)*t/(k+2))<1e-16:break
            term=[math.fsum(r*term[b^(1<<i)] for i,r in enumerate(rates[b])) for b in states]
        return out
    values={t:[] for t in times}
    for j in range(n):
        rng=random.Random(seed('real-path',0,'bilayer',0,j));q=bisect.bisect_right(thresholds,rng.random());m0=mag[q]
        now=0.;loss=0.;jump=rng.expovariate(totals[q])
        for t in times:
            while jump<t:
                loss+=(jump-now)*(totals[q]-V);now=jump;u=rng.random()*totals[q];cum=0.
                for i,rate in enumerate(rates[q]):
                    cum+=rate
                    if u<cum:break
                q^=1<<i;jump=now+rng.expovariate(totals[q])
            loss+=(t-now)*(totals[q]-V);now=t;weight=math.exp(loss)
            values[t].append((weight,m0*mag[q]/V))
    module=runpy.run_path(str(WORK/(NAME+'-summary.py')));rows=[]
    for t in times:
        k1=evolution(t,[1]*len(mag));km=evolution(t,mag)
        norm=math.fsum(p*v for p,v in zip(gibbs,k1));cross=math.fsum(p*m*y for p,m,y in zip(gibbs,mag,km))/(V*norm)
        static=module['exact_cube']('bilayer',t);norm2=math.exp(-V*t)*math.cosh(t)**V*static['partition']/partition
        if max(abs(norm-norm2),abs(cross-static['cross']))>5e-13:raise ArithmeticError('mismatched Feynman--Kac normalization')
        pairs=values[t];ws,ys=zip(*pairs);mw=statistics.fmean(ws);eb=statistics.fmean(w*y for w,y in pairs)/mw
        ew=statistics.stdev(ws)/math.sqrt(n);se=statistics.stdev(w*(y-eb)/mw for w,y in pairs)/math.sqrt(n)
        if abs(eb-cross)>6.4*se or abs(mw-norm)>6.4*ew:raise ArithmeticError('real weighted path calibration failed')
        rows.append(dict(t=t,paths=n,partition_static=norm2,partition_semigroup=norm,partition_raw=mw,partition_se=ew,
                         cross_static=static['cross'],cross_semigroup=cross,cross_raw=eb,cross_se=se,
                         weight_ess_fraction=mw**2/statistics.fmean(w*w for w in ws)))
    write(file('path-check.csv'),tuple(rows[0]),rows);ledger('true_path_check',start,n)

def rate_replay():
    dest=file('rate-replay.csv')
    if dest.exists():raise ValueError('local-rate replay already archived')
    if not file('wired.csv.gz').exists() or CAP-spent()<100:
        print('local replay omitted under its predeclared 100-second residual-budget condition');return
    start=tick();exe=compile_binary()
    raw={(int(r['R']),r['model'],float(r['x']),int(r['rep']),int(r['block'])):r
         for r in read(file('csv.gz')) if int(r['rep'])<4 and int(r['block'])<3}
    header=('R','model','x','rep','block','steps','cross','local_rate','local_pair')
    records=[];jobs=[]
    for R in (32,24,16,12,8,4):
        for model,x,idx,_,blocks,draws in design(R):
            if model=='base' or (model=='bilayer' and idx==2):
                for rep in range(4):jobs.append((R,model,x,idx,rep,draws))
    def replay(job,limit):
        R,model,x,idx,rep,draws=job;fine=16;per=draws//fine
        command=[exe,R,model,format(x,'.15g'),rep,seed('formal',R,model,idx,rep),'exact',0,128//fine,fine,max(2,int(limit)),'rate-replay']
        proc=subprocess.run(list(map(str,command)),capture_output=True,text=True,check=True)
        found=[dict(zip((*HEAD,'local_rate','local_pair'),r,strict=True)) for r in csv.reader(proc.stdout.splitlines())]
        for j in range(128//draws):
            archive=raw[R,model,x,rep,j];sub=found[j*per:(j+1)*per]
            for k in ('cross','chi4','spin_cross','align','source_chi','depth','vertical_connection'):
                replayed=statistics.fmean(float(row[k]) for row in sub)
                if not math.isclose(replayed,float(archive[k]),rel_tol=2e-12,abs_tol=2e-11):
                    raise ArithmeticError(f'original block failed to replay: {job}, {k}')
        return [{k:r[k] for k in header} for r in found]
    with ThreadPoolExecutor(2) as pool:
        for j in range(0,len(jobs),2):
            remaining=98-(cpu()-start[0])
            if remaining<4:break
            jobs2=jobs[j:j+2];futures=[pool.submit(replay,job,remaining/len(jobs2)) for job in jobs2]
            try:rows=[f.result() for f in futures]
            except subprocess.CalledProcessError as e:
                if e.returncode not in (-24,-9):raise
                break
            for group in rows:records.extend(group)
    write(dest,header,records);ledger('local_rate_replay',start,len({(r['R'],r['model'],r['rep']) for r in records}))

def rate_summary():
    if not file('rate-replay.csv').exists():return
    groups=defaultdict(lambda:defaultdict(list));orig=defaultdict(lambda:defaultdict(list))
    for r in read(file('rate-replay.csv')):groups[int(r['R']),r['model'],float(r['x'])][int(r['rep'])].append(r)
    for r in read(file('csv.gz')):
        key=int(r['R']),r['model'],float(r['x'])
        if key in groups:orig[key][int(r['rep'])].append(r)
    rows=[]
    for (R,model,x),chosen in groups.items():
        if len(chosen)<2:continue
        local={i:tuple(statistics.fmean(float(r[k]) for r in records) for k in ('local_rate','local_pair')) for i,records in chosen.items()}
        lst=orig[R,model,x];all_paths={i:tuple(statistics.fmean(float(r[k]) for r in blocks) for k in ('vertical_connection','diff')) for i,blocks in lst.items()}
        selected=set(chosen);outside=set(lst)-selected;p=len(selected)/len(lst)
        def evaluate(inside,other):
            b,pair=(statistics.fmean(local[i][j] for i in inside) for j in (0,1))
            terms={'local_rate':b,'local_pair':pair,'local_coefficient':pair/b}
            if model=='bilayer':
                conn,diff=(p*statistics.fmean(all_paths[i][j] for i in inside)+(1-p)*statistics.fmean(all_paths[i][j] for i in other) for j in (0,1))
                gamma=math.tanh(x);occ=(1-conn)/2;mis=diff/(2*occ)
                terms.update(occupancy_over_gamma=occ/gamma,occupancy_minus_local_rate=occ/gamma-b,
                             exact_rate_from_occupancy=occ/gamma+gamma*(1-occ),
                             exact_rate_identity_gap=occ/gamma+gamma*(1-occ)-b,
                             mismatch_excess_over_gamma=(mis-1)/gamma,mismatch_minus_local_coefficient=(mis-1)/gamma-pair/b)
            return terms
        full=evaluate(selected,outside);samples=[[evaluate(selected-{i},outside) for i in selected],
                                                 [evaluate(selected,outside-{i}) for i in outside]]
        for k,v in full.items():
            var=sum((len(g)-1)/len(g)*sum((a[k]-statistics.fmean(b[k] for b in g))**2 for a in g) for g in samples if len(g)>1)
            rows.append(dict(R=R,model=model,x=x,metric=k,estimate=v,se=math.sqrt(var),replayed=len(selected),all_reps=len(lst)))
    if rows:write(file('rate.csv'),tuple(rows[0]),rows)

def summary():
    module=runpy.run_path(str(WORK/(NAME+'-summary.py')))
    module['summarize'](file('csv.gz'),file('summary.csv'))
    scale=runpy.run_path(str(WORK/(NAME+'-scale.py')))
    scale['summarize'](file('csv.gz'),file('scale.csv'))
    if file('wired.csv.gz').exists():scale['boundary'](file('csv.gz'),file('wired.csv.gz'),file('boundary.csv'))
    rate_summary()

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('action',choices=('pilot','plan','run','check','path-check','wired','rate-replay','summary'))
    parser.add_argument('--out-dir',type=Path,default=OUT);args=parser.parse_args();OUT=args.out_dir
    if args.action=='pilot':OUT.mkdir(parents=True,exist_ok=True)
    {'pilot':pilot,'plan':plan,'run':production,'check':validate,'path-check':path_check,'wired':wired,'rate-replay':rate_replay,'summary':summary}[args.action]()
