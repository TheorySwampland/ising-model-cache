"""Replay the finite free foregrounds and store their independent group means."""
import argparse,csv,gzip,os,resource,subprocess,tempfile,time
from pathlib import Path
base=Path(__file__).resolve().parents[1];out=Path(os.environ.get("GHOST_FREE_OUTPUT",base/"output"))
plan=[(1,64,8,256),(2,64,4,1024),(3,64,2,2048)]
def name(s):return out/f"ghost-noise-window-probe-free.{s}"
def run(symmetric=False):
    spent=0.;ledger=[];prefix="equal-" if symmetric else ""
    if symmetric:
        with name("plan.csv").open() as f:spent=sum(float(row["cpu_seconds"]) for row in csv.DictReader(f))
    for R,groups,origins,draws in plan:
        if symmetric:draws//=4
        target=name(f"{prefix}R{R}.bin.gz")
        if target.exists():raise RuntimeError("a completed campaign is already present; use the analysis to replay it")
        def limit():
            cap=max(2,int(495-spent));resource.setrlimit(resource.RLIMIT_CPU,(cap,cap))
        with tempfile.TemporaryDirectory(prefix="ghost-noise-window-free-") as temp:
            raw=Path(temp)/"groups.bin";tic=resource.getrusage(resource.RUSAGE_CHILDREN)
            subprocess.run(["/tmp/ghost-noise-window-probe-free",str(R),str(groups),str(origins),str(draws),str(raw),"1" if symmetric else ".5"],
                           check=True,preexec_fn=limit)
            toc=resource.getrusage(resource.RUSAGE_CHILDREN);cpu=toc.ru_utime+toc.ru_stime-tic.ru_utime-tic.ru_stime;spent+=cpu
            N=8*R+1;O=(4*R+1)*(4*R+2)//2*N
            assert raw.stat().st_size==24+8*groups*(22+4*O)
            tmp=target.with_name(target.name+".tmp");tmp.write_bytes(gzip.compress(raw.read_bytes(),compresslevel=4,mtime=0));tmp.replace(target)
            ledger.append(dict(R=R,L=N,groups=groups,origins_per_group=origins,sweeps_per_origin=draws,cpu_seconds=cpu))
            with name(prefix+"plan.csv").open("w") as f:
                w=csv.DictWriter(f,fieldnames=ledger[0]);w.writeheader();w.writerows(ledger)
            print("sealed",R,round(spent,2),flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--symmetric",action="store_true");a=p.parse_args();run(a.symmetric)
