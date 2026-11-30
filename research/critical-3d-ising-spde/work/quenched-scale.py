"""Quenched random-field moments for the calibrated, smooth Ising probe."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
from itertools import product
import math
import os
from pathlib import Path
import random
import runpy
from statistics import fmean, stdev, variance
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
SCREEN = runpy.run_path(str(HERE / "screen-moment.py"))
RAW = HERE.parent / "output" / "quenched-scale.csv"
GEOMETRIES = SCREEN["GEOMETRIES"]
FIELDS, GROUP, BURN, BLOCKS, DRAWS = 384, 16, 128, 8, 32
MAIN = ("var", "residual", "stein", "joint", "ibp_gap", "witness",
        "witness_var", "witness_joint", "witness_gap")
EXTRA = ("variance_mse", "ordered_m", "ordered_q", "late_var", "late_residual",
         "m_single", "m_block", "m_double", "q_single", "q_block", "q_double")
STAT = tuple(k + suffix for k in MAIN for suffix in ("_second", "_mc"))
COLUMNS = ("R", "H", "group", "variant", "fields", "burn", "blocks", "draws",
           *MAIN, *STAT, *EXTRA, "ess_min")
NORMAL_SEED, SPIN_SEED = 7842611300000, 9842611300000
RHO = 2 * math.exp(-1.5)
WITNESS_NORM = math.sqrt((1-math.exp(-8))/2 - RHO*(math.exp(-.5)-math.exp(-4.5))
                         + RHO**2*(1-math.exp(-2))/2)
WITNESS_HERMITE = [(n,(2**n-2)**2/math.factorial(n)) for n in range(3,102,2)]
KERNEL_NORM2 = sum(c/n for n,c in WITNESS_HERMITE)/sum(c for n,c in WITNESS_HERMITE)
# The elementary integral bounds for the two-frequency kernel are derived in quenched-twenty.md.
KERNEL_FLOOR, KERNEL_CEILING = -1.18, 1.71
LEGENDRE = ((.0950125098376374,.1894506104550685),(.2816035507792589,.1826034150449236),
            (.4580167776572274,.1691565193950025),(.6178762444026438,.1495959888165767),
            (.7554044083550030,.1246289712555339),(.8656312023878318,.0951585116824928),
            (.9445750230732326,.0622535239386479),(.9894009349916499,.0271524594117541))


def witness(U):
    return (math.sin(2*U)-RHO*math.sin(U))/WITNESS_NORM


def stein_kernel(U):
    # Integrate the Gaussian semigroup expression for the same bounded witness.
    panels = max(1,math.ceil(abs(U)/4))
    total = 0.
    for panel in range(panels):
        for node, weight in LEGENDRE:
            for sign in (-1,1):
                s = (panel+(1+sign*node)/2)/panels
                v = 1-s*s
                total += weight*(2*math.exp(-2*v)*math.cos(2*s*U)
                                 -RHO*math.exp(-v/2)*math.cos(s*U))
    return total/(2*panels*WITNESS_NORM)


def compile_probe(tmp):
    binary = Path(tmp) / "quenched-scale"
    subprocess.run([os.environ.get("CXX", "c++"), "-O3", "-std=c++20",
                    str(HERE / "quenched-scale.cpp"), "-o", str(binary)], check=True)
    return binary


def sample(binary, R, H, seed, payload, g, burn, blocks, draws, starts="ordered-random"):
    args = [binary, R, H, seed, burn, blocks, draws]
    if starts!="ordered-random":
        args.append(starts)
    data = payload + "\n" + " ".join(map(str, g))
    run = subprocess.run(list(map(str, args)), input=data, text=True, capture_output=True, check=True)
    variants = defaultdict(lambda: defaultdict(list))
    for row in csv.reader(run.stdout.splitlines()):
        chain, block, variant = map(int, row[:3])
        variants[variant][chain].append(tuple(map(float, row[3:])))
    return variants


def chain_mean(records):
    U, w, w2, m, q, m2, q2 = map(fmean, zip(*records, strict=True))
    return m/w, q/w, w*w/w2


def paired(chains, U):
    x = [chain_mean(records) for records in chains]
    half = U/2
    psi, kernel = witness(U), stein_kernel(U)
    estimates = []
    for i in (0, 2):
        m1, q1, _ = x[i]
        m2, q2, _ = x[i+1]
        v = (q1+q2)/2-m1*m2
        r = (m1+m2)/2-half
        estimates.append(dict(var=v, residual=(m1-half)*(m2-half), stein=U*r,
                              joint=(v-.5+U*r)/2, ibp_gap=v-.5-U*r, witness=psi*r,
                              witness_var=kernel*(v-.5), witness_joint=(psi*r+kernel*(v-.5))/2,
                              witness_gap=psi*r-kernel*(v-.5)))
    values = {k: (estimates[0][k]+estimates[1][k])/2 for k in MAIN}
    return estimates, values, min(e for m,q,e in x), x


def field_summary(variants, blocks, draws, starts="ordered-random"):
    result = {}
    for v, mapping in variants.items():
        chains = [mapping[c] for c in range(4)]
        if any(len(row)!=(1 if v else blocks) for row in chains):
            raise ValueError("incomplete field simulation")
        U = chains[0][0][0]
        pairs, values, ess, means = paired(chains, U)
        values["ess_min"] = ess
        values["variance_mse"] = (pairs[0]["var"]-.5)*(pairs[1]["var"]-.5)
        if v == 0:
            for k in MAIN:
                values[k+"_second"] = values[k]**2
                values[k+"_mc"] = (pairs[0][k]-pairs[1][k])**2/4
            values["ordered_m"] = (means[0][0]-means[1][0]+means[2][0]-means[3][0])/2
            values["ordered_q"] = (means[0][1]-means[1][1]+means[2][1]-means[3][1])/2
            if starts=="opposed":
                for j,k in enumerate(("start_m2","start_q2")):
                    values[k] = (means[0][j]-means[1][j])*(means[2][j]-means[3][j])
            early = paired([row[:blocks//2] for row in chains], U)[1]
            late = paired([row[blocks//2:] for row in chains], U)[1]
            for k in ("var", "residual"):
                values["late_"+k] = late[k]-early[k]
            for tag, column, square_col in (("m",3,5), ("q",4,6)):
                single, batched, doubled = [], [], []
                for records in chains:
                    block_values = [rec[column] for rec in records]
                    single.append((fmean(rec[square_col] for rec in records)-fmean(block_values)**2)
                                  * blocks*draws/(blocks*draws-1))
                    batched.append(draws*variance(block_values))
                    double = [(a+b)/2 for a,b in zip(block_values[::2], block_values[1::2], strict=True)]
                    doubled.append(2*draws*variance(double))
                for k, seq in (("single",single),("block",batched),("double",doubled)):
                    values[tag+"_"+k] = fmean(seq)
        result[v] = values
    return result


def field_input(R,field,sites):
    field_id = 1000000*R+field
    rng = random.Random(NORMAL_SEED+field_id)
    g = [rng.gauss(0, 1) for _ in range(sites)]
    return NORMAL_SEED+field_id,SPIN_SEED+8*field_id,g


def run_field(binary, R, H, field, payload, sites, burn, blocks, draws, starts="ordered-random"):
    _,sample_seed,g = field_input(R,field,sites)
    result = sample(binary,R,H,sample_seed,payload,g,burn,blocks,draws,starts)
    return field_summary(result,blocks,draws,starts)


def group_row(R,H,group,v,batch,burn,blocks,draws):
    row = dict(R=R,H=H,group=group,variant=v,fields=len(batch),burn=burn,blocks=blocks,draws=draws)
    for k in batch[0][v]:
        seq = [field[v][k] for field in batch]
        row[k] = min(seq) if k=="ess_min" else fmean(seq)
    return row


def run(raw, jobs, fields, burn, blocks, draws, *, calibrations=None, starts="ordered-random"):
    if not 1 <= jobs <= 4 or fields % GROUP or fields < GROUP or blocks < 4 or blocks%4 or draws < 1:
        raise ValueError("need 1–4 workers, full field groups, and a multiple of four sweep blocks")
    if starts not in ("ordered-random","opposed"):
        raise ValueError("unknown initial states")
    rows = []
    with tempfile.TemporaryDirectory(prefix="ising-quenched-") as tmp, ThreadPoolExecutor(jobs) as pool:
        binary = compile_probe(tmp)
        for R,H in (GEOMETRIES if calibrations is None else calibrations):
            data = SCREEN["calibration"](R,H) if calibrations is None else calibrations[R,H]
            payload, sites = SCREEN["table"](data), sum(n for n,b in data[2].values())
            for start in range(0, fields, GROUP):
                futures = [pool.submit(run_field,binary,R,H,i,payload,sites,burn,blocks,draws,starts)
                           for i in range(start, start+GROUP)]
                batch = [future.result() for future in futures]
                for v in range(len(data[1])):
                    rows.append(group_row(R,H,start//GROUP,v,batch,burn,blocks,draws))
                if (start+GROUP) % (4*GROUP) == 0 or start+GROUP == fields:
                    print(f"R={R}, {start+GROUP}/{fields} fields", flush=True)
    columns = (*COLUMNS,"start_m2","start_q2") if starts=="opposed" else COLUMNS
    SCREEN["BILAYER"]["write_csv"](raw,columns,rows)


def derived(rows):
    """Different disorder groups supply the two factors in squares of expectations."""
    def seq(key):
        return [float(r[key]) for r in rows]
    def independent_square(key):
        x = seq(key)
        return fmean(a*(sum(x)-a)/(len(x)-1) for a in x)
    delta = fmean(seq("joint"))
    delta2 = independent_square("joint")
    spread2 = fmean(seq("variance_mse"))-delta2
    nonlinear = independent_square("witness_joint")
    explained = nonlinear / KERNEL_NORM2
    result = dict(field_sd=math.sqrt(max(0,spread2)), all_linear_lower=nonlinear,
                  all_linear_upper=fmean(seq("residual"))-delta2, projected_var_lower=explained,
                  projected_share_lower=explained/spread2 if spread2>0 else math.nan)
    for eps in (.025,.05):
        above = max(0.,delta-eps)**2
        result[f"cantelli_{eps}"] = above/(max(0,spread2)+above) if above else 0.
    q = fmean(seq("witness_joint"))
    rms = math.sqrt(max(0.,fmean(seq("residual"))))
    for name,eta in (("tenth",.1),("quarter",.25),("half",.5)):
        block_norm = math.sqrt(sum(c*eta**(n-1) for n,c in WITNESS_HERMITE)/sum(c for n,c in WITNESS_HERMITE))
        result["block_margin_"+name] = abs(q)-block_norm*rms
    result["selected_gap"] = delta-q/KERNEL_FLOOR
    eps = .05
    numerator = max(0.,q-KERNEL_FLOOR*(delta-eps))
    second = fmean(seq("variance_mse"))-2*eps*delta+eps**2
    result["selected_tail_0.05"] = numerator**2/((KERNEL_CEILING-KERNEL_FLOOR)**2*second) if second>0 else math.nan
    return result


def report(raw, *, geometries=GEOMETRIES):
    records = SCREEN["BILAYER"]["read_csv"](raw)
    for R,H in geometries:
        groups = defaultdict(list)
        for r in records:
            if (int(r["R"]),int(r["H"])) == (R,H):
                groups[int(r["variant"])].append(r)
        base = groups[0]
        n = sum(int(r["fields"]) for r in base)
        if not n or len({int(r["fields"]) for r in base}) != 1:
            raise ValueError("expected equal nonempty field groups")
        def avg(k, v=0):
            return fmean(float(r[k]) for r in groups[v])
        def cal(k):
            values = [avg(k,v) for v in sorted(groups) if v]
            return SCREEN["BILAYER"]["jack"](values) if values else math.nan
        print(f"R={R} H={H}, fields={n}; columns: mean, disorder_se, thermal_se, calibration_se, total_se")
        for k in MAIN:
            mu = avg(k)
            field_var = (avg(k+"_second")-mu**2)*n/(n-1)
            thermal = avg(k+"_mc")
            gd, mc, calibration = math.sqrt(max(0,field_var-thermal)/n), math.sqrt(thermal/n), cal(k)
            print(f"{k:16s} {mu: .7f} {gd:.7f} {mc:.7f} {calibration:.7f} "
                  f"{math.sqrt(field_var/n+calibration**2):.7f}")
        diagnostics = ("variance_mse","ordered_m","ordered_q","late_var","late_residual","start_m2","start_q2")
        for k in (key for key in diagnostics if key in base[0]):
            disorder_mc = stdev(float(row[k]) for row in base)/math.sqrt(len(base)) if len(base)>1 else math.nan
            sc = cal(k) if k=="variance_mse" else 0.
            print(f"{k:16s} {avg(k): .7f} production_se={disorder_mc:.7f} calibration_se={sc:.7f}")
        if len(base)>2 and len(groups)>1:
            point = derived(base)
            leave_group = [derived(base[:i]+base[i+1:]) for i in range(len(base))]
            leave_cal = [derived(seq) for v,seq in groups.items() if v]
            jack = SCREEN["BILAYER"]["jack"]
            for k,y in point.items():
                print(f"{k:16s} {y: .7f} production_se={jack([x[k] for x in leave_group]):.7f} "
                      f"calibration_se={jack([x[k] for x in leave_cal]):.7f}")
        for key in ("m","q"):
            print(f"autocorrelation {key}: {avg(key+'_block')/avg(key+'_single'):.4f}, "
                  f"{avg(key+'_double')/avg(key+'_single'):.4f} (blocks of one and two lengths)")
        print("minimum calibration ESS fraction", min(float(r["ess_min"]) for seq in groups.values() for r in seq))


def check(starts="ordered-random"):
    for x in (0.,.15,1.,3.,6.,12.):
        step = 1e-5
        derivative = (stein_kernel(x+step)-stein_kernel(x-step))/(2*step)
        if abs(x*stein_kernel(x)-derivative-witness(x)) > 2e-8:
            raise ArithmeticError("Gaussian Stein kernel quadrature failed")
    states = list(product((-1,1), repeat=4))
    energies = [.221654626*sum(s[j]*s[(j+1)%4] for j in range(4)) for s in states]
    M = [sum(s)/4 for s in states]
    zero = list(map(math.exp, energies))
    V = sum(p*m*m for p,m in zip(zero,M))/sum(zero)
    weights = [1/(4*V), .72/(4*V)]
    variances = [V, 1.04*V]
    g = [1.8,-.9,.5,-.3]
    table = SCREEN["table"](([[w] for w in weights],variances,{0:(4,.25)},{0:[0,0,0]}))
    with tempfile.TemporaryDirectory(prefix="ising-quenched-square-") as tmp:
        exe = compile_probe(tmp)
        measured = [sample(exe,0,0,SPIN_SEED+i*8,table,g,64,8,512,starts) for i in range(12)]
    for v, (w, normalizer) in enumerate(zip(weights,variances,strict=True)):
        p = [math.exp(energy+math.sqrt(w)*sum(x*z for x,z in zip(s,g)))
             for energy,s in zip(energies,states)]
        m = sum(prob*y for prob,y in zip(p,M))/(sum(p)*math.sqrt(normalizer))
        q = sum(prob*y*y for prob,y in zip(p,M))/(sum(p)*normalizer)
        groups = []
        for sim in measured:
            chains = [sim[v][j] for j in range(4)]
            _, stats, _, raw = paired(chains,chains[0][0][0])
            groups.append((fmean(z[0] for z in raw), stats["var"]))
        for label, target, seq in zip(("mean","var"),(m,q-m*m),zip(*groups),strict=True):
            estimate, se = fmean(seq), stdev(seq)/math.sqrt(len(seq))
            print(f"square v={v} {label}: exact={target:.8f} measured={estimate:.8f} se={se:.8f}")
            if abs(estimate-target)>6*se+.0001:
                raise ArithmeticError("mixed-field square check failed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",choices=("run","summary","check"))
    parser.add_argument("--raw",type=Path,default=RAW)
    parser.add_argument("--jobs",type=int,default=4)
    parser.add_argument("--fields",type=int,default=FIELDS)
    parser.add_argument("--burn",type=int,default=BURN)
    parser.add_argument("--blocks",type=int,default=BLOCKS)
    parser.add_argument("--draws",type=int,default=DRAWS)
    parser.add_argument("--starts",choices=("ordered-random","opposed"),default="ordered-random")
    args = parser.parse_args()
    if args.action=="run":
        run(args.raw,args.jobs,args.fields,args.burn,args.blocks,args.draws,starts=args.starts)
    elif args.action=="summary":
        report(args.raw)
    else:
        check(args.starts)
