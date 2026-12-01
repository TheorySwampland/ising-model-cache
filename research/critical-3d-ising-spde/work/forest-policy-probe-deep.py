"""Run a short, already registered local four-step policy on paired true foregrounds after the main simulation."""
import argparse,csv,gzip,importlib.util,math,os,resource,subprocess,tempfile,time
from pathlib import Path
p=Path(__file__).with_name("forest-policy-probe-run.py");spec=importlib.util.spec_from_file_location("forest_run",p)
parent=importlib.util.module_from_spec(spec);spec.loader.exec_module(parent)
# L, maximum paired foregrounds, blind seconds per complete report.
DESIGN=[(5,3072,.0026),(7,2048,.0100),(9,2048,.0267),(13,1024,.106),(17,512,.289),(21,256,.646)]
def main(largest=False):
    if not parent.file("leaf-L25.csv.gz").exists():raise RuntimeError("finish the primary single-core campaign first")
    for attempt in range(50):
        with parent.file("cost.csv").open() as f:ledger=list(csv.DictReader(f))
        if any(r["L"]=="25" and r["mode"]=="leaf" for r in ledger):break
        time.sleep(.2)
    else:raise RuntimeError("missing final primary CPU entry")
    main_cost=sum(float(r["sampler_cpu"]) for r in ledger)
    available=3490.-main_cost-20.
    forecast=sum(n*r for _,n,r in DESIGN)
    scale=min(1.,available/(1.25*forecast))
    if scale<=0:raise RuntimeError("no remaining CPU for the supplemental policy")
    plan=[dict(L=l,foregrounds=max(8,8*math.floor(n*scale/8)),blind_seconds=r) for l,n,r in DESIGN]
    def save_plan(name,rows):
        target=parent.file(name);tmp=target.with_name(target.name+".tmp")
        with tmp.open("w") as f:
            w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
        tmp.replace(target)
    costs=[]
    if parent.file("deep-cost.csv").exists():
        with parent.file("deep-cost.csv").open() as f:costs=list(csv.DictReader(f))
    spent=main_cost+sum(float(r["sampler_cpu"]) for r in costs)
    largest=largest or parent.file("deep-L25.csv.gz").exists()
    if largest:
        hist=next((r for r in costs if int(r["L"])==21),None)
        if hist is None:raise RuntimeError("finish the first paired sample before extending it")
        base={int(r["L"]):float(r["sampler_cpu"])/(int(r["records"])/3) for r in ledger if r["mode"]=="leaf"}
        rate=1.20*float(hist["sampler_cpu"])/int(hist["paired_foregrounds"])*base[25]/base[21]
        prior=main_cost+sum(float(r["sampler_cpu"]) for r in costs if int(r["L"])!=25)
        count=min(80,8*math.floor((3540-prior-8)/(8*rate)))
        if count<16:raise RuntimeError("not enough time to extend the paired physical box")
        plan.append(dict(L=25,foregrounds=count,blind_seconds=rate));save_plan("last-plan.csv",[plan[-1]])
    else:save_plan("deep-plan.csv",plan)
    for row in plan:
        l,n=row['L'],row['foregrounds'];name=f"deep-L{l}.csv.gz";part=parent.file(f"deep-L{l}.partial.csv.gz")
        if parent.file(name).exists():
            if not any(int(v["L"])==l and int(v["paired_foregrounds"])==n for v in costs):raise RuntimeError("missing prior supplemental CPU row")
            continue
        start=parent.cpu();wall=time.monotonic()
        def limit():
            cap=max(2,int((3550 if l==25 else 3510)-spent));resource.setrlimit(resource.RLIMIT_CPU,(cap,cap))
        cmd=["/tmp/forest-policy-probe-deep","detail",str((l-1)//2),"0",str(n),str(parent.SEED_LEAF),"0123"]
        with tempfile.TemporaryDirectory(prefix="forest-policy-chain-sample-") as temp:
            paths=Path(temp)/"paths.bin"
            env={**os.environ,"FOREST_POLICY_PATHS":str(paths)}
            with part.open("wb") as raw,gzip.GzipFile(fileobj=raw,mode="wb",mtime=0,compresslevel=3) as out:
                with subprocess.Popen(cmd,stdout=subprocess.PIPE,preexec_fn=limit,env=env) as proc:
                    count=0
                    for line in proc.stdout:out.write(line);count+=1
                    if proc.wait()!=0 or count!=4*n+1:raise RuntimeError("incomplete supplemental trajectory")
            N=l**3
            if paths.stat().st_size!=8+4*min(32,n)*(16+(N+7)//8+4*N+8*(N-1)):raise RuntimeError("truncated path sample")
            parent.file(f"paths-L{l}.bin.gz").write_bytes(gzip.compress(paths.read_bytes(),compresslevel=3,mtime=0))
        part.replace(parent.file(name));used=parent.cpu()-start;spent+=used
        costs.append(dict(L=l,policy="cavity4",paired_foregrounds=n,sampler_cpu=used,elapsed=time.monotonic()-wall))
        with parent.file("deep-cost.csv").open("w") as f:
            wr=csv.DictWriter(f,fieldnames=costs[0].keys());wr.writeheader();wr.writerows(costs)
        print("sealed local-four correction",l,n,used,"cum",spent,flush=True)
    if largest:save_plan("deep-plan.csv",plan)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--largest",action="store_true");a=p.parse_args();main(a.largest)
