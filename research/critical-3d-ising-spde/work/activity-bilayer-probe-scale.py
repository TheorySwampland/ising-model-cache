"""Compare finite-box half times, inner susceptibilities and local cooling matches.

R denotes the half-time source box; H denotes the host used to measure the
central radius-R window. For a pair R < R_to, differences are large minus
small, ratios large over small, and slopes use the physical sides 2R+1.
Cooling interpolation uses the first downward adjacent raw bracket, including
an exact match to the zero-cooling endpoint. It never extrapolates.

One deletion changes every observable on that independent replicate. Thus the
maximal host's inner windows stay paired, and both targets at a fixed time
share their bilayer sample and the same ordinary-temperature response.
"""

import argparse
import csv
from collections import defaultdict
from dataclasses import dataclass
import gzip
from itertools import combinations
import math
import os
from pathlib import Path
import runpy
from statistics import stdev
import tempfile


HERE = Path(__file__).resolve().parent
MAIN = runpy.run_path(str(HERE / "activity-bilayer-probe-summary.py"))
Cell = MAIN["Cell"]
Fit = MAIN["Fit"]
half_fit = MAIN["half_fit"]
jackknife_variance = MAIN["jackknife_variance"]
read_groups = MAIN["read_groups"]
OUT = HERE.parent / "output"
NAN = math.nan
FIELDS = ("R", "L", "R_to", "L_to", "H", "t", "metric", "estimate", "se", "z", "status",
          "grid_a_left", "grid_a_right", "grid_a_downcrossings", "grid_b_left", "grid_b_right",
          "grid_b_downcrossings", "changed_brackets", "missing_deletions", "deletions",
          "even_chains", "odd_chains")
BOUNDARY_FIELDS = (*FIELDS, "lo", "hi", "family_confidence", "alpha_time", "alpha_chi",
                   "time_contrasts", "chi_endpoints", "band_method", "band_status")


@dataclass(frozen=True)
class Estimate:
    value: float
    cells: frozenset
    fits: tuple = ()


def combine(operation, *estimates):
    return Estimate(operation(*(e.value for e in estimates)),
                    frozenset().union(*(e.cells for e in estimates)),
                    tuple(f for e in estimates for f in e.fits))


def quotient(a, b):
    return a/b if b else NAN


def product(a, b):
    return a*b


def difference(a, b):
    return a-b


def curve_match(points, target, cells):
    if points[0][1] == target:
        fit = Fit(0., 0., 0., 0., 1)
    else:
        fit = half_fit(points, target)
    return Estimate(fit.linear, cells, (fit,))


def size_pairs(radii):
    radii = sorted(radii)
    pairs = set(zip(radii,radii[1:]))
    if len(radii) > 1:
        pairs.add((radii[0],radii[-1]))
    if 16 in radii and 32 in radii:
        pairs.add((16,32))
    return sorted(pairs)


class Design:
    def __init__(self, cells):
        self.base = {r:(r,"base",0.) for r,model,_ in cells if model == "base" and r > 0}
        self.bilayer = {r:sorted(k for k in cells if k[:2] == (r,"bilayer")) for r in self.base}
        self.cool = {r:sorted(k for k in cells if k[:2] == (r,"cool")) for r in self.base}
        self.sources = sorted(r for r in self.base if self.bilayer[r])
        if not self.sources:
            raise ValueError("No positive-radius box has both the critical baseline and a bilayer grid")
        self.windows = {}
        for r in self.sources:
            for h,host in self.base.items():
                field = f"inner{r}"
                if h >= r and field in cells[host].avg:
                    self.windows[r,h] = field
        self.pairs = size_pairs(self.sources)
        self.common_host = {}
        for r1,r2 in self.pairs:
            hosts = [h for h in self.base if (r1,h) in self.windows and (r2,h) in self.windows]
            if hosts:
                self.common_host[r1,r2] = max(hosts)

    def half_time(self,r,settings):
        base = self.base[r]
        chi = settings[base]["cross"]
        points = [(0.,chi), *((k[2],settings[k]["cross"]) for k in self.bilayer[r])]
        return curve_match(points,chi/2,frozenset((base,*self.bilayer[r])))

    def evaluate(self, settings):
        def measured(cell, field):
            return Estimate(settings[cell].get(field,NAN),frozenset({cell}))

        out, chi, half, box_prod, inner_prod = {}, {}, {}, {}, {}
        for r in self.sources:
            base = self.base[r]
            chi[r] = measured(base,"cross")
            chi0 = chi[r].value
            half[r] = self.half_time(r,settings)
            box_prod[r] = combine(product,half[r],chi[r])
            for h,host in self.base.items():
                field = self.windows.get((r,h))
                if field is None:
                    continue
                inner = measured(host,field)
                inner_prod[r,h] = combine(product,half[r],inner)
                for name,est in (("chi_inner",inner),("t_star_chi_inner",inner_prod[r,h]),
                                 ("chi_inner_over_chi_box",combine(quotient,inner,chi[r]))):
                    out[r,None,h,None,name] = est
                if h != r:
                    out[r,None,h,None,"chi_inner_over_host_chi_box"] = combine(
                        quotient,inner,measured(host,"cross"))

            cooling = [(0.,chi0), *((k[2],settings[k]["cross"]) for k in self.cool[r])]
            cool_cells = frozenset((base,*self.cool[r]))
            for k in self.bilayer[r]:
                t = k[2]
                targets = []
                for field in ("cross","auto"):
                    fit = curve_match(cooling,settings[k].get(field,NAN),cool_cells | {k})
                    per_t = Estimate(fit.value/t,fit.cells,fit.fits)
                    targets.append(per_t)
                    out[r,None,None,t,f"delta_{field}_over_t"] = per_t
                out[r,None,None,t,"delta_cross_minus_auto_over_t"] = combine(difference,*targets)

        for r1,r2 in self.pairs:
            side_log = math.log((2*r2+1)/(2*r1+1))

            def slope(high, low):
                return math.log(high/low)/side_log if high > 0 and low > 0 else NAN

            for name,data in (("t_star",half),("chi_box",chi)):
                out[r1,r2,None,None,name+"_log_slope"] = combine(slope,data[r2],data[r1])
            products = [("t_star_chi_box",None,box_prod[r1],box_prod[r2])]
            h = self.common_host.get((r1,r2))
            if h is not None:
                products.append(("t_star_chi_inner",h,inner_prod[r1,h],inner_prod[r2,h]))
            for label,host,low,high in products:
                for suffix,op in (("ratio",quotient),("difference",difference),("log_slope",slope)):
                    # Bracket A is the higher R and bracket B is the lower R.
                    out[r1,r2,host,None,label+"_"+suffix] = combine(op,high,low)
        return out


def make_row(key, est, se, missing, changed, deletions):
    r,r2,h,t,metric = key
    if not math.isfinite(est.value):
        status = "unbracketed" if any(f.bracket is None for f in est.fits) else "undefined"
    elif missing:
        status = "undefined_leaveout"
    elif changed:
        status = "changed_bracket"
    else:
        status = "ok"
    row = dict(R=r,L=2*r+1,R_to=r2,L_to=2*r2+1 if r2 is not None else None,H=h,t=t,metric=metric,
               estimate=est.value,se=se,status=status,changed_brackets=changed,
               missing_deletions=missing,deletions=deletions)
    for prefix,f in zip(("grid_a","grid_b"),est.fits):
        row[prefix+"_left"],row[prefix+"_right"] = f.left,f.right
        row[prefix+"_downcrossings"] = f.downcrossings
    return row


def independent_baseline(r, groups):
    # Use integer identifiers rather than file order to prespecify the split.
    parts = [{k:v for k,v in groups.items() if int(k)%2 == parity} for parity in (0,1)]
    row = dict(R=r,L=2*r+1,metric="baseline_even_over_odd",even_chains=len(parts[0]),
               odd_chains=len(parts[1]))
    if min(len(p) for p in parts) < 2:
        return {**row,"status":"insufficient_split"}
    even,odd = (Cell(p) for p in parts)
    a,b = even.avg["cross"],odd.avg["cross"]
    value = quotient(a,b)
    var_even = jackknife_variance([quotient(s["cross"],b) for s in even.leaves()])
    var_odd = jackknife_variance([quotient(a,s["cross"]) for s in odd.leaves()])
    se = math.sqrt(var_even+var_odd)
    return {**row,"estimate":value,"se":se,"z":quotient(value-1,se),"status":"ok",
            "deletions":even.n+odd.n,"missing_deletions":0,"changed_brackets":0}


def save(rows, filename, fields=FIELDS):
    out = Path(filename)
    opener = gzip.open if out.suffix == ".gz" else open
    with tempfile.NamedTemporaryFile(dir=out.parent,delete=False) as f:
        dest = f.name
    try:
        with opener(dest,"wt",newline="") as f:
            writer = csv.DictWriter(f,fieldnames=fields,lineterminator="\n")
            writer.writeheader()
            for row in rows:
                writer.writerow({k:("" if isinstance(v,float) and math.isnan(v) else v) for k,v in row.items()})
        os.chmod(dest,0o644)
        os.replace(dest,out)
    finally:
        Path(dest).unlink(missing_ok=True)


def deleted_rows(cells, evaluate):
    means = {k:c.avg for k,c in cells.items()}
    full = evaluate(means)
    uses = defaultdict(list)
    for key,est in full.items():
        for cell in est.cells:
            uses[cell].append(key)
    sums = {k:0. for k in full}
    changed,missing,total = defaultdict(int),defaultdict(int),defaultdict(int)
    for cell,keys in uses.items():
        trials = [evaluate({**means,cell:s}) for s in cells[cell].leaves()]
        for k in keys:
            values = [trial[k].value for trial in trials]
            sums[k] += jackknife_variance(values)
            total[k] += len(values)
            missing[k] += sum(not math.isfinite(v) for v in values)
            nominal = tuple(f.bracket for f in full[k].fits)
            changed[k] += sum(tuple(f.bracket for f in trial[k].fits) != nominal for trial in trials)
    return [make_row(k,v,math.sqrt(sums[k]),missing[k],changed[k],total[k]) for k,v in full.items()]


def summarize(raw, output=None):
    """Return rows of matched estimates at fixed times and across source/host boxes."""
    raw_groups = read_groups(raw)
    cells = {k:Cell(g) for k,g in raw_groups.items() if k[0] > 0}
    design = Design(cells)
    rows = deleted_rows(cells,design.evaluate)
    rows.extend(independent_baseline(r,raw_groups[cell]) for r,cell in sorted(design.base.items()))
    if output is not None:
        save(rows,output)
    return rows


def read_wired(raw):
    raw = Path(raw)
    groups = defaultdict(lambda:defaultdict(list))
    opener = gzip.open if raw.suffix == ".gz" else open
    with opener(raw,"rt",newline="") as f:
        reader = csv.DictReader(f)
        needed = {"R","model","x","rep","block","steps","cross"}
        if not needed <= set(reader.fieldnames or ()):
            raise ValueError("Incomplete wired block header")
        inner = [k for k in reader.fieldnames if k.startswith("inner") and k[5:].isdigit()]
        for row in reader:
            h = int(row["R"])
            if row["model"] != "wired" or float(row["x"]) != 0 or h <= 0:
                raise ValueError("Expected a critical wired single-layer host")
            n,steps = int(row["block"]),int(row["steps"])
            if n < 0 or steps <= 0:
                raise ValueError("Invalid retained wired block")
            fields = ["cross",*(k for k in inner if int(k[5:]) <= h and row[k].strip())]
            vals = {k:float(row[k]) for k in fields}
            if not all(map(math.isfinite,vals.values())):
                raise ValueError("Nonfinite wired moment")
            depth = float(row["depth"]) if row.get("depth","").strip() else None
            groups[h,"wired",0.][row["rep"]].append((n,steps,vals,row.get("start") or "unknown",depth))
    if not groups:
        raise ValueError("No wired replicates")
    return {k:Cell(g) for k,g in groups.items()}


class BoundaryDesign:
    def __init__(self, ordinary, wired):
        self.primary = Design(ordinary)
        self.radii = {}
        for h,_,_ in wired:
            if h not in self.primary.base:
                raise ValueError(f"No free host paired to the wired host at H={h}")
            radii = [r for r in self.primary.sources if (r,h) in self.primary.windows]
            missing = [r for r in self.primary.sources if r <= h and
                       (r not in radii or f"inner{r}" not in wired[h,"wired",0.].avg)]
            if missing:
                raise ValueError(f"Missing matching free/wired windows at H={h} for R={missing}")
            if not radii:
                raise ValueError(f"No half-time sources fit the host at H={h}")
            self.radii[h] = radii

    def evaluate(self,settings):
        out = {}
        for h,radii in self.radii.items():
            free,wire = (h,"base",0.),(h,"wired",0.)
            products = {}
            for r in radii:
                field = f"inner{r}"
                low = Estimate(settings[free][field],frozenset({free}))
                high = Estimate(settings[wire][field],frozenset({wire}))
                source = self.primary.base[r]
                chi_box = Estimate(settings[source]["cross"],frozenset({source}))
                t = self.primary.half_time(r,settings)
                tlo,thi = combine(product,t,low),combine(product,t,high)
                products[r] = (tlo,thi)
                for name,reading in (("chi_free",low),("chi_wired",high),("t_star",t),
                                     ("B0_target_lower",combine(quotient,chi_box,high)),
                                     ("B0_target_upper",combine(quotient,chi_box,low)),
                                     ("t_star_chi_free",tlo),("t_star_chi_wired",thi),
                                     ("chi_wired_over_free",combine(quotient,high,low)),
                                     ("chi_wired_minus_free",combine(difference,high,low))):
                    out[r,None,h,None,name] = reading
            for r1,r2 in combinations(sorted(radii),2):
                small_free,small_wired = products[r1]
                large_free,large_wired = products[r2]
                for name,op in (("ratio",quotient),("difference",difference)):
                    low = combine(op,large_free,small_wired)
                    high = combine(op,large_wired,small_free)
                    label = "t_chi_"+name
                    out[r1,r2,h,None,label+"_lower_bound"] = low
                    out[r1,r2,h,None,label+"_upper_bound"] = high
                    # Its SE uses both inner windows within each boundary ensemble.
                    out[r1,r2,h,None,label+"_bound_width"] = combine(difference,high,low)
        return out


def bound_status(bounds):
    low,high = bounds
    if math.isnan(low) or math.isnan(high):
        return "infeasible_inputs"
    if low > high:
        return "incompatible_endpoints"
    if not math.isfinite(low) or not math.isfinite(high):
        return "open_endpoint"
    return "ok"


def boundary(raw, wired_raw, output=None, confidence=.95):
    """Bound infinite-free chi and t*chi using matching free and wired host windows.

    Half the error budget is spent on the original ordinary grid (both curves
    and the common baselines, two-sided). The other half pays once for each
    lower free and upper wired window endpoint (one-sided Student/Bonferroni).
    Population-product intervals use the un-interpolated monotone time bracket
    and both physical susceptibility bounds. Coverage is approximate at the
    chain Student step. Each radius and comparison belongs to the same family.
    """
    if not 0 < confidence < 1:
        raise ValueError("Confidence must lie strictly between zero and one")
    ordinary = {k:Cell(g) for k,g in read_groups(raw).items() if k[0] > 0}
    wired = read_wired(wired_raw)
    design = BoundaryDesign(ordinary,wired)
    cells = {**ordinary,**wired}
    rows = deleted_rows(cells,design.evaluate)
    point = {(row["R"],row["R_to"],row["H"],row["metric"]):row for row in rows}
    alpha = (1-confidence)/2
    time_count = len(ordinary)
    endpoints = 2*sum(len(rr) for rr in design.radii.values())
    family = dict(family_confidence=confidence,alpha_time=alpha,alpha_chi=alpha,
                  time_contrasts=time_count,chi_endpoints=endpoints,
                  band_method="Bonferroni-Student approximation")
    times, base_bands = {}, {}
    for r in sorted({r for rr in design.radii.values() for r in rr}):
        sample = {(m,x):c for (radius,m,x),c in ordinary.items() if radius == r}
        grids = {m:sorted(x for mode,x in sample if mode == m) for m in ("bilayer","cool")}
        _,regions,base_bands[r] = MAIN["grid_rows"](r,sample,grids,alpha/(2*time_count))
        times[r] = regions["bilayer"]

    def interval_row(r,r2,h,name,bounds):
        return dict(R=r,L=2*r+1,R_to=r2,L_to=2*r2+1 if r2 is not None else None,H=h,
                    metric=name,lo=bounds[0],hi=bounds[1],band_status=bound_status(bounds),**family)

    for h,radii in design.radii.items():
        products = {}
        for r in radii:
            field = f"inner{r}"
            directional = []
            for mode,sign in (("base",-1),("wired",1)):
                cell = cells[h,mode,0.]
                se = stdev(c.values[field] for c in cell.chains)/math.sqrt(cell.n)
                critical = MAIN["student_critical"](cell.n-1,alpha/endpoints)
                directional.append(cell.avg[field]+sign*critical*se)
            # The diagonal contributes one, and each correlation in a window
            # is at most one, also after averaging translated anchors.
            chi = max(1.,directional[0]),min((2*r+1)**3,directional[1])
            t = times[r]
            bounds = (t[0]*chi[0],t[1]*chi[1]) if bound_status(chi) == "ok" else (NAN,NAN)
            # The source-box susceptibility already has a two-sided baseline
            # band in the time-grid family. No new comparisons are required.
            box_low,box_high = base_bands[r]
            b0 = (box_low/chi[1],box_high/chi[0]) if bound_status(chi) == "ok" else (NAN,NAN)
            products[r] = bounds
            for name,side,value in (("chi_free","lo",chi[0]),("chi_wired","hi",chi[1]),
                                    ("B0_target_lower","lo",b0[0]),("B0_target_upper","hi",b0[1]),
                                    ("t_star_chi_free","lo",bounds[0]),("t_star_chi_wired","hi",bounds[1])):
                point[r,None,h,name].update({side:value},**family)
            point[r,None,h,"t_star"].update(lo=t[0],hi=t[1],band_status=bound_status(t),**family)
            rows.append(interval_row(r,None,h,"infinite_chi_interval",chi))
            rows.append(interval_row(r,None,h,"t_star_infinite_chi_interval",bounds))
        for r1,r2 in combinations(sorted(radii),2):
            al,au = products[r1]
            bl,bu = products[r2]
            if any(math.isnan(x) for x in (al,au,bl,bu)):
                ratio_bounds = diff_bounds = (NAN,NAN)
            else:
                ratio_bounds = quotient(bl,au), bu/al if al else math.inf
                diff_bounds = bl-au,bu-al
            for name,bounds in (("ratio",ratio_bounds),("difference",diff_bounds)):
                label = "t_chi_"+name
                point[r1,r2,h,label+"_lower_bound"].update(lo=bounds[0],**family)
                point[r1,r2,h,label+"_upper_bound"].update(hi=bounds[1],**family)
                rows.append(interval_row(r1,r2,h,"infinite_"+label+"_interval",bounds))
    if output is not None:
        save(rows,output,BOUNDARY_FIELDS)
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw",type=Path,default=OUT/"activity-bilayer-probe.csv.gz")
    parser.add_argument("--output",type=Path)
    parser.add_argument("--wired-raw",type=Path,help="Use the boundary enclosure mode with a separate wired archive")
    parser.add_argument("--confidence",type=float,default=.95,help="Family confidence for boundary enclosure mode")
    args = parser.parse_args()
    if args.wired_raw:
        boundary(args.raw,args.wired_raw,args.output or OUT/"activity-bilayer-probe.boundary.csv",args.confidence)
    else:
        summarize(args.raw,args.output or OUT/"activity-bilayer-probe.scale.csv")
