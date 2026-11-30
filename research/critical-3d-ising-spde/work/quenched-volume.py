"""Calibrate and sample a selected free box in the quenched Ising experiment."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
import math
from pathlib import Path
import runpy
from statistics import fmean, stdev
import tempfile


HERE = Path(__file__).resolve().parent
SCALE = runpy.run_path(str(HERE / "quenched-scale.py"))
BILAYER = SCALE["SCREEN"]["BILAYER"]
CAL_CHAINS, CAL_BLOCKS, BLOCKS = 12, 8, 8


@dataclass(frozen=True)
class Design:
    radius: int
    stem: str
    cal_burn: int
    cal_draws: int
    burn: int
    draws: int
    fields: int
    late_burn: int
    late_fields: int
    starts: str

    def archive(self, suffix):
        return HERE.parent / "output" / (self.stem + suffix)


BOXES = {12: Design(12,"quenched-twelve",768,1024,192,48,384,768,192,"ordered-random"),
         20: Design(20,"quenched-twenty",1024,1536,384,64,320,1280,160,"opposed")}


def calibrate(design, path, jobs):
    R = design.radius
    with tempfile.TemporaryDirectory(prefix="ising-quenched-cal-") as tmp, ThreadPoolExecutor(jobs) as pool:
        binary = BILAYER["compile_probe"](tmp)
        futures = [pool.submit(BILAYER["simulate"],binary,"cal",R,R,0,c,0,None,
                               design.cal_burn,CAL_BLOCKS,design.cal_draws) for c in range(CAL_CHAINS)]
        rows = []
        for chain, future in enumerate(futures, 1):
            rows.extend(future.result())
            print(f"R={R}, zero-field chains {chain}/{CAL_CHAINS}", flush=True)
    BILAYER["write_csv"](path,BILAYER["CAL_COLUMNS"],rows)


def read_cal(design, path):
    R = design.radius
    rows = BILAYER["read_csv"](path)
    if not rows or any((int(r["R"]),int(r["H"]))!=(R,R) for r in rows):
        raise ValueError("unexpected zero-field geometry")
    w,V,meta = BILAYER["calibration"](rows)
    if len(V)!=1+CAL_CHAINS or len(rows)!=CAL_CHAINS*CAL_BLOCKS*len(meta):
        raise ValueError("incomplete zero-field calibration")
    xyz = {int(r["orbit"]): [int(r[k]) for k in ("x","y","z")] for r in rows}
    return w,V,meta,xyz


def describe(design, data):
    w,V,meta,xyz = data
    jack = BILAYER["jack"]
    weight = [sum(n*row[j] for j,(n,b) in meta.items()) for row in w]
    largest = max(range(len(meta)),key=w[0].__getitem__)
    relative = max(jack([row[j] for row in w[1:]])/w[0][j] for j in range(len(meta)))
    print(f"R=H={design.radius}, sites={sum(n for n,b in meta.values())}, orbits={len(meta)}, "
          f"V={V[0]:.8f} ({jack(V[1:]):.8f}), weight sum={weight[0]:.8f} ({jack(weight[1:]):.8f}), "
          f"max orbit relative se={relative:.5%}")
    print(f"largest w={w[0][largest]:.8f} ({jack([row[largest] for row in w[1:]]):.8f})", flush=True)


def independent_control(meta):
    norm = math.sqrt(sum(n*b*b for n,b in meta.values()))
    masses = [(n,b/norm) for n,b in meta.values()]
    I4 = sum(n*a**4 for n,a in masses)
    # The integrands are even. Each node includes both signs of its Gaussian coordinate.
    nodes = []
    for interval in range(10):
        for z, weight in SCALE["LEGENDRE"]:
            for sign in (-1,1):
                x = interval+(1+sign*z)/2
                p = weight*math.exp(-x*x/2)/math.sqrt(2*math.pi)
                nodes.append((x,p,math.tanh(x)))
    A = sum(p*(1-m*m) for x,p,m in nodes)
    q = 0.
    for n,a in masses:
        change = math.expm1(1.5*a*a)
        moment = sum(p*m*math.sin(a*x)*(change*math.cos(a*x)-2*math.sin(a*x/2)**2) for x,p,m in nodes)
        q += 2*n*a*math.exp(-2+a*a/2)*moment/SCALE["WITNESS_NORM"]
    return I4,A,q,math.sqrt(1-A)*I4


def largest_octant(data):
    w,V,meta,xyz = data
    # Both lobes avoid x=0. Assign y=0 and z=0 to their respective positive sides.
    largest = []
    for v,row in enumerate(w):
        mass = 0.
        for j,(n,b) in meta.items():
            x,y,z = xyz[j]
            if x==0:
                raise ValueError("the two-lobe octant formula requires disjoint x signs")
            mass += n*b*b/(row[j]*V[v]) * .5**(1+(y>0)+(z>0))
        largest.append(mass)
    return largest[0],BILAYER["jack"](largest[1:])


def matched(design, base, late):
    R = design.radius
    def nominal(path):
        rows = [row for row in BILAYER["read_csv"](path) if int(row["variant"])==0]
        groups = {int(row["group"]):row for row in rows}
        if len(groups)!=len(rows) or any((int(r["R"]),int(r["H"]))!=(R,R) for r in rows):
            raise ValueError("expected unique field groups of the selected box")
        return groups
    original, follow = nominal(base), nominal(late)
    if not follow or not follow.keys()<=original.keys():
        raise ValueError("need matching independent field groups")
    if any(original[i][key]!=row[key] for i,row in follow.items() for key in ("fields","blocks","draws")):
        raise ValueError("production windows use different field counts or lengths")
    for key in ("var","joint","residual","witness_var","witness_joint"):
        a = [float(original[i][key]) for i in sorted(follow)]
        b = [float(follow[i][key]) for i in sorted(follow)]
        d = [y-x for x,y in zip(a,b,strict=True)]
        se = stdev(d)/math.sqrt(len(d)) if len(d)>1 else math.nan
        print(f"matched {key}: first={fmean(a):.7f}, later={fmean(b):.7f}, "
              f"difference={fmean(d):.7f}, se={se:.7f}")


def main(default_radius=None):
    parser = argparse.ArgumentParser(description=__doc__)
    if default_radius is None:
        parser.add_argument("radius",type=int,choices=sorted(BOXES))
    parser.add_argument("action",choices=("calibrate","run","late","summary","control","lobe"))
    parser.add_argument("--cal",type=Path)
    parser.add_argument("--raw",type=Path)
    parser.add_argument("--late",type=Path)
    parser.add_argument("--lobe",type=Path)
    parser.add_argument("--jobs",type=int,default=4,choices=range(1,5))
    parser.add_argument("--fields",type=int)
    args = parser.parse_args()
    design = BOXES[default_radius if default_radius is not None else args.radius]
    R = design.radius
    raw = args.raw or design.archive(".csv")
    cal = args.cal or design.archive(".cal.csv")
    late = args.late or design.archive("-late.csv")
    lobe_path = args.lobe or design.archive("-lobe.csv.gz")
    if args.action=="calibrate":
        calibrate(design,cal,args.jobs)
    data = read_cal(design,cal)
    describe(design,data)
    if args.action in ("run","late"):
        fields = args.fields if args.fields is not None else (design.late_fields if args.action=="late" else design.fields)
        if args.action=="late" and R==20:
            lobe = runpy.run_path(str(HERE/"quenched-lobe.py"))
            lobe["run"](SCALE,design,data,late,lobe_path,fields,args.jobs)
        else:
            if args.action=="late":
                w,V,meta,xyz = data
                data = ([w[0]],[V[0]],meta,xyz)
            SCALE["run"](late if args.action=="late" else raw,args.jobs,fields,
                         design.late_burn if args.action=="late" else design.burn,BLOCKS,design.draws,
                         calibrations={(R,R):data},starts=design.starts)
        if args.action=="late":
            matched(design,raw,late)
    if args.action=="summary":
        SCALE["report"](raw,geometries=((R,R),))
        if (args.late is not None or raw==design.archive(".csv")) and late.exists():
            matched(design,raw,late)
    if args.action=="lobe" or (args.action=="late" and R==20):
        lobe = runpy.run_path(str(HERE/"quenched-lobe.py"))
        benchmark = lobe["check"](SCALE)
        print("mixed two-spin check:",", ".join(f"{x:.10f}" for x in benchmark),flush=True)
        lobe["report"](SCALE,lobe_path)
    if args.action=="control":
        shapes = {r:SCALE["SCREEN"]["calibration"](r,r) for r in (6,8)}
        for r,box in BOXES.items():
            if r <= R:
                shapes[r] = data if r==R else read_cal(box,box.archive(".cal.csv"))
        print("R,I4,independent_variance,independent_witness,witness_upper,largest_octant,octant_cal_se")
        for r,shape in shapes.items():
            print(r,*independent_control(shape[2]),*largest_octant(shape),sep=",")


if __name__=="__main__":
    main()
