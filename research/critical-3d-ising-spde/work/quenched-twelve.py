"""Independent zero-field calibration and quenched experiment on the 25^3 free box."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import math
from pathlib import Path
import runpy
from statistics import fmean, stdev
import tempfile


HERE = Path(__file__).resolve().parent
SCALE = runpy.run_path(str(HERE / "quenched-scale.py"))
BILAYER = SCALE["SCREEN"]["BILAYER"]
R = H = 12
RAW = HERE.parent / "output" / "quenched-twelve.csv"
CAL = HERE.parent / "output" / "quenched-twelve.cal.csv"
LATE = HERE.parent / "output" / "quenched-twelve-late.csv"
CAL_CHAINS, CAL_BURN, CAL_BLOCKS, CAL_DRAWS = 12, 768, 8, 1024
BURN, BLOCKS, DRAWS = 192, 8, 48
LATE_FIELDS, LATE_BURN = 192, 768


def calibrate(path, jobs):
    with tempfile.TemporaryDirectory(prefix="ising-quenched-twelve-cal-") as tmp, ThreadPoolExecutor(jobs) as pool:
        binary = BILAYER["compile_probe"](tmp)
        futures = [pool.submit(BILAYER["simulate"], binary, "cal", R, H, 0, chain, 0,
                               None, CAL_BURN, CAL_BLOCKS, CAL_DRAWS) for chain in range(CAL_CHAINS)]
        rows = []
        for chain, future in enumerate(futures, 1):
            rows.extend(future.result())
            print(f"zero-field chains {chain}/{CAL_CHAINS}", flush=True)
    BILAYER["write_csv"](path,BILAYER["CAL_COLUMNS"],rows)


def read_cal(path):
    rows = BILAYER["read_csv"](path)
    if not rows or any((int(r["R"]),int(r["H"]))!=(R,H) for r in rows):
        raise ValueError("expected only the 25^3 calibration")
    w,V,meta = BILAYER["calibration"](rows)
    if len(V)!=1+CAL_CHAINS or len(rows)!=CAL_CHAINS*CAL_BLOCKS*len(meta):
        raise ValueError("incomplete zero-field calibration")
    xyz = {int(r["orbit"]): [int(r[k]) for k in ("x","y","z")] for r in rows}
    return w,V,meta,xyz


def describe(data):
    w,V,meta,xyz = data
    jack = BILAYER["jack"]
    weight = [sum(n*row[j] for j,(n,b) in meta.items()) for row in w]
    site_count = sum(n for n,b in meta.values())
    largest = max(range(len(meta)),key=w[0].__getitem__)
    relative = max(jack([row[j] for row in w[1:]])/w[0][j] for j in range(len(meta)))
    print(f"R=H={R}, sites={site_count}, orbits={len(meta)}, V={V[0]:.8f} ({jack(V[1:]):.8f}), "
          f"weight sum={weight[0]:.8f} ({jack(weight[1:]):.8f}), max orbit relative se={relative:.5%}")
    print(f"largest w={w[0][largest]:.8f} ({jack([row[largest] for row in w[1:]]):.8f})",flush=True)


def matched(base,late):
    def nominal(path):
        rows = [row for row in BILAYER["read_csv"](path) if int(row["variant"])==0]
        groups = {int(row["group"]):row for row in rows}
        if len(groups)!=len(rows) or any((int(r["R"]),int(r["H"]))!=(R,H) for r in rows):
            raise ValueError("expected unique field groups of the chosen box")
        return groups
    original, follow = nominal(base), nominal(late)
    if not follow.keys() <= original.keys() or len(follow)<2:
        raise ValueError("need matching independent field groups")
    if any(original[i][key]!=row[key] for i,row in follow.items() for key in ("fields","blocks","draws")):
        raise ValueError("production windows use different field counts or lengths")
    for k in ("var","joint","residual","witness_var","witness_joint"):
        a = [float(original[i][k]) for i in sorted(follow)]
        b = [float(follow[i][k]) for i in sorted(follow)]
        d = [y-x for x,y in zip(a,b,strict=True)]
        print(f"matched {k}: first={fmean(a):.7f}, later={fmean(b):.7f}, "
              f"difference={fmean(d):.7f}, se={stdev(d)/math.sqrt(len(d)):.7f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",choices=("calibrate","run","late","summary"))
    parser.add_argument("--cal",type=Path,default=CAL)
    parser.add_argument("--raw",type=Path,default=RAW)
    parser.add_argument("--late",type=Path)
    parser.add_argument("--jobs",type=int,default=4,choices=range(1,5))
    parser.add_argument("--fields",type=int,default=384)
    args = parser.parse_args()
    if args.action=="calibrate":
        calibrate(args.cal,args.jobs)
    data = read_cal(args.cal)
    describe(data)
    if args.action=="run":
        SCALE["run"](args.raw,args.jobs,args.fields,BURN,BLOCKS,DRAWS,calibrations={(R,H):data})
    if args.action=="late":
        w,V,meta,xyz = data
        nominal = ([w[0]],[V[0]],meta,xyz)
        SCALE["run"](args.late or LATE,args.jobs,LATE_FIELDS,LATE_BURN,BLOCKS,DRAWS,calibrations={(R,H):nominal})
        matched(args.raw,args.late or LATE)
    if args.action=="summary":
        SCALE["report"](args.raw,geometries=((R,H),))
        late = args.late or (LATE if args.raw==RAW else None)
        if late is not None and late.exists():
            matched(args.raw,late)
