"""Summarize independent equilibrium chains for the activity-tilted bilayer.

Input blocks store means, and block 0 is the first retained block. Replicates
have equal weight after weighting their own blocks by steps. Point estimates
use the first downward crossing of consecutive raw points, linear in x and
response. The sensitivity calculation interpolates log(response) on that pair.

The multistratum jackknife deletes one replicate in one setting at a time and
adds independent stratum variances. A deletion at the common critical baseline
changes both half-height targets in the same evaluation. No other seeds pair.
The two-sided Bonferroni-t bands cover the baseline and both grids of every
input box as one family, with the smaller independent replicate df in each
contrast. Their inverse under monotonicity gives grid-resolution intervals
without interpolating the unknown response. The intervals use a chain-mean
Student approximation and are not exact finite-sample confidence bounds.
"""

import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
import gzip
import math
import os
from pathlib import Path
from statistics import fmean, stdev
import tempfile


OUT = Path(__file__).resolve().parents[1] / "output"
PREFIX = "activity-bilayer-probe"
OBSERVABLES = ("cross", "auto", "diff", "chi4", "spin_cross", "align", "source_chi")
OPTIONAL = ("spin4", "vertical_connection", "spin_diff")
MODELS = ("bilayer", "cool")
BASE = ("base", 0.)
NAN = math.nan
FIELDS = ("R", "model", "x", "metric", "estimate", "se", "lo", "hi", "z", "chains",
          "blocks", "steps", "starts", "grid_left", "grid_right", "raw_downcrossings",
          "changed_brackets", "missing_deletions")


def ratio(x, y):
    return x/y if y else NAN


def jackknife_variance(values):
    if len(values) < 2 or not all(map(math.isfinite, values)):
        return NAN
    center = fmean(values)
    return (len(values)-1)/len(values)*math.fsum((x-center)**2 for x in values)


def read_groups(raw):
    groups = defaultdict(lambda: defaultdict(list))
    raw = Path(raw)
    opener = gzip.open if raw.suffix == ".gz" else open
    with opener(raw, "rt", newline="") as f:
        reader = csv.DictReader(f)
        required = {"R", "model", "x", "rep", "block", "steps", *OBSERVABLES}
        missing = required.difference(reader.fieldnames or ())
        if missing:
            raise ValueError(f"Missing block columns: {sorted(missing)}")
        inner = [k for k in reader.fieldnames if k.startswith("inner") and k[5:].isdigit()]
        for row in reader:
            r, model, x = int(row["R"]), row["model"], float(row["x"])
            if (model, x) != BASE and (model not in MODELS or not math.isfinite(x) or x <= 0):
                raise ValueError(f"Invalid setting {(r, model, x)}")
            block, steps = int(row["block"]), int(row["steps"])
            if block < 0 or steps <= 0:
                raise ValueError("Expected positive-length retained blocks numbered from zero")
            cols = (*OBSERVABLES, *(k for k in OPTIONAL if k in row),
                    *(k for k in inner if model == "base" and int(k[5:]) <= r))
            values = {k: float(row[k]) for k in cols if row[k].strip()}
            # Inner windows may be unavailable at a given box, as may selected
            # ancillary channels. The primary cross is required on every block.
            values = {k: v for k,v in values.items() if math.isfinite(v)}
            if "cross" not in values:
                raise ValueError(f"Missing cross in {(r, model, x, row['rep'], block)}")
            depth = float(row["depth"]) if row.get("depth", "").strip() else None
            groups[r, model, x][row["rep"]].append((block, steps, values, row.get("start") or "unknown", depth))
    if not groups:
        raise ValueError("No retained blocks")
    return groups


@dataclass
class Chain:
    values: dict
    blocks: int
    steps: int
    start: str
    block_size: int | None


def chain_average(rows):
    rows = sorted(rows, key=lambda row: row[0])
    if [r[0] for r in rows] != list(range(len(rows))):
        raise ValueError("Incomplete or repeated retained blocks within a replicate")
    if len({(r[3], r[4]) for r in rows}) != 1:
        raise ValueError("Start metadata changes within one replicate")
    steps = sum(r[1] for r in rows)
    common = set.intersection(*(set(r[2]) for r in rows))
    values = {k: math.fsum(r[1]*r[2][k] for r in rows)/steps for k in sorted(common)}
    pairs = {"spin_minus_fk": ("spin_cross", "cross"), "diff_minus_spin_diff": ("diff", "spin_diff"),
             "align_minus_vertical_connection": ("align", "vertical_connection")}
    for key,(first,second) in pairs.items():
        if {first,second} <= common:
            values[key] = math.fsum(r[1]*(r[2][first]-r[2][second]) for r in rows)/steps
    if "vertical_connection" in common:
        values["mismatch_fraction"] = math.fsum(r[1]*(1-r[2]["vertical_connection"])/2 for r in rows)/steps
    if {"auto", "diff"} <= common:
        values["auto_minus_diff_minus_cross"] = math.fsum(
            r[1]*(r[2]["auto"]-r[2]["diff"]-r[2]["cross"]) for r in rows)/steps
    depth = rows[0][4]
    if depth is not None:
        values["cftp_depth"] = depth
    if "auto" in common:
        values["_auto_rep2"] = values["auto"]**2
    values["_cross_rep2"] = values["cross"]**2
    sizes = {r[1] for r in rows}
    size = next(iter(sizes)) if len(sizes) == 1 else None
    n = len(rows)
    if n >= 2:
        halves = rows[:n//2], rows[-(n//2):]
        early, late = (math.fsum(r[1]*r[2]["cross"] for r in h)/sum(r[1] for r in h) for h in halves)
        values["cross_late_minus_early"] = late-early
        if size is not None:
            b = [r[2]["cross"] for r in rows]
            values["_cross_block2"] = fmean(t*t for t in b)
            values["_cross_lagprod"] = fmean(t*u for t,u in zip(b, b[1:]))
            values["_cross_adjacent_diff2"] = fmean((t-u)**2 for t,u in zip(b,b[1:]))
    return Chain(values, n, steps, rows[0][3], size)


class Cell:
    def __init__(self, groups):
        self.chains = [chain_average(rows) for rows in groups.values()]
        self.n = len(self.chains)
        if self.n < 2:
            raise ValueError("At least two independent replicates are needed per setting")
        keys = set.intersection(*(set(r.values) for r in self.chains))
        self.avg = {k: fmean(r.values[k] for r in self.chains) for k in sorted(keys)}
        self.cross_se = stdev(r.values["cross"] for r in self.chains)/math.sqrt(self.n)
        shapes = {(r.blocks, r.block_size) for r in self.chains}
        self.block_count = self.chains[0].blocks if len(shapes) == 1 and self.chains[0].block_size else 0

    def leaves(self):
        for row in self.chains:
            yield {k: v+(v-row.values[k])/(self.n-1) for k,v in self.avg.items()}

    def meta(self):
        start = Counter(row.start for row in self.chains)
        return dict(chains=self.n, blocks=sum(r.blocks for r in self.chains),
                    steps=sum(r.steps for r in self.chains),
                    starts=",".join(f"{key}={v}" for key,v in sorted(start.items())))


def local_metrics(s, n, block_count):
    ans = {k: v for k,v in s.items() if not k.startswith("_")}
    if "auto" in s:
        ans["endpoint_correlation"] = ratio(s["cross"],s["auto"])
        if "diff" in s:
            ans["endpoint_decorrelation"] = ratio(s["diff"],s["auto"])
    if s.get("mismatch_fraction", 0.) > 0 and "diff" in s:
        ans["mismatch_susceptibility"] = s["diff"]/(2*s["mismatch_fraction"])
    if n > 1 and "chi4" in s and "_auto_rep2" in s:
        auto = s["auto"]
        auto_sq = auto**2-(s["_auto_rep2"]-auto**2)/(n-1)
        ans["binder_within_layer"] = 3-ratio(s["chi4"], auto_sq)
    if n > 1 and block_count >= 2 and "_cross_lagprod" in s:
        mean_sq = s["cross"]**2
        var_rep = (s["_cross_rep2"]-mean_sq)*n/(n-1)
        pop_sq = mean_sq-var_rep/n
        var_block = s["_cross_block2"]-pop_sq
        ans["cross_lag1_block"] = ratio(s["_cross_lagprod"]-pop_sq, var_block)
        # Stationarity gives Cov(B_j,B_{j+1}) = Var(B_j) - E(B_{j+1}-B_j)^2/2.
        # Applying the identity before centering avoids noise from the two unequal time endpoints.
        ans["cross_lag1_block_from_differences"] = 1-ratio(s["_cross_adjacent_diff2"]/2,var_block)
        ans["cross_block_design_effect"] = ratio(block_count*var_rep, var_block)
    return ans


def exact_origin_or_split(cell, out, meta):
    starts = defaultdict(list)
    for c in cell.chains:
        starts[c.start.lower()].append(c.values["cross"])
    if all(len(starts.get(k, ())) >= 2 for k in ("hot","cold")):
        hot, cold = starts["hot"], starts["cold"]
        gap = fmean(hot)-fmean(cold)
        se = math.hypot(stdev(hot)/math.sqrt(len(hot)), stdev(cold)/math.sqrt(len(cold)))
        out.append(dict(**meta, metric="cross_hot_minus_cold", estimate=gap, se=se, z=ratio(gap,se)))


def local_rows(r, model, x, cell):
    meta = dict(R=r, model=model, x=x, **cell.meta())
    main = local_metrics(cell.avg, cell.n, cell.block_count)
    leaves = [local_metrics(s, cell.n-1, cell.block_count) for s in cell.leaves()]
    out = []
    for k,v in main.items():
        se = math.sqrt(jackknife_variance([s.get(k,NAN) for s in leaves]))
        checks = ("spin_minus_fk", "diff_minus_spin_diff", "align_minus_vertical_connection",
                  "auto_minus_diff_minus_cross", "cross_late_minus_early")
        z = ratio(v,se) if k in checks else NAN
        out.append(dict(**meta, metric=k, estimate=v, se=se, z=z))
    exact_origin_or_split(cell, out, meta)
    return out


@lru_cache(maxsize=None)
def student_critical(df, one_tail):
    """Two-sided Student upper quantile via the exact integer-df sine integral."""
    def probability(x):
        a = math.atan2(math.sqrt(df), x)
        sin, cos = math.sin(a), math.cos(a)
        n = df-1
        if n % 2:
            integral, total, first = 1-cos, 1., 3
        else:
            integral, total, first = a, math.pi/2, 2
        for j in range(first, n+1, 2):
            integral = ((j-1)*integral-sin**(j-1)*cos)/j
            total *= (j-1)/j
        return integral/(2*total)

    lo, hi = 0., 1.
    while probability(hi) > one_tail:
        hi *= 2
    for _ in range(50):
        mid = (lo+hi)/2
        if probability(mid) > one_tail:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


@dataclass(frozen=True)
class Fit:
    linear: float = NAN
    log_response: float = NAN
    left: float = NAN
    right: float = NAN
    downcrossings: int = 0

    @property
    def bracket(self):
        return (self.left,self.right) if self.downcrossings else None


def half_fit(points, target):
    hits = [(l,r,yl,yr) for (l,yl),(r,yr) in zip(points,points[1:]) if yl > target >= yr]
    if not hits:
        return Fit()
    l,r,yl,yr = hits[0]
    linear = l+(r-l)*(yl-target)/(yl-yr)
    log_value = l+(r-l)*math.log(yl/target)/math.log(yl/yr) if min(target, yr) > 0 else NAN
    return Fit(linear,log_value,l,r,len(hits))


def bilayer_loss_at_half(settings, fit, chi):
    # The joined endpoint has diff=0 and no mismatched sites. At positive
    # times interpolate the two raw moments before forming any ratio.
    def endpoints(x):
        if x == 0:
            return 0.,0.
        s = settings["bilayer",x]
        density = s.get("mismatch_fraction", (1-s.get("vertical_connection",NAN))/2)
        return s.get("diff",NAN),density

    if fit.bracket is None:
        diff,density = NAN,NAN
    elif fit.linear in fit.bracket:
        diff,density = endpoints(fit.linear)
    else:
        w = (fit.linear-fit.left)/(fit.right-fit.left)
        left,right = endpoints(fit.left),endpoints(fit.right)
        diff,density = (a+w*(b-a) for a,b in zip(left,right))
    cross = chi/2
    gamma = math.tanh(fit.linear)
    mismatch = ratio(diff,2*density)
    return {"diff_at_half":diff,
            "endpoint_correlation_at_half":ratio(cross,cross+diff),
            "endpoint_fraction_of_loss_at_half":ratio(diff,cross),
            "mismatch_density_at_half":density,
            "mismatch_susceptibility_at_half":mismatch,
            "mismatch_excess_over_gamma_at_half":ratio(mismatch-1,gamma),
            "flip_rate_from_mismatch_at_half":gamma*(1-density)+ratio(density,gamma),
            "mismatch_density_over_gamma_at_half":ratio(density,gamma)}


def evaluate(settings, grids):
    base = settings[BASE]
    chi = base["cross"]
    fits = {}
    for model in MODELS:
        pts = [(0.,chi), *((x,settings[model,x]["cross"]) for x in grids[model])]
        fits[model] = half_fit(pts, chi/2)
    out = {}
    for model, name in (("bilayer","t_star"),("cool","delta_star")):
        fit = fits[model]
        out[model,name] = fit.linear
        out[model,name+"_log_response"] = fit.log_response
        out[model,name+"_log_minus_linear"] = fit.log_response-fit.linear
        out[model,name+"_chi_box"] = fit.linear*chi
        if "source_chi" in base:
            out[model,name+"_chi_center"] = fit.linear*base["source_chi"]
    t,d = fits["bilayer"], fits["cool"]
    for name,value in bilayer_loss_at_half(settings,t,chi).items():
        out["bilayer",name] = value
    out["joint","delta_star_over_t_star"] = ratio(d.linear,t.linear)
    out["joint","delta_star_over_t_star_log_response"] = ratio(d.log_response,t.log_response)
    return out, fits


def grid_rows(r, cells, grids, tail):
    base = cells[BASE]
    chi, sb = base.avg["cross"], base.cross_se
    crit0 = student_critical(base.n-1, tail)
    # The diagonal alone contributes 1 to the zero-field free susceptibility.
    baseline = (max(.5,(chi-crit0*sb)/2), (chi+crit0*sb)/2)
    out, regions = [], {}
    for model in MODELS:
        points = [(0.,chi/2,sb/2,*baseline)]
        prev = base
        for x in grids[model]:
            cell = cells[model,x]
            b, s = cell.avg["cross"], cell.cross_se
            gap, se = b-chi/2, math.hypot(s,sb/2)
            crit = student_critical(min(cell.n,base.n)-1,tail)
            points.append((x,gap,se,gap-crit*se,gap+crit*se))
            meta = dict(R=r,model=model,x=x,**cell.meta())
            rise, rise_se = b-prev.avg["cross"], math.hypot(s,prev.cross_se)
            out.append(dict(**meta,metric="adjacent_rise",estimate=rise,se=rise_se,z=ratio(rise,rise_se)))
            base_ratio_var = jackknife_variance([b/leave["cross"] for leave in base.leaves()])
            rs = math.sqrt((s/chi)**2+base_ratio_var)
            out.append(dict(**meta,metric="cross_over_base",estimate=b/chi,se=rs))
            prev = cell
        lowers = [max(p[3] for p in points[i:]) for i in range(len(points))]
        uppers = [min(p[4] for p in points[:i+1]) for i in range(len(points))]
        feasible = all(l <= u for l,u in zip(lowers,uppers))
        for (x,gap,se,lo,hi),l,u in zip(points,lowers,uppers):
            meta = dict(R=r,model=model,x=x)
            out.append(dict(**meta,metric="cross_minus_half_base",estimate=gap,se=se,lo=lo,hi=hi,
                            z=ratio(gap,se)))
            out.append(dict(**meta,metric="monotone_envelope",estimate=gap,lo=l,hi=u))
        out.append(dict(R=r,model=model,metric="monotone_bands_feasible",estimate=int(feasible)))
        if feasible:
            left = max((p[0] for p,l in zip(points,lowers) if l > 0),default=0.)
            right = min((p[0] for p,u in zip(points,uppers) if u < 0),default=math.inf)
            regions[model] = (left,right)
        else:
            regions[model] = (NAN,NAN)
    return out, regions, tuple(2*x for x in baseline)


def fit_rows(r, cells, grids, regions, baseline_band):
    settings = {k:c.avg for k,c in cells.items()}
    main, fits = evaluate(settings, grids)
    trials = {}
    for key,cell in cells.items():
        trials[key] = [evaluate({**settings,key:value}, grids) for value in cell.leaves()]
    out = []
    for (model,name),v in main.items():
        variances = []
        missing = changed = 0
        relevant = MODELS if model == "joint" else (model,)
        for group in trials.values():
            estimates = [obs[model,name] for obs,_ in group]
            missing += sum(not math.isfinite(y) for y in estimates)
            variances.append(jackknife_variance(estimates))
            changed += sum(any(fit[m].bracket != fits[m].bracket for m in relevant) for _,fit in group)
        se = math.sqrt(math.fsum(variances))
        meta = dict(R=r,model=model,metric=name,estimate=v,se=se,missing_deletions=missing,
                    changed_brackets=changed)
        if model != "joint":
            fit = fits[model]
            meta.update(grid_left=fit.left,grid_right=fit.right,raw_downcrossings=fit.downcrossings)
            if name in ("t_star","delta_star"):
                meta["lo"],meta["hi"] = regions[model]
            elif name.endswith("_chi_box"):
                l,u = regions[model]
                meta["lo"],meta["hi"] = l*baseline_band[0],u*baseline_band[1]
        elif name == "delta_star_over_t_star":
            tlo,thi = regions["bilayer"]
            dlo,dhi = regions["cool"]
            if all(not math.isnan(y) for y in (tlo,thi,dlo,dhi)):
                meta["lo"],meta["hi"] = ratio(dlo,thi), (dhi/tlo if tlo else math.inf)
        out.append(meta)
    return out


CUBE_EDGES = tuple((i, i ^ axis) for i in range(8) for axis in (1,2,4) if not i & axis)
CUBE_FIELDS = ("cross", "auto", "diff", "chi4", "align", "source_chi", "mismatch_fraction")


@lru_cache(maxsize=2)
def cube_pair_counts(bilayer):
    """Integer coefficients of the two-layer spin sum, grouped by both energies and distance."""
    states = []
    for bits in range(256):
        spins = tuple(1 if bits & (1 << i) else -1 for i in range(8))
        energy = sum(spins[i]*spins[j] for i,j in CUBE_EDGES)
        states.append((bits, sum(spins), spins[0], energy))
    classes = defaultdict(lambda: [0]*8)
    for left,a,origin_a,ea in states:
        for right,b,origin_b,eb in states if bilayer else (states[left],):
            mismatch = (left ^ right).bit_count()
            total = classes[mismatch,ea+eb]
            nums = (1, a*b, a*a+b*b, (a-b)**2, a**4+b**4, 8-2*mismatch,
                    origin_a*b+origin_b*a, mismatch)
            for j,value in enumerate(nums):
                total[j] += value
    return dict(classes)


@lru_cache(maxsize=2048)
def cube_piece(mask, coupling):
    """Z, <M²>, <M⁴>, and <spin_0 M> on the pure induced subgraph."""
    size = mask.bit_count()
    edges = [(1<<i,1<<j) for i,j in CUBE_EDGES if mask & (1<<i) and mask & (1<<j)]
    terms = []
    plus = mask
    while True:
        # Generate all and only assignments on this domain.
        m = 2*plus.bit_count()-size
        energy = sum(1 if bool(plus & i) == bool(plus & j) else -1 for i,j in edges)
        at_origin = (1 if plus & 1 else -1)*m if mask & 1 else 0
        terms.append((math.exp(coupling*energy), m*m, m**4, at_origin))
        if plus == 0:
            break
        plus = (plus-1) & mask
    partition = math.fsum(row[0] for row in terms)
    return (partition, *(math.fsum(row[0]*row[j] for row in terms)/partition for j in range(1,4)))


def cube_by_domains(coupling, gamma, bilayer):
    """Disintegrate over the mismatch mask D and two independent ordinary Ising pieces."""
    terms = []
    for mask in range(256) if bilayer else (0,):
        d = mask.bit_count()
        zd, d2, d4, origin_d = cube_piece(mask,coupling)
        za, a2, a4, origin_a = cube_piece(255 ^ mask,coupling)
        weight = gamma**d*zd*za
        # The two layer magnetizations are A+D and A-D. Every pure piece has
        # zero odd moments. The anchor lies in exactly one of the two pieces.
        terms.append((weight, (a2-d2)/8, (a2+d2)/8, d2/4, (a4+6*a2*d2+d4)/64,
                      1-d/4, origin_a-origin_d, d/8))
    partition = math.fsum(row[0] for row in terms)
    avg = {k: math.fsum(row[0]*row[j] for row in terms)/partition for j,k in enumerate(CUBE_FIELDS,1)}
    return {"partition":partition, **avg}


def exact_cube(model, x, beta=.221654626):
    """Exact free 2×2×2 spin sum and independent mismatch-domain reconstruction.

    Nominal observables are top-level numeric keys. The matching domain sums
    use the prefix 'domain_'. The partition uses gamma**|D| with the common
    vertical factor removed. 'vertical_connection' uses the FK spin identity.
    The mismatch susceptibility is undefined for the exactly joined layers.
    """
    if model not in ("base", *MODELS) or math.isnan(x) or x < 0:
        raise ValueError("Use model base, cool or bilayer and a nonnegative x")
    if model == "base" and x != 0 or model == "cool" and not math.isfinite(x):
        raise ValueError("The base argument must be zero and the cooling offset finite")
    bilayer = model == "bilayer"
    coupling, gamma = (beta-x if model == "cool" else beta), (math.tanh(x) if bilayer else 0.)
    terms = [(gamma**d*math.exp(coupling*energy/2), coeff)
             for (d,energy),coeff in cube_pair_counts(bilayer).items()]
    partition = math.fsum(w*v[0] for w,v in terms)
    factors = (8,16,16,128,8,2,8)
    direct = {k: math.fsum(w*v[j] for w,v in terms)/(scale*partition)
              for j,(k,scale) in enumerate(zip(CUBE_FIELDS,factors),1)}
    direct["partition"] = partition
    domains = cube_by_domains(coupling,gamma,bilayer)
    for values in (direct,domains):
        values.update(spin_cross=values["cross"], spin4=values["chi4"],
                      vertical_connection=values["align"], spin_diff=values["diff"],
                      mismatch_susceptibility=ratio(values["diff"],2*values["mismatch_fraction"]))
    gap = max(abs(direct[k]-domains[k]) for k in CUBE_FIELDS)
    return {**direct, **{"domain_"+k:v for k,v in domains.items()},
            "domain_max_abs_gap":gap, "domain_relative_partition_gap":domains["partition"]/partition-1}


def summarize(raw, output=None, confidence=.95):
    """Return long-form rows, optionally writing a CSV; no production is run."""
    if not 0 < confidence < 1:
        raise ValueError("Confidence must lie strictly between zero and one")
    cells_by_r = defaultdict(dict)
    for (r,model,x),group in read_groups(raw).items():
        cells_by_r[r][model,x] = Cell(group)
    contrasts = sum(len(cells) for cells in cells_by_r.values())
    tail = (1-confidence)/(2*contrasts)
    rows = []
    for r,cells in sorted(cells_by_r.items()):
        if BASE not in cells:
            raise ValueError(f"No common critical baseline at R={r}")
        grids = {m:sorted(x for model,x in cells if model == m) for m in MODELS}
        for (model,x),cell in sorted(cells.items()):
            rows.extend(local_rows(r,model,x,cell))
        grid, regions, base_band = grid_rows(r,cells,grids,tail)
        rows.extend(grid)
        rows.extend(fit_rows(r,cells,grids,regions,base_band))
    if output is not None:
        output = Path(output)
        opener = gzip.open if output.suffix == ".gz" else open
        with tempfile.NamedTemporaryFile(dir=output.parent,delete=False) as tmp:
            name = tmp.name
        try:
            with opener(name,"wt",newline="") as f:
                writer = csv.DictWriter(f,fieldnames=FIELDS,lineterminator="\n")
                writer.writeheader()
                for row in rows:
                    writer.writerow({k:("" if isinstance(v,float) and math.isnan(v) else v) for k,v in row.items()})
            os.chmod(name,0o644)
            os.replace(name,output)
        finally:
            Path(name).unlink(missing_ok=True)
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw",type=Path,default=OUT/(PREFIX+".csv.gz"))
    parser.add_argument("--output",type=Path,default=OUT/(PREFIX+".summary.csv"))
    parser.add_argument("--confidence",type=float,default=.95)
    parser.add_argument("--cube",nargs=2,metavar=("MODEL","X"),help="Print the exact free cube without reading production")
    args = parser.parse_args()
    if args.cube:
        exact = exact_cube(args.cube[0],float(args.cube[1]))
        print("metric,spin_sum,domain_sum")
        for key,value in exact.items():
            if "domain_"+key in exact:
                print(f"{key},{value:.15g},{exact['domain_'+key]:.15g}")
    else:
        summarize(args.raw,args.output,args.confidence)
