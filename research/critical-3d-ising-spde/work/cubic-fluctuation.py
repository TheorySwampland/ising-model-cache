"""Read archived FK raw moments and estimate white-field projections of the thermal third cumulant."""

import argparse
import csv
import gzip
import math
import runpy
from collections import defaultdict
from dataclasses import dataclass
from itertools import combinations, product
from pathlib import Path
from statistics import fmean, variance


HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
BASE = runpy.run_path(str(HERE / "lobe-cumulant.py"))
Y, L, R, YY, YL, YR, LR, YYL, YYR, YLR = range(10)
CORNERS = tuple(product(range(2), repeat=2))
CHAINS = tuple(range(4))
BLOCKS = BASE["BLOCKS"]
Z95 = 1.959963984540054


@dataclass(frozen=True)
class Archive:
    radius: int
    wall: int
    rectangles: int
    start: int
    burn: int
    stem: str

    @property
    def label(self):
        return f"R{self.radius}_H{self.wall}"

    @property
    def path(self):
        return OUT / f"{self.stem}-production-{self.radius}.csv.gz"


PRIMARY = (Archive(12, 12, 48, 0, 256, "lobe-cumulant"),
           Archive(20, 20, 96, 0, 384, "lobe-cumulant"))
VOLUME = (Archive(20, 28, 32, 10000, 512, "lobe-volume"),
          Archive(28, 28, 40, 10000, 512, "lobe-volume"))


def third(m, key, first, second):
    """kappa(Y,Y,leg), with products of distinct-chain raw averages."""
    q = BASE["tensor"]
    return (q(m, key) - q(m, YY, first) - 2 * q(m, second, Y)
            + 2 * q(m, Y, Y, first))


def three_chain_y(m, ids):
    """Symmetric three-chain kappa(Y), for the signed-start diagnostic only."""
    return (fmean(m[i][YYL] + m[i][YYR] for i in ids)
            - 3 * fmean(m[i][YY] * m[j][Y] for i in ids for j in ids if i != j)
            + 2 * math.prod(m[i][Y] for i in ids))


def cell(chains, block_slice):
    selected = [chains[i][block_slice] for i in CHAINS]
    m = [BASE["normal"](values) for values in selected]
    ul, ur = selected[0][0][:2]
    kl, kr = third(m, YYL, L, YL), third(m, YYR, R, YR)
    q = BASE["tensor"]
    klr = (q(m, YLR) - q(m, YL, R) - q(m, YR, L) - q(m, LR, Y)
           + 2 * q(m, Y, L, R))
    k = kl + kr
    triples = list(combinations(CHAINS, 3))
    start_difference = sum((1 if sum(i % 2 == 0 for i in ids) == 2 else -1)
                           * three_chain_y(m, ids) for ids in triples) / 2
    return dict(ul=ul, ur=ur, k=k, kl=kl, kr=kr, k1=kl-kr, k2=k-4*klr,
                theta=BASE["cumul"](m), var_y=q(m,YY)-q(m,Y,Y), start=start_difference)


def rectangle(cells):
    def average(fun):
        return fmean(fun(c) for c in cells.values())

    def projected(which, moment):
        # Pair along a single varying lobe; the other lobe is held fixed.
        if which == "ul":
            pairs = ((cells[0, j], cells[1, j]) for j in range(2))
        else:
            pairs = ((cells[i, 0], cells[i, 1]) for i in range(2))
        return fmean((left[which]-right[which]) * (left[moment]-right[moment]) / 2
                     for left, right in pairs)

    a = average(lambda c: (c["ul"] + c["ur"]) * c["k"])
    bv = average(lambda c: (c["ul"] - c["ur"]) * c["k1"])
    bu = average(lambda c: (c["ul"] + c["ur"]) * c["k2"])
    b = (bv + bu) / 2
    theta = average(lambda c: c["theta"])
    cross = (projected("ur", "kl") + projected("ul", "kr")) / 2
    a_variance = average(lambda c: ((c["ul"]+c["ur"])**2-1) * (c["var_y"]-.5))
    b_variance = average(lambda c: ((c["ul"]-c["ur"])**2-1) * (c["var_y"]-.5))
    k00, k01, k10, k11 = (cells[ik]["k"] for ik in CORNERS)
    half_projection = (k00 * k01 + k10 * k11 + k00 * k10 + k01 * k11) / 2
    record = dict(a=a, b=b, b_v=bv, b_u=bu, b_v_minus_b_u=bv-bu,
                a_lobe_difference=projected("ul", "k") + projected("ur", "k"),
                theta=theta, theta_cross=cross, theta_cross_minus_direct=cross-theta,
                b_minus_fourth_check=b-(a-4*theta),
                a_variance_score=a_variance, a_minus_variance_score=a-a_variance,
                b_variance_score=b_variance, b_minus_variance_score=b-b_variance,
                third_hermite=average(lambda c: (c["ul"]+c["ur"]) *
                                      ((c["ul"]+c["ur"])**2-3) * c["k"] / math.sqrt(6)),
                mixed_hermite=average(lambda c: (c["ul"]+c["ur"]) *
                                      ((c["ul"]-c["ur"])**2-1) * c["k"] / math.sqrt(2)),
                additive_floor=half_projection,
                start_third=average(lambda c: c["start"]),
                start_a=average(lambda c: (c["ul"] + c["ur"]) * c["start"]))
    record["interaction_hermite"] = (math.sqrt(3)*record["third_hermite"] - record["mixed_hermite"])/2
    return record


def read_archive(spec):
    raw = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(list))))
    ess = 1.
    with gzip.open(spec.path, "rt", newline="") as stream:
        for row in csv.DictReader(stream):
            v, j, l, r, c, block = (int(row[key]) for key in
                                     ("variant", "rect", "left", "right", "chain", "block"))
            if (int(row["radius"]) != spec.radius or int(row.get("H", spec.radius)) != spec.wall
                    or row["stage"] != "production" or int(row["burn"]) != spec.burn
                    or int(row["draws"]) != 512):
                raise ValueError(f"unexpected geometry or sampling metadata: {spec.path}")
            offset = spec.radius * 1000000 + 100000 + 4*j
            if (int(row["left_seed"]) != BASE["FIELD_SEED"] + offset+l
                    or int(row["right_seed"]) != BASE["FIELD_SEED"] + offset+2+r
                    or int(row["chain_seed_base"]) != BASE["HEAT_SEED"] + 8*(offset+2*l+r)):
                raise ValueError("field or thermal seed mismatch")
            chain = raw[v][j][l, r][c]
            if block != (len(chain) if v == 0 else -1):
                raise ValueError("unexpected block index")
            datum = tuple(float(row[name]) for name in ("U_left", "U_right", "w", "w2", *BASE["NAMES"]))
            if not all(map(math.isfinite, datum)) or min(datum[2:4]) <= 0:
                raise ValueError("nonfinite moment or invalid importance weight")
            if v == 0 and datum[2:4] != (1., 1.):
                raise ValueError("nominal run should have unit weights")
            if (abs(datum[4+Y]-datum[4+L]-datum[4+R]) > 1e-10 or
                    abs(datum[4+YY]-datum[4+YL]-datum[4+YR]) > 1e-10):
                raise ValueError("stored lobe moments do not add to the full magnetization")
            chain.append(datum)
            ess = min(ess, datum[2]**2 / datum[3])
    rects = set(range(spec.start, spec.start+spec.rectangles))
    if set(raw) != set(range(13)) or any(set(rr) != rects for rr in raw.values()):
        raise ValueError(f"incomplete production archive: {spec.path}")
    by_variant = []
    halves = [[], []]
    for v, rr in sorted(raw.items()):
        values = []
        for j, corners in sorted(rr.items()):
            if set(corners) != set(CORNERS) or any(set(ch) != set(CHAINS) or
                    any(len(blocks) != (BLOCKS if v == 0 else 1) for blocks in ch.values())
                    for ch in corners.values()):
                raise ValueError(f"incomplete rectangle {j}, variant {v}")
            tasks = [(slice(None), values)]
            if v == 0:
                tasks.extend([(slice(0, BLOCKS//2), halves[0]),
                              (slice(BLOCKS//2, None), halves[1])])
            for window, target in tasks:
                cells = {key: cell(ch, window) for key, ch in corners.items()}
                if any(cells[i,0]["ul"] != cells[i,1]["ul"] or
                       cells[0,i]["ur"] != cells[1,i]["ur"] for i in range(2)):
                    raise ValueError("inconsistent shared coordinates")
                target.append(rectangle(cells))
        by_variant.append(values)
    return by_variant, halves, ess


def estimates(records):
    series = {name: [r[name] for r in records] for name in records[0]}
    out = {name: fmean(x) for name, x in series.items()}
    def independent_square(name):
        x = series[name]
        return out[name]**2 - variance(x)/len(x)
    a2, b2 = independent_square("a"), independent_square("b")
    out["scalar_floor"] = a2
    out["bracket_floor"] = a2 + b2
    out["variance_floor"] = (a2 + b2)/2
    out["cross_lobe_bracket_floor"] = 8 * independent_square("theta_cross")
    out["tensor_floor"] = a2 + 6*b2
    out["scalar_three_scores_floor"] = a2 + independent_square("third_hermite") + independent_square("mixed_hermite")
    out["interaction_floor"] = independent_square("interaction_hermite")
    out["additive_plus_interaction_floor"] = out["additive_floor"] + out["interaction_floor"]
    out["extra_than_linear"] = out["additive_floor"] - a2
    return out


def jack_se(values):
    mean = fmean(values)
    return math.sqrt((len(values)-1)/len(values)*sum((x-mean)**2 for x in values))


@dataclass
class Report:
    name: str
    count: int
    central: dict
    prod: dict
    calibration: list
    halves: dict
    half_se: dict
    ess: float


def summarize(spec):
    variants, halves, ess = read_archive(spec)
    nominal = variants[0]
    central = estimates(nominal)
    jack = [estimates(nominal[:i]+nominal[i+1:]) for i in range(len(nominal))]
    prod = {k: jack_se([x[k] for x in jack]) for k in central}
    # The half-window contrast is itself evaluated with the same outer rectangle pairing.
    def delta(early, late):
        first, last = estimates(early), estimates(late)
        return {k: last[k]-first[k] for k in central}
    differences = delta(*halves)
    half_jack = [delta(*(half[:i]+half[i+1:] for half in halves)) for i in range(len(nominal))]
    half_se = {k: jack_se([x[k] for x in half_jack]) for k in central}
    return Report(spec.label, len(nominal), central, prod, [estimates(v) for v in variants[1:]],
                  differences, half_se, ess)


FIELDS = ("sample", "metric", "rectangles", "estimate", "production_se", "calibration_se", "total_se",
          "normal95_low", "normal95_high", "late_minus_early", "late_minus_early_se", "min_calibration_ess")


def rows(report):
    for metric, est in report.central.items():
        p = report.prod[metric]
        c = jack_se([v[metric] for v in report.calibration])
        total = math.hypot(p, c)
        yield (report.name, metric, report.count, est, p, c, total, est-Z95*total, est+Z95*total,
               report.halves[metric], report.half_se[metric], report.ess)


def difference(a, b, common_calibration):
    for k in a.central:
        est = a.central[k]-b.central[k]
        p = math.hypot(a.prod[k], b.prod[k])
        if common_calibration:
            c = jack_se([x[k]-y[k] for x,y in zip(a.calibration,b.calibration,strict=True)])
        else:
            c = math.hypot(jack_se([x[k] for x in a.calibration]),jack_se([x[k] for x in b.calibration]))
        total = math.hypot(p,c)
        yield (f"{a.name}_minus_{b.name}", k, f"{a.count}-{b.count}", est,p,c,total,est-Z95*total,est+Z95*total,
               a.halves[k]-b.halves[k],math.hypot(a.half_se[k],b.half_se[k]),"")


def run(with_volume, output):
    specs = list(PRIMARY)
    if with_volume:
        specs += [s for s in VOLUME if s.path.is_file()]
    reports = [summarize(s) for s in specs]
    tables = [r for report in reports for r in rows(report)]
    tables.extend(difference(reports[1], reports[0], False))
    by_name = {report.name: report for report in reports}
    if "R20_H28" in by_name:
        tables.extend(difference(by_name["R20_H28"], by_name["R20_H20"], False))
    if "R28_H28" in by_name:
        tables.extend(difference(by_name["R28_H28"], by_name["R20_H20"], False))
        if "R20_H28" in by_name:
            tables.extend(difference(by_name["R28_H28"], by_name["R20_H28"], True))
    BASE["VOLUME"]["BILAYER"]["write_csv"](
        output, FIELDS, [dict(zip(FIELDS, row, strict=True)) for row in tables])
    for report in reports:
        print(report.name,report.count,"rectangles, 95% scalar floor lower endpoint",
              f"{max(0,abs(report.central['a'])-Z95*math.hypot(report.prod['a'],jack_se([v['a'] for v in report.calibration])))**2:.8g}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--with-volume",action="store_true",help="include any complete archived 57³ production inputs")
    parser.add_argument("--output",type=Path,default=OUT/"cubic-fluctuation.csv")
    args=parser.parse_args()
    run(args.with_volume,args.output)
