"""Separate, budgeted continuation of exactly the archived 640 L12 sample IDs."""

import argparse
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
import csv
from pathlib import Path
import runpy
import subprocess
import time


HERE=Path(__file__).resolve().parent
OUT=HERE.parent/"output"
OLD=runpy.run_path(str(HERE/"core-arm-twelve.py"))
N, ALL, MASK, Q=640, (1<<19)-1, (1<<16)-1, 1/129
UPPER, CDF=OLD["UPPER"], OLD["CDF"]
HEADER=("wave","sample","parts","group","age_index","complete","contact","two","cpu_seconds")
BUDGET=4700.0  # 160 further CPU seconds reserved within 1.35 core-hours.


def base_rows():
    rows=OLD["load"](OUT/"core-arm-twelve.csv")
    OLD["check"](rows)
    return rows


def old_children():
    with (OUT/"core-arm-twelve.replay.csv").open(newline="") as f:
        return {(int(r["sample"]),int(r["half"])):int(r["fine_double"]) for r in csv.DictReader(f)
                if int(r["completed"])}


def double_mask(mask,n):
    return sum(3<<(2*j) for j in range(n) if (mask>>j)&1)


def level(prev,parts,observed,previous=None):
    result=[double_mask(mask,parts*8) for mask in prev]
    for key,child in (previous or {}).items():
        i,g=key;shift=g*16; allowed=(result[i]>>shift)&MASK
        if child&~allowed:
            raise ValueError("archived completed child exceeded a recovered parent")
        result[i]=(result[i]&~(MASK<<shift))|(child<<shift)
    for (i,n,g,j),r in observed.items():
        if n!=parts or j!=2:
            continue
        shift=g*16;allowed=double_mask((prev[i]>>(8*g))&255,8)
        child=r["two"]&MASK
        if child&~allowed:raise ValueError("terminal child exceeded its parent")
        if previous and (i,g) in previous and previous[i,g]!=child:
            raise ValueError("old complete fine-grid measurements changed")
        result[i]=(result[i]&~(MASK<<shift))|(child<<shift)
    return result


def state(rows,logs):
    observed={}
    for r in logs:
        if r["complete"]:
            key=r["sample"],r["parts"],r["group"],r["age_index"]
            if key in observed:raise ValueError("duplicate complete measurement")
            observed[key]=r
    base=[]
    for old in rows:
        i=old["sample"]
        stage,h,d=old["last_stage"],old["last_contact"],old["last_two"]
        for j in (1,2):
            r=observed.get((i,1,0,j))
            if r is None:continue
            if j<stage or r["contact"]&~h or r["two"]&~d:
                raise ValueError("recovered genuine age history escaped original bounds")
            stage,h,d=j,r["contact"],r["two"]
        exact=not old["censored"] or stage==2 or (stage>=0 and d&MASK==0)
        base.append((stage,h,d,exact))
    m16=[r[2]&MASK for r in base]
    m32=level(m16,2,observed,old_children())
    m64=level(m32,4,observed)
    hot={}
    for (i,parts,group,j),r in observed.items():
        if parts==1 or j!=2:continue
        value=(((r["contact"]>>18)&1)+((r["two"]>>18)&1),
               ((r["contact"]>>17)&1)+((r["two"]>>17)&1))
        if i in hot and hot[i]!=value:raise ValueError("same-seed fixed high-beta trajectory changed")
        hot[i]=value
    return observed,base,m16,m32,m64,hot


def tasks(wave,rows,logs):
    observed,base,m16,m32,m64,hot=state(rows,logs)
    if wave=="core288":
        return [(r["sample"],1,0,1) for r in rows if r["censored"] and r["last_stage"]<1]
    if wave=="core1152":
        # Finish real reference doubles first, followed by the prospectively selected
        # independent terminal classification group and the remaining positive parents.
        candidates=[(0 if b[2]&(1<<17) else 1 if r["diagnostic"] else 2,r["sample"])
                    for r,b in zip(rows,base) if r["censored"] and b[0]!=2 and
                    (r["diagnostic"] or not b[3])]
        return [(i,1,0,2) for _,i in sorted(candidates)]
    parts,prev=(2,m16) if wave=="mesh32" else (4,m32)
    known=old_children() if parts==2 else {}
    counts=[sum((m>>j)&1 for m in prev) for j in range(parts*8)]
    candidates=[]
    for i,mask in enumerate(prev):
        for g in range(parts):
            parent=(mask>>(g*8))&255
            if not parent or (i,parts,g,2) in observed:continue
            if (i,g) in known:
                # Earlier fine replays read beta-star but did not retain beta=0.22939.
                want_hot=g==parts-1 and m32[i]&(1<<31) and i not in hot
                if not want_hot:continue
            score=max(counts[8*g+j] for j in range(8) if (parent>>j)&1)
            candidates.append((-score,i,-g))
    return [(i,parts,-minus_g,2) for _,i,minus_g in sorted(candidates)]


def job(exe,task,reserve):
    i,p,g,j=task
    cmd=[str(exe.resolve()),"job",str(i),str(p),str(g),str(j),str(reserve)]
    raw=subprocess.run(cmd,capture_output=True,text=True,check=True).stdout.strip().split(",")
    if len(raw)!=8:raise ValueError(f"malformed job output {raw}")
    row=dict(zip(HEADER[1:], [*map(int,raw[:7]),float(raw[7])]))
    if (row["sample"],row["parts"],row["group"],row["age_index"])!=task:
        raise ValueError("worker returned a different task")
    return row


def run(exe,raw):
    if raw.exists():raise ValueError("choose a new supplemental log")
    rows=base_rows();logs=[];spent=0.
    with raw.open("x",newline="") as f,ThreadPoolExecutor(max_workers=4) as pool:
        writer=csv.DictWriter(f,HEADER,lineterminator="\n");writer.writeheader();f.flush()
        for wave in ("core288","core1152","mesh32","mesh64"):
            work=tasks(wave,rows,logs);active={};next_id=0;done=0
            start=time.monotonic()
            while next_id<len(work) or active:
                available=BUDGET-spent-sum(active.values())
                while next_id<len(work) and len(active)<4 and available>2:
                    cap=90. if work[next_id][3]==1 else 200.
                    if active and available<cap:break
                    if not active and available<5:break
                    reserve=min(cap,available-1.)
                    fut=pool.submit(job,exe,work[next_id],reserve)
                    active[fut]=reserve+1.;available-=reserve+1.;next_id+=1
                if not active:break
                finished,_=wait(active,timeout=45,return_when=FIRST_COMPLETED)
                for fut in finished:
                    del active[fut]
                    r=fut.result();r["wave"]=wave
                    logs.append(r);writer.writerow(r);f.flush()
                    spent+=r["cpu_seconds"];done+=r["complete"]
                if finished and (done%12==0 or not active and next_id==len(work)):
                    print(wave,"completed",done,"requested",len(work),"total CPU seconds",round(spent,2),
                          "elapsed",round(time.monotonic()-start,1),flush=True)
            print("wave_end",wave,"complete",done,"requested",len(work),"total_CPU",spent,flush=True)
    print("terminal_additional_cpu_seconds",spent)


def read_log(path):
    with path.open(newline="") as f:
        reader=csv.DictReader(f)
        if tuple(reader.fieldnames or ())!=HEADER:raise ValueError("unexpected replay log schema")
        return [{k:(v if k=="wave" else float(v) if k=="cpu_seconds" else int(v)) for k,v in r.items()}
                for r in reader]


def analyze(raw,folder):
    rows=base_rows();logs=read_log(raw)
    obs,base,m16,m32,m64,hot=state(rows,logs)
    reports=[]
    def report(name,masks,ncells):
        counts=[sum((m>>j)&1 for m in masks) for j in range(ncells)]
        k=max(counts)
        reports.append((name,N,k,UPPER(k,N,.05),UPPER(k,N,.025),129*UPPER(k,N,.05),CDF(k,N,Q)))
        print(name,"counts",counts,"upper",reports[-1][3],"p",reports[-1][6])
        if ncells>1:
            prefix=next((j for j in range(ncells) if UPPER(max(counts[:j+1]),N,.05)>=Q),ncells)
            print("fixed_terminal_low_beta_prefix",prefix,"of",ncells,
                  "through_beta",(21642+1298*prefix/ncells)/1e5 if prefix else "none")
        OLD["threshold_belt"](masks,ncells)
        return counts
    for label,masks,n in (("mesh16",m16,16),("mesh32",m32,32),("mesh64",m64,64)):
        report(label,masks,n)
    report("guarded_nominal",[(b[2]>>17)&1 for b in base],1)
    report("physical_nominal",[(b[2]>>18)&1 for b in base],1)
    any_unknown=0;hupper=[];hexact=[]
    for i,m in enumerate(m64):
        if i in hot:
            real,guard=hot[i]
            if real==2 and not m&(1<<63):raise ValueError("high physical path escaped the final bracket")
            hupper.append(int(guard==2));hexact.append(int(real==2))
        else:
            flag=int(bool(m&(1<<63)))
            any_unknown+=flag;hupper.append(flag);hexact.append(flag)
    report("guarded_high_beta",hupper,1)
    report("physical_high_beta",hexact,1)
    print("high-beta terminal double physical",sum(hexact)-any_unknown,"possibly unresolved",any_unknown,
          "explicitly measured high-beta terminal configurations",len(hot))
    if not any_unknown and all(z[3] for z in base):
        pairs=[sum((((b[2]>>18)&1),v)==(a,c) for b,v in zip(base,hexact))
               for a,c in ((0,0),(0,1),(1,0),(1,1))]
        print("physical_terminal_pair_nominal_high_00_01_10_11",pairs)
    print("primary 16-grid all-double classifications settled",sum(z[3] for z in base),"of",N)
    for parts,prev in ((2,m16),(4,m32)):
        all_jobs=sum(bool((m>>(8*g))&255) for m in prev for g in range(parts))
        resolved=sum(bool((m>>(8*g))&255) and ((i,parts,g,2) in obs or
                     parts==2 and (i,g) in old_children()) for i,m in enumerate(prev) for g in range(parts))
        print("nonzero parent group completeness",parts*16,resolved,all_jobs)
    diag=[b for r,b in zip(rows,base) if r["diagnostic"] and b[0]==2]
    for lane in (16,17,18):
        cats=[sum((((h>>lane)&1)+((d>>lane)&1))==c for _,h,d,_ in diag) for c in range(3)]
        print("preassigned_terminal_diagnostics",lane,cats)
    print("cpu_seconds",sum(r["cpu_seconds"] for r in logs),"jobs",len(logs),
          "completed",sum(r["complete"] for r in logs))
    for wave in ("core288","core1152","mesh32","mesh64"):
        subset=[r for r in logs if r["wave"]==wave]
        print(wave,"complete",sum(r["complete"] for r in subset),"launched",len(subset),
              "CPU_seconds",sum(r["cpu_seconds"] for r in subset))
    OLD["save"](folder/"core-arm-twelve-complete.summary.csv",
                ["measurement","n","upper_double_hits","upper95","upper975","129_upper95","threshold_p"],reports)
    table=[];previous=old_children()
    for parts,masks in ((1,m16),(2,m32),(4,m64)):
        cells=parts*16;prefix=0
        for j in range(cells):
            hits=sum((m>>j)&1 for m in masks)
            if parts==1:
                unknown=sum(bool(m&(1<<j)) and not base[i][3] for i,m in enumerate(masks))
            else:
                unknown=sum(bool(m&(1<<j)) and (i,parts,j//16,2) not in obs and
                            not (parts==2 and (i,j//16) in previous) for i,m in enumerate(masks))
            prefix=max(prefix,hits)
            lo=(21642+1298*j/cells)/1e5; hi=(21642+1298*(j+1)/cells)/1e5
            table.append((cells,j+1,lo,hi,hits,unknown,UPPER(hits,N,.05),prefix,UPPER(prefix,N,.05)))
    OLD["save"](folder/"core-arm-twelve-complete.temperature.csv",
                ["cells","cell","beta_lo","beta_hi","charged_double_hits","uncomputed_positive_charges",
                 "upper95_pointwise","prefix_max_hits","upper95_prefix"],table)
    with (folder/"core-arm-twelve-complete.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("sample","final_base_stage","base_resolved","base_contact","base_two","mesh32_two","mesh64_two",
                    "high_beta_contact_class_if_sampled","high_beta_guarded_class_if_sampled",
                    "high_beta_physical_double_upper","high_beta_guarded_double_upper"))
        for i,b in enumerate(base):
            w.writerow((i,b[0],int(b[3]),b[1],b[2],m32[i],m64[i],*hot.get(i,("","")),hexact[i],hupper[i]))


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__);sp=ap.add_subparsers(dest="mode",required=True)
    r=sp.add_parser("run");r.add_argument("exe",type=Path);r.add_argument("log",type=Path)
    a=sp.add_parser("analyze");a.add_argument("log",type=Path);a.add_argument("--out",type=Path,default=OUT)
    args=ap.parse_args()
    if args.mode=="run":run(args.exe,args.log)
    else:analyze(args.log,args.out)
