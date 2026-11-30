"""Complete independent left/right Gaussian rectangles using archived diagonal corners."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
import io
import math
import os
from pathlib import Path
import runpy
from statistics import correlation, fmean, variance
import tempfile
from itertools import combinations, product


HERE = Path(__file__).resolve().parent
VOLUME = runpy.run_path(str(HERE/"quenched-volume.py"))
SCALE, DESIGN = VOLUME["SCALE"],VOLUME["BOXES"][20]
LOBE = runpy.run_path(str(HERE/"quenched-lobe.py"))
CAL = DESIGN.archive(".cal.csv")
DIAGONAL = DESIGN.archive("-lobe.csv.gz")
RAW = HERE.parent/"output"/"quenched-rectangle.csv.gz"
CROSS_SEED = 15842611300000
COLUMNS = ("R","rectangle","left_field","right_field","left_seed","right_seed","chain_seed_base",
           "variant","chain","U_left","U_right","m","q","ess","m_first","m_last","q_first","q_last")
PAIRS = tuple(combinations(range(4),2))


def read_diagonal(path):
    by_field = defaultdict(lambda:defaultdict(dict))
    with gzip.open(path,"rt",newline="") as f:
        for r in csv.DictReader(f):
            i,v,c = (int(r[k]) for k in ("field","variant","chain"))
            if int(r["R"])!=20 or int(r["H"])!=20 or c in by_field[i][v]:
                raise ValueError("invalid archived diagonal")
            by_field[i][v][c] = tuple(float(r[k]) for k in ("U_left","U_right","m","q"))
    if set(by_field)!=set(range(160)) or any(set(vs)!=set(range(13)) or
            any(set(cs)!=set(range(4)) for cs in vs.values()) for vs in by_field.values()):
        raise ValueError("incomplete archived diagonals")
    return by_field


def simulate(binary,index,vec,payload,diag):
    split,weights = vec
    right = index^1
    left_seed,_,x = SCALE["field_input"](20,index,len(weights[0]))
    right_seed,_,y = SCALE["field_input"](20,right,len(weights[0]))
    g = x[:split]+y[split:]
    seed = CROSS_SEED+8*index
    sim = SCALE["sample"](binary,20,20,seed,payload,g,DESIGN.late_burn,8,DESIGN.draws,DESIGN.starts)
    records = []
    for v,chains in sim.items():
        L = math.fsum(w*z for w,z in zip(weights[v][:split],g[:split],strict=True))
        T = math.fsum(w*z for w,z in zip(weights[v][split:],g[split:],strict=True))
        if (abs(L-diag[index][v][0][0])>1e-10 or abs(T-diag[right][v][0][1])>1e-10
            or abs(L+T-chains[0][0][0])>1e-10):
            raise ValueError("crossed fields fail to match the archived coordinates")
        for c,rows in chains.items():
            m,q,ess = SCALE["chain_mean"](rows)
            halves = ("","","","")
            if not v:
                first = SCALE["chain_mean"](rows[:4])
                last = SCALE["chain_mean"](rows[4:])
                halves = first[0],last[0],first[1],last[1]
            records.append((20,index//2,index,right,left_seed,right_seed,seed,v,c,L,T,m,q,ess,*halves))
    return records


def write_cross(path,rows):
    with tempfile.NamedTemporaryFile("wb",dir=path.parent,delete=False) as tmp:
        with gzip.GzipFile(filename="",mode="wb",fileobj=tmp,mtime=0) as packed:
            with io.TextIOWrapper(packed,encoding="utf8",newline="") as f:
                writer = csv.writer(f,lineterminator="\n")
                writer.writerow(COLUMNS)
                writer.writerows(rows)
        name = tmp.name
    os.chmod(name,0o644)
    os.replace(name,path)


def run(cal,diagonal,output,jobs):
    data = VOLUME["read_cal"](DESIGN,cal)
    diag = read_diagonal(diagonal)
    vec = LOBE["basis"](data,20)
    payload = SCALE["SCREEN"]["table"](data)
    records = []
    with tempfile.TemporaryDirectory(prefix="ising-cross-") as tmp, ThreadPoolExecutor(jobs) as pool:
        binary = SCALE["compile_probe"](tmp)
        for start in range(0,160,16):
            futures = [pool.submit(simulate,binary,i,vec,payload,diag) for i in range(start,start+16)]
            records.extend(r for task in futures for r in task.result())
            if (start+16)%32==0:
                print(f"off-diagonal environments {start+16}/160",flush=True)
    write_cross(output,records)


def read_cross(path,diagonal):
    result = defaultdict(lambda:defaultdict(dict))
    min_ess = 1.
    with gzip.open(path,"rt",newline="") as f:
        for row in csv.DictReader(f):
            i,j,v,c = (int(row[k]) for k in ("left_field","right_field","variant","chain"))
            if (j!=(i^1) or int(row["rectangle"])!=i//2 or int(row["R"])!=20 or c in result[i][v] or
                    int(row["chain_seed_base"])!=CROSS_SEED+8*i or
                    int(row["left_seed"])!=SCALE["NORMAL_SEED"]+20000000+i or
                    int(row["right_seed"])!=SCALE["NORMAL_SEED"]+20000000+j):
                raise ValueError("invalid cross corner or seed")
            L,T,m,q = (float(row[k]) for k in ("U_left","U_right","m","q"))
            ess = float(row["ess"])
            if not 0<ess<=1+1e-12:
                raise ValueError("invalid reweighting effective sample size")
            min_ess = min(min_ess,ess)
            if abs(L-diagonal[i][v][c][0])>1e-10 or abs(T-diagonal[j][v][c][1])>1e-10:
                raise ValueError("cross corner does not match its archived lobes")
            early,late = ((float(row["m_first"]),float(row["m_last"])) if not v else (m,m))
            q_early,q_late = ((float(row["q_first"]),float(row["q_last"])) if not v else (q,q))
            if abs((early+late)/2-m)>1e-10 or abs((q_early+q_late)/2-q)>1e-10:
                raise ValueError("inconsistent thermal window")
            result[i][v][c] = L,T,m,q,early,late,q_early,q_late
    if set(result)!=set(diagonal) or any(set(vs)!=set(range(13)) or
            any(set(cs)!=set(range(4)) for cs in vs.values()) for vs in result.values()):
        raise ValueError("incomplete cross-corner archive")
    return result,min_ess


def unbiased_square(x):
    return fmean(x[i]*x[j] for i,j in PAIRS)


def rectangle(corners):
    # The two archived diagonal corners precede the two newly crossed corners.
    def delta(x):
        return x[0]+x[1]-x[2]-x[3]
    def difference(k):
        return [delta([corner[c][2 if j<2 else k] for j,corner in enumerate(corners)]) for c in range(4)]
    d = difference(2)
    signal = unbiased_square(d)/4
    base = fmean(d)**2/4
    early,last = unbiased_square(difference(4))/4,unbiased_square(difference(5))/4
    values = dict(interaction=signal,square=base,thermal_bias=base-signal,
                  thermal_var=signal**2-math.prod(d)/16,
                  positive_start=d[0]*d[2]/4,negative_start=d[1]*d[3]/4,
                  mixed_start=(d[0]+d[2])*(d[1]+d[3])/16,
                  first_cross=early,last_cross=last,late_cross=last-early,rectangle_mean=fmean(d))
    values["start_difference"] = values["positive_start"]-values["negative_start"]
    values["start_spread"] = values["positive_start"]+values["negative_start"]-2*values["mixed_start"]
    slopes, residual, cross_groups, traces, early_s,late_s = [], [], [], [], [], []
    for j,corner in enumerate(corners):
        L,T = corner[0][:2]
        m = [corner[c][2] for c in range(4)]
        q = [corner[c][3] for c in range(4)]
        s = {(i,k):(q[i]+q[k])/2-m[i]*m[k] for i,k in PAIRS}
        slopes.append(s)
        for m_col,q_col,dest in ((4,6,early_s),(5,7,late_s)):
            if j<2:
                dest.append(fmean(s.values()))
            else:
                dest.append(fmean((corner[i][q_col]+corner[k][q_col])/2-corner[i][m_col]*corner[k][m_col]
                                  for i,k in PAIRS))
        U,D = L+T,L-T
        psi,kernel,_ = LOBE["functions"](SCALE,U,D)
        cubic = U*(U*U-D*D-2)/(2*math.sqrt(2))
        traces.append((psi,kernel,cubic,math.sqrt(2)*L*T,2*math.exp(-.5)*math.sinh(L)*math.sinh(T)))
        rr = unbiased_square([x-(L+T)/2 for x in m])
        residual.append(rr)
        if j>=2:
            sign = ("+" if L>=0 else "-")+("+" if T>=0 else "-")
            cross_groups.append((sign,fmean(m),fmean(s.values()),rr))
    ds = {pair:delta([s[pair] for s in slopes]) for pair in PAIRS}
    values["rectangle_var_difference"] = fmean(ds.values())
    partitions = (((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2)))
    ds_product = fmean(ds[p]*ds[k] for p,k in partitions)
    values["variance_interaction"] = ds_product/4
    values["average_delta"] = fmean(fmean(s.values())-.5 for s in slopes)
    values["variance_spread2"] = fmean((s[p]-.5)*(s[k]-.5) for s in slopes for p,k in partitions)
    weights = [delta(x)/4 for x in zip(*traces,strict=True)]
    avg_ds = fmean(ds.values())
    obs = [(fmean(d) if j in (0,2) else avg_ds)*w for j,w in enumerate(weights)]
    values.update(zip(("bounded_m","bounded_s","cubic_m","cubic_s","aligned_minus_opposed"),obs,strict=True))
    values["bounded_joint"] = (obs[0]+obs[1])/2
    values["cubic_joint"] = (obs[2]+obs[3])/2
    for key,j in (("bounded_s",1),("cubic_s",3),("aligned_minus_opposed",4)):
        values[key+"_thermal_var"] = weights[j]**2*(avg_ds**2-ds_product)
        values[key+"_half_shift"] = weights[j]*(delta(late_s)-delta(early_s))
        values[key+"_start_shift"] = weights[j]*(ds[0,2]-ds[1,3])
    for key,j in (("bounded_joint",0),("cubic_joint",2)):
        pair_est = {p:((d[p[0]]+d[p[1]])*weights[j]/2+ds[p]*weights[j+1])/2 for p in PAIRS}
        values[key+"_thermal_var"] = values[key]**2-fmean(pair_est[p]*pair_est[k] for p,k in partitions)
    values["residual"] = fmean(residual)
    L0,T0 = corners[0][0][:2]
    L1,T1 = corners[1][0][:2]
    return values,(L0-L1)*(T0-T1)>=0,cross_groups


def evaluate(diagonal,cross):
    result = {}
    for v in range(13):
        records = []
        for j in range(80):
            i = 2*j
            corners = [diagonal[i][v],diagonal[i+1][v],cross[i][v],cross[i+1][v]]
            records.append(rectangle(corners))
        result[v] = records
    return result


def summarize(rows):
    base = [v for v,sign,groups in rows]
    out = {key:fmean(r[key] for r in base) for key in base[0]}
    out["additive_part"] = out["residual"]-out["interaction"]
    out["interaction_share"] = out["interaction"]/out["residual"] if out["residual"]>0 else math.nan
    sq_delta = out["average_delta"]**2-variance(r["average_delta"] for r in base)/len(base)
    spread = out["variance_spread2"]-sq_delta
    out["field_variance_S"] = spread
    out["variance_interaction_share"] = out["variance_interaction"]/spread if spread>0 else math.nan
    for name,selection in (("same_displacement",True),("opposite_displacement",False)):
        selected = [r for r,sign,groups in rows if sign==selection]
        out[name] = fmean(r["interaction"] for r in selected) if selected else math.nan
        out[name+"_deltaS"] = fmean(r["rectangle_var_difference"] for r in selected) if selected else math.nan
    out["displacement_difference"] = out["same_displacement"]-out["opposite_displacement"]
    for sign in ("++","+-","-+","--"):
        xs = [entry[1:] for r,sg,gr in rows for entry in gr if entry[0]==sign]
        for i,k in enumerate(("m","S","r2")):
            out["cross_"+sign+"_"+k] = fmean(x[i] for x in xs) if xs else math.nan
    for key in ("m","S","r2"):
        out["mixed_quadrant_difference_"+key] = out["cross_+-_"+key]-out["cross_-+_"+key]
    return out


def report(diagonal_path,cross_path):
    diagonal = read_diagonal(diagonal_path)
    crossed,min_ess = read_cross(cross_path,diagonal)
    all_variants = evaluate(diagonal,crossed)
    rows = all_variants[0]
    vals = summarize(rows)
    leave_rect = [summarize(rows[:i]+rows[i+1:]) for i in range(len(rows))]
    leave_cal = [summarize(seq) for v,seq in all_variants.items() if v]
    jack = VOLUME["BILAYER"]["jack"]
    for key,value in vals.items():
        if key.endswith("_thermal_var"):
            continue
        sp = jack([r[key] for r in leave_rect])
        fixed_cal = key in ("first_cross","last_cross","late_cross") or key.endswith("_half_shift")
        sc = math.nan if fixed_cal else jack([r[key] for r in leave_cal])
        print(f"{key:25s} {value: .8f} production_se={sp:.8f} calibration_se={sc:.8f} total_se={math.hypot(sp,sc):.8f}")
    n = len(rows)
    total_var = variance(r["interaction"] for r,sign,groups in rows)
    thermal = vals["thermal_var"]
    print(f"interaction se decomposition: field={math.sqrt(max(0.,total_var-thermal)/n):.8f}, "
          f"thermal={math.sqrt(max(0.,thermal)/n):.8f}, raw between-field variance={total_var-thermal:.8g}")
    for k in ("bounded_s","cubic_s","aligned_minus_opposed","bounded_joint","cubic_joint"):
        total_var = variance(r[k] for r,sign,gr in rows)
        mc = vals[k+"_thermal_var"]
        deleted = [d[k] for d in leave_rect]
        print(f"{k} sampling: field_se={math.sqrt(max(0.,total_var-mc)/n):.8f}, "
              f"thermal_se={math.sqrt(max(0.,mc)/n):.8f}, "
              f"leave-one range=[{min(deleted):.8f},{max(deleted):.8f}]")
    print("correlation of mixed cubic and finite-bias susceptibility estimates",
          correlation([r["cubic_s"] for r,sg,gr in rows],[r["aligned_minus_opposed"] for r,sg,gr in rows]))
    print("rectangle displacement counts:",sum(s for r,s,gr in rows),sum(not s for r,s,gr in rows))
    print("crossed quadrant counts:",{tag:sum(e[0]==tag for r,s,gr in rows for e in gr) for tag in ("++","+-","-+","--")})
    print(f"minimum crossed calibration ESS fraction {min_ess:.9f}")


def check():
    for mu in (0.,.3):
        estimates,heat,correction = [],[],[]
        for signs in product((-1,1),repeat=4):
            d = [mu+.2*s for s in signs]
            i = unbiased_square(d)/4
            estimates.append(i)
            correction.append(fmean(d)**2/4-i)
            heat.append(i*i-math.prod(d)/16)
        true_variance = fmean((x-mu**2/4)**2 for x in estimates)
        if (abs(fmean(estimates)-mu**2/4)>1e-12 or abs(fmean(heat)-true_variance)>1e-12
            or abs(fmean(correction)-.2**2/16)>1e-12):
            raise ArithmeticError("thermal correction failed")
    for coefficient in (0.,.4):
        vals = []
        for L,T,M,V in product((-.5,.5),repeat=4):
            corners = []
            for a,b in ((L,T),(M,V),(L,V),(M,T)):
                m = math.tanh(a)+math.sin(b)+coefficient*a*b
                q = m*m+.9+.1*a*b
                corners.append({c:(a,b,m,q,m,m,q,q) for c in range(4)})
            result,sign,groups = rectangle(corners)
            vals.append((result["interaction"],result["variance_interaction"]))
        first,second = map(fmean,zip(*vals,strict=True))
        if abs(first-coefficient**2/16)>1e-12 or abs(second-.1**2/16)>1e-12:
            raise ArithmeticError("four-corner interaction identity failed")
    print("Rectangular projection, independent thermal squares, and conditional variance identities verified.")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",choices=("run","summary","check"))
    parser.add_argument("--cal",type=Path,default=CAL)
    parser.add_argument("--diagonal",type=Path,default=DIAGONAL)
    parser.add_argument("--raw",type=Path,default=RAW)
    parser.add_argument("--jobs",type=int,choices=range(1,5),default=4)
    opts = parser.parse_args()
    if opts.action=="run":
        run(opts.cal,opts.diagonal,opts.raw,opts.jobs)
    elif opts.action=="check":
        check()
    else:
        report(opts.diagonal,opts.raw)
