"""Frozen independent foregrounds, paired reports and a separate stationary reference campaign."""
import argparse,csv,gzip,io,os,resource,subprocess,tempfile,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def file(s):return ROOT/"output"/f"forest-policy-probe.{s}"
# L, number of independent true CFTP configurations, reference chains, reference draws per chain.
PLAN=[(2,8192,192,256),(3,8192,192,256),(5,24576,256,384),(7,24576,256,384),
      (9,24576,256,384),(11,16384,256,384),(13,12288,256,384),
      (17,8192,256,384),(21,4608,256,384),(25,2048,256,384)]
SEED_LEAF=0xb1d72c4a30ea8b65
SEED_REF=0x0bde934cd17fe6a2
CAP=3480.
def cpu():
    p=resource.getrusage(resource.RUSAGE_CHILDREN);return p.ru_utime+p.ru_stime
def write_plan():
    with file("plan.csv").open("w") as f:
        w=csv.writer(f);w.writerow(("L","CFTP_sites_configurations","paired_policies","independent_reference_CFTP","reference_SW_sweeps","foreground_seed","reference_seed"))
        for L,n,k,b in PLAN:w.writerow((L,n,3,k,b,SEED_LEAF,SEED_REF))
def run(binary,mode,L,n,spec,seed,remaining):
    name=f"{mode}-L{L}.csv.gz";dst=file(name);part=file(f"{mode}-L{L}.partial.csv.gz")
    if dst.exists():return None
    start=cpu();wall=time.monotonic()
    def limit():
        cutoff=max(2,int(remaining));resource.setrlimit(resource.RLIMIT_CPU,(cutoff,cutoff))
    cmd=[binary,mode,str((L-1)//2),str(0),str(n),str(seed),str(spec)]
    with open(part,"wb") as raw:
        with gzip.GzipFile(fileobj=raw,mode="wb",mtime=0,compresslevel=3) as gz:
            with subprocess.Popen(cmd,stdout=subprocess.PIPE,preexec_fn=limit) as proc:
                count=0
                for line in proc.stdout:gz.write(line);count+=1
                if proc.wait()!=0:raise RuntimeError(f"incomplete physical job {mode} {L}")
    expected=1+n*(3 if mode=="leaf" else 1)
    if count!=expected:raise RuntimeError("incomplete trajectory file")
    part.replace(dst)
    return dict(L=L,mode=mode,records=count-1,sampler_cpu=cpu()-start,elapsed=time.monotonic()-wall)
def main():
    p=argparse.ArgumentParser();p.add_argument("--binary",default="/tmp/forest-policy-probe");a=p.parse_args();write_plan()
    costs=[]
    if file("cost.csv").exists():
        with file("cost.csv").open() as f:costs=list(csv.DictReader(f))
    for L,n,k,b in PLAN:
        for mode,number,spec,seed in (("ref",k,b,SEED_REF),("leaf",n,"012",SEED_LEAF)):
            spent=sum(float(r["sampler_cpu"]) for r in costs)
            row=run(a.binary,mode,L,number,spec,seed,CAP-spent)
            if row is None:continue
            costs.append(row)
            with file("cost.csv").open("w") as f:
                w=csv.DictWriter(f,fieldnames=tuple(row));w.writeheader();w.writerows(costs)
            print(f"sealed {L} {mode}: {row['records']} rows, {row['sampler_cpu']:.3f}s; cumulative {spent+row['sampler_cpu']:.3f}s",flush=True)
if __name__=="__main__":main()
