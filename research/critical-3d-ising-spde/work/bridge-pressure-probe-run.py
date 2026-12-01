"""Generate the frozen, single-core spin/FK ensemble for the thermal bridge."""
import argparse
import csv
from itertools import product
from pathlib import Path
import struct
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PREFIX = ROOT / "output" / "bridge-pressure-probe"
BETA = 0.221654626
X = (-4.5,-3.75,-3.,-2.5,-2.,-1.55,-1.,-.5,0.,.5,1.,1.55,2.,2.5,3.,3.75,4.5)
# L, independent activity pilot scale, burn, retained draws per independent chain.
CASES = ((3,.044,32,640),(9,.018,64,3000),(17,.0075,96,2400),
         (25,.0043,128,1450),(33,.00265,160,1184),(49,.00145,192,850),
         (65,.00102,224,720))
REPS = 12
COST_HEADER = ("L","beta","rep","seed","ordered","burn","draws","cpu")
MASK = (1<<64)-1

def mix(x):
    x=(x+0x9e3779b97f4a7c15)&MASK
    x=((x^(x>>30))*0xbf58476d1ce4e5b9)&MASK
    x=((x^(x>>27))*0x94d049bb133111eb)&MASK
    return x^(x>>31)

def destination(suffix):
    return Path(f"{PREFIX}.{suffix}")

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--binary",default="/tmp/bridge-pressure-probe")
    parser.add_argument("--cap",default=3450.,type=float,help="total recorded sampler cpu seconds")
    args=parser.parse_args()
    columns=("L","beta_center","delta_scale","rung_index","rung","beta","rep","sample","seed","ordered","burn","draws")
    plan=destination("plan.csv")
    with plan.open("w") as f:
        w=csv.writer(f);w.writerow(columns)
        for (L,h,burn,draws),j,r in product(CASES,range(len(X)),range(REPS)):
            w.writerow((L,BETA,h,j,X[j],format(BETA+h*X[j],".12f"),r,
                        "choose" if r<4 else "evaluate",mix(0xafc62357d98b4e01^mix(L)^mix(1024*j+r)),r%2,burn,draws))
    with plan.open() as f:
        jobs=list(csv.DictReader(f))
    spent=0.
    with tempfile.TemporaryDirectory(prefix="bridge-pressure-probe-") as folder:
        tmp=Path(folder)/"raw.bin"
        for L,h,burn,draws in CASES:
            final=destination(f"L{L}.zip")
            if final.exists():
                with zipfile.ZipFile(final) as z:
                    import io
                    spent+=sum(float(v["cpu"]) for v in csv.DictReader(io.StringIO(z.read("cost.csv").decode())))
                continue
            partial=destination(f"L{L}.partial.zip")
            costs=[]
            with zipfile.ZipFile(partial,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=2) as z:
                z.writestr("format.txt","one native little-endian record per sweep, NumPy dtype <i4 E,<i4 M,<i4 K,<i4 Cmax,<f8 S2,<f8 S4; E and M before SW recoloring, K/S2/S4 of its FK bond draw\n")
                for v in jobs:
                    if int(v["L"])!=L:continue
                    if spent>args.cap:raise RuntimeError("sampler CPU limit")
                    cmd=[args.binary,str(L),v["beta"],v["seed"],v["ordered"],v["burn"],v["draws"],str(tmp),v["rep"]]
                    result=subprocess.check_output(cmd,text=True).strip()
                    if tmp.stat().st_size!=draws*struct.calcsize("<iiiidd"):raise RuntimeError("short record")
                    z.write(tmp,f"j{int(v['rung_index']):02d}-r{int(v['rep']):02d}.bin")
                    costs.append(result);spent+=float(result.split(",")[-1])
                    if int(v["rep"])==REPS-1:
                        print(f"L={L} rung={v['rung']} cumulative_CPU={spent:.2f}",flush=True)
                z.writestr("cost.csv",",".join(COST_HEADER)+"\n"+"\n".join(costs)+"\n")
            partial.replace(final)
    print(f"sealed all ensembles; {spent:.3f} sampler CPU seconds",flush=True)

if __name__=="__main__":main()
