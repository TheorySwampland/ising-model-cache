"""Three warm-end rungs added after the choice subset alone reached the original grid boundary."""
import csv,io,math
import importlib.util
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
spec=importlib.util.spec_from_file_location("bridge_run",Path(__file__).with_name("bridge-pressure-probe-run.py"))
design=importlib.util.module_from_spec(spec);spec.loader.exec_module(design)
X=(-7.,-6.,-5.25)
CAP=3480.
BINARY="/tmp/bridge-pressure-probe"

def main():
    totals={}
    for L,*rest in design.CASES:
        with zipfile.ZipFile(design.destination(f"L{L}.zip")) as z:
            v=list(csv.DictReader(io.StringIO(z.read("cost.csv").decode())))
            totals[L]=sum(float(r["cpu"]) for r in v)
    spent=sum(totals.values());cases=design.CASES[1:]
    # Maximal original per-sweep rate would be wasteful on the disordered side.
    # Use every original temperature's mean cost with a 22% reserve before choosing the size.
    def forecast(scale):
        return sum(1.22*totals[L]*len(X)/len(design.X)*
                   (max(24,b//2)+max(32,math.floor(n*scale)))/(b+n) for L,h,b,n in cases)
    scale=.65
    while scale>.051 and forecast(scale)>CAP-spent-12:scale*=.90
    if forecast(scale)>CAP-spent-8:raise RuntimeError("insufficient core budget for extension")
    fields=("L","beta_center","delta_scale","rung_index","rung","beta","rep","sample","seed","ordered","burn","draws")
    jobs=[]
    for L,h,burn,draws in cases:
        for j,x in enumerate(X):
            for r in range(design.REPS):
                seed=design.mix(0xf192a6d25bc46837^design.mix(L)^design.mix(1024*j+r))
                jobs.append(dict(zip(fields,(L,design.BETA,h,j,x,format(design.BETA+x*h,".12f"),
                    r,"choose" if r<4 else "evaluate",seed,r%2,max(24,burn//2),max(32,math.floor(draws*scale))))))
    with design.destination("extend-plan.csv").open("w") as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(jobs)
    print("initial CPU",spent,"kept fraction",scale,"reserved estimate",forecast(scale),flush=True)
    with tempfile.TemporaryDirectory(prefix="bridge-pressure-probe-extend-") as folder:
        tmp=Path(folder)/"raw.bin"
        for L,h,burn,draws in cases:
            final=design.destination(f"hot-L{L}.zip")
            if final.exists():
                with zipfile.ZipFile(final) as z:
                    spent+=sum(float(v["cpu"]) for v in csv.DictReader(io.StringIO(z.read("cost.csv").decode())))
                continue
            part=design.destination(f"hot-L{L}.partial.zip")
            costs=[]
            with zipfile.ZipFile(part,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=2) as z:
                for v in jobs:
                    if v["L"]!=L:continue
                    if spent>=CAP-3:raise RuntimeError("core budget limit")
                    cmd=[BINARY,str(L),v["beta"],str(v["seed"]),str(v["ordered"]),str(v["burn"]),
                         str(v["draws"]),str(tmp),str(v["rep"])]
                    line=subprocess.check_output(cmd,text=True).strip()
                    if tmp.stat().st_size!=v["draws"]*32:raise RuntimeError("short archive record")
                    z.write(tmp,f"j{v['rung_index']:02d}-r{v['rep']:02d}.bin")
                    costs.append(line);spent+=float(line.split(",")[-1])
                z.writestr("cost.csv",",".join(design.COST_HEADER)+"\n"+"\n".join(costs)+"\n")
            part.replace(final);print("sealed hot endpoints",L,"cumulative CPU",spent,flush=True)
if __name__=="__main__":main()
