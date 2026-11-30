"""Measure disorder-to-disorder susceptibility fluctuations from archived independent rectangles."""

import argparse
import csv
import gzip
import math
import runpy
from collections import defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
from statistics import fmean

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
BASE = runpy.run_path(str(HERE / "lobe-cumulant.py"))
SCALE = BASE["SCALE"]
JACK = BASE["VOLUME"]["BILAYER"]["jack"]
CHAINS = tuple(range(4))
CORNERS = tuple(product(range(2), repeat=2))
ORDERS = {k: tuple(permutations(CHAINS, k)) for k in (2, 3, 4)}
COSINE_MEAN = math.exp(-0.5)
COSINE_VARIANCE = (1 + math.exp(-2)) / 2 - math.exp(-1)
KERNEL = lru_cache(maxsize=16384)(SCALE["stein_kernel"])


@dataclass(frozen=True)
class Archive:
    radius: int
    wall: int
    rectangles: int
    start_id: int = 0

    @property
    def path(self):
        prefix = "lobe-volume" if self.wall == 28 else "lobe-cumulant"
        return OUT / f"{prefix}-production-{self.radius}.csv.gz"

    def calibration(self):
        if self.wall == 28:
            volume = runpy.run_path(str(HERE / "lobe-volume.py"))
            return volume["table"](volume["CAL"], self.radius)[1]
        volume = BASE["VOLUME"]
        design = volume["BOXES"][self.radius]
        return volume["read_cal"](design, design.archive(".cal.csv"))[1]


def load(archive):
    rows = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(list))))
    minimum_ess = 1.0
    with gzip.open(archive.path, "rt", newline="") as stream:
        for row in csv.DictReader(stream):
            radius, j, left, right, chain, variant, block = (
                int(row[k]) for k in ("radius", "rect", "left", "right", "chain", "variant", "block")
            )
            offset = radius * 1000000 + 100000 + 4 * j
            if (radius != archive.radius or int(row.get("H", radius)) != archive.wall
                    or row["stage"] != "production" or int(row["draws"]) != 512
                    or int(row["left_seed"]) != BASE["FIELD_SEED"] + offset + left
                    or int(row["right_seed"]) != BASE["FIELD_SEED"] + offset + 2 + right
                    or int(row["chain_seed_base"]) != BASE["HEAT_SEED"] + 8 * (offset + 2 * left + right)):
                raise ValueError(f"Unexpected geometry, stage or seed in {archive.path.name}")
            chain_rows = rows[variant][j][left, right][chain]
            if block != (len(chain_rows) if variant == 0 else -1):
                raise ValueError("Duplicate or missing thermal block")
            ul, ur, weight, w2 = (float(row[k]) for k in ("U_left", "U_right", "w", "w2"))
            moments = tuple(float(row[k]) for k in ("y", "yy", "l", "r", "lr"))
            if not all(math.isfinite(x) for x in (ul, ur, weight, w2, *moments)) or min(weight, w2) <= 0:
                raise ValueError("Invalid thermal moment or calibration weight")
            minimum_ess = min(minimum_ess, weight * weight / w2)
            chain_rows.append((ul, ur, weight, *moments))
    expected = set(range(archive.start_id, archive.start_id + archive.rectangles))
    if set(rows) != set(range(13)):
        raise ValueError("Incomplete set of zero-field calibration variants")
    for variant, rects in rows.items():
        if set(rects) != expected:
            raise ValueError(f"Incomplete {archive.path.name}, expected {archive.rectangles} rectangles")
        for corners in rects.values():
            if set(corners) != set(CORNERS):
                raise ValueError("Incomplete field rectangle")
            positions = {}
            for key, chains in corners.items():
                if set(chains) != set(CHAINS):
                    raise ValueError("Incomplete set of independent heat chains")
                pos = chains[0][0][:2]
                for values in chains.values():
                    if len(values) != (1 if variant else BASE["BLOCKS"]) or any(r[:2] != pos for r in values):
                        raise ValueError("Thermal chain length or field mismatch")
                positions[key] = pos
            for i in range(2):
                if positions[i, 0][0] != positions[i, 1][0] or positions[0, i][1] != positions[1, i][1]:
                    raise ValueError("Shared lobe fields do not agree")
    return rows, minimum_ess


def distinct(*factors):
    return fmean(math.prod(factor[i] for factor, i in zip(factors, order, strict=True))
                 for order in ORDERS[len(factors)])


def cell(chains, part=slice(None)):
    means, seconds = [], []
    left, right, paired = [], [], []
    for c in CHAINS:
        blocks = chains[c][part]
        weight = sum(r[2] for r in blocks)
        means.append(sum(r[3] for r in blocks) / weight)
        seconds.append(sum(r[4] for r in blocks) / weight - 0.5)
        left.append(sum(r[5] for r in blocks) / weight)
        right.append(sum(r[6] for r in blocks) / weight)
        paired.append(sum(r[7] for r in blocks) / weight)
    m2 = distinct(means, means)
    s = fmean(seconds) - m2
    square = distinct(seconds, seconds) - 2 * distinct(seconds, means, means) + distinct(means, means, means, means)
    ul, ur = chains[0][0][:2]
    u = ul + ur
    k = KERNEL(u)
    cosine = math.cos(u) - COSINE_MEAN
    plus = (seconds[0] + seconds[2]) / 2 - means[0] * means[2]
    minus = (seconds[1] + seconds[3]) / 2 - means[1] * means[3]
    cov = fmean(paired) - distinct(left, right)
    cov_square = distinct(paired, paired) - 2*distinct(paired, left, right) + distinct(left, right, left, right)
    return dict(s=s, square=square, raw=s*s, raw3=s**3, raw4=s**4, signed_start=plus-minus,
                cosine=s*cosine, kernel=s*k, squared_mean_spin=m2,
                cov=cov, cov_square=cov_square, raw_cov_square=cov**2)


def rectangles(records, part=slice(None)):
    result = []
    for _, corners in sorted(records.items()):
        cells = [cell(corners[c], part) for c in CORNERS]
        result.append({k: fmean(c[k] for c in cells) for k in cells[0]})
    return result


def cross_mean(records, key, other=None):
    other = key if other is None else other
    n = len(records)
    left = fmean(r[key] for r in records)
    right = fmean(r[other] for r in records)
    same = sum((r[key]-left)*(r[other]-right) for r in records)
    return left*right - same/(n*(n-1))


def independent_geometry_square(rects):
    """Unbiased G² from products of two disjoint rectangle pairs."""
    n = len(rects)
    pairs = []
    totals = [0.0]*n
    for i, left in enumerate(rects):
        for j in range(i+1, n):
            right = rects[j]
            estimate = (left["square"]+right["square"])/2 - left["s"]*right["s"]
            pairs.append((i,j,estimate))
            totals[i] += estimate
            totals[j] += estimate
    total = sum(totals)/2
    return sum(z*(total-totals[i]-totals[j]+z) for i,j,z in pairs)/(len(pairs)*math.comb(n-2,2))


def summarize(rects, zero_var):
    averages = {key: fmean(r[key] for r in rects) for key in rects[0]}
    mean = 0.5 + averages["s"]
    mean_s_squared = cross_mean(rects, "s")
    geom = averages["square"] - mean_s_squared
    thermal = averages["raw"] - averages["square"]
    total = averages["raw"] - mean_s_squared
    cov_center = cross_mean(rects,"cov")
    cov_geom = averages["cov_square"] - cov_center
    # Conditional Jensen bounds the fourth moment of two true field variances.
    raw_pair_fourth = 2*averages["raw4"]-8*cross_mean(rects,"raw3","s")+6*cross_mean(rects,"raw")
    geom_square = independent_geometry_square(rects)
    if abs(geom + thermal - total) > 2e-14:
        raise ArithmeticError("Field / thermal variance decomposition failed")
    cosine_lower = cross_mean(rects, "cosine") / COSINE_VARIANCE
    kernel_lower = cross_mean(rects, "kernel") / SCALE["KERNEL_NORM2"]
    if min(geom, total, mean) <= 0:
        raise ValueError("Derived dispersion scale cannot be formed for this archive")
    return {
        "mean_thermal_variance": mean,
        "mean_centered_square": averages["square"],
        "field_variance": geom,
        "field_sd": math.sqrt(geom),
        "field_cv": math.sqrt(geom)/mean,
        "between_field_pair_rms": math.sqrt(2*geom),
        "pair_tail_certificate_005": (2*geom-0.05**2)/(1-0.05**2),
        "pair_tail_certificate_010": (2*geom-0.10**2)/(1-0.10**2),
        "pair_observed_fourth": raw_pair_fourth,
        "pair_tail_fourth_005": (4*geom_square-4*0.05**2*geom+0.05**4)/raw_pair_fourth
                                if 2*geom > 0.05**2 else 0.,
        "pair_tail_fourth_at_field_sd": geom_square/raw_pair_fourth,
        "thermal_estimation_noise": thermal,
        "uncorrected_field_variance": total,
        "thermal_fraction_uncorrected": thermal/total,
        "zero_field_normalizer": zero_var,
        "native_field_variance": zero_var**2*geom,
        "native_thermal_estimation_noise": zero_var**2*thermal,
        "native_uncorrected_field_variance": zero_var**2*total,
        "mean_remote_covariance": averages["cov"],
        "remote_field_variance": cov_geom,
        "remote_thermal_estimation_noise": averages["raw_cov_square"]-averages["cov_square"],
        "remote_uncorrected_field_variance": averages["raw_cov_square"]-cov_center,
        "cosine_covariance": averages["cosine"],
        "cosine_variance_lower": cosine_lower,
        "cosine_explained_fraction_lower": cosine_lower/geom,
        "stein_kernel_covariance": averages["kernel"],
        "stein_kernel_variance_lower": kernel_lower,
        "stein_kernel_explained_fraction_lower": kernel_lower/geom,
        "positive_minus_negative_start_variance": averages["signed_start"],
        "field_variance_of_spin_mean": averages["squared_mean_spin"],
        "joint_spin_variance": mean + averages["squared_mean_spin"],
    }


def delete_statistics(rects, normalizer):
    return [summarize(rects[:i]+rects[i+1:], normalizer) for i in range(len(rects))]


def window_values(rows):
    return {
        "field_variance": fmean(r["square"] for r in rows)-cross_mean(rows, "s"),
        "mean_thermal_variance": 0.5+fmean(r["s"] for r in rows),
        "remote_field_variance": fmean(r["cov_square"] for r in rows)-cross_mean(rows, "cov"),
    }


@dataclass
class Sample:
    design: Archive
    full: dict
    deleted: list
    variants: list
    half_difference: dict
    half_deleted: list
    window_stats: dict
    min_ess: float


def analyze(design):
    data, min_ess = load(design)
    v = design.calibration()
    rects = rectangles(data[0])
    full = summarize(rects, v[0])
    deleted = delete_statistics(rects, v[0])
    variants = [summarize(rectangles(data[j]), v[j]) for j in range(1, 13)]
    early, late = [rectangles(data[0], part) for part in (slice(0, 4), slice(4, 8))]
    windows = {}
    partials = [("first_half", early), ("last_half", late)]
    for j in range(4):
        partials.append((f"quarter_{j+1}", rectangles(data[0], slice(2*j, 2*j+2))))
    for label, partial in partials:
        values = window_values(partial)
        deletes = [window_values(partial[:i]+partial[i+1:]) for i in range(len(partial))]
        windows[label] = {key: (value, jack_from(deletes, key)) for key,value in values.items()}
    def diff(x, y):
        return {k: y[k]-x[k] for k in ("field_variance", "mean_thermal_variance", "cosine_covariance",
                                        "stein_kernel_covariance", "remote_field_variance")}
    half = diff(summarize(early, v[0]), summarize(late, v[0]))
    half_deleted = [diff(a,b) for a,b in zip(delete_statistics(early,v[0]), delete_statistics(late,v[0]), strict=True)]
    return Sample(design, full, deleted, variants, half, half_deleted, windows, min_ess)


def jack_from(records, key):
    return JACK([x[key] for x in records])


def output_row(scope, current, reference, metric, point, production, calibration):
    total = production if calibration is None else math.hypot(production, calibration)
    return dict(scope=scope, radius=current.radius, wall=current.wall,
                ref_radius=reference.radius if reference else "", ref_wall=reference.wall if reference else "",
                rectangles=current.rectangles, ref_rectangles=reference.rectangles if reference else "",
                metric=metric, estimate=point, production_se=production, calibration_se=calibration,
                total_se=total, approx95_low=point-1.96*total, approx95_high=point+1.96*total)


def sample_rows(sample):
    rows = [output_row("box", sample.design, None, k, z, jack_from(sample.deleted,k), jack_from(sample.variants,k))
            for k,z in sample.full.items()]
    rows.extend(output_row("late_minus_early", sample.design, None, k, z, jack_from(sample.half_deleted,k), None)
                for k,z in sample.half_difference.items())
    for label, stats in sample.window_stats.items():
        rows.extend(output_row(label, sample.design, None, k, z, error, None) for k,(z,error) in stats.items())
    return rows


def difference_rows(current, previous):
    rows = []
    for key in current.full:
        sprod = math.hypot(jack_from(current.deleted,key), jack_from(previous.deleted,key))
        if current.design.wall == previous.design.wall == 28:
            scal = JACK([a[key]-b[key] for a,b in zip(current.variants,previous.variants,strict=True)])
        else:
            scal = math.hypot(jack_from(current.variants,key), jack_from(previous.variants,key))
        rows.append(output_row("difference",current.design,previous.design,key,current.full[key]-previous.full[key],sprod,scal))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--include-wall", action="store_true", help="also read the released 57³, R=20 archive")
    parser.add_argument("--include-source", action="store_true", help="also read both released 57³ archives")
    parser.add_argument("--output", type=Path, default=OUT/"variance-fluctuation.csv")
    args = parser.parse_args()
    designs = [Archive(12,12,48), Archive(20,20,96)]
    if args.include_wall or args.include_source:
        designs.append(Archive(20,28,32,10000))
    if args.include_source:
        designs.append(Archive(28,28,40,10000))
    samples = [analyze(design) for design in designs]
    rows = []
    for i,sample in enumerate(samples):
        rows.extend(sample_rows(sample))
        if i:
            rows.extend(difference_rows(sample,samples[i-1]))
        if sample.design.radius == sample.design.wall == 28:
            rows.extend(difference_rows(sample,samples[1]))
        print(f"R={sample.design.radius} H={sample.design.wall}: field variance={sample.full['field_variance']:.9f}, "
              f"minimum calibration ESS fraction={sample.min_ess:.7f}")
    with args.output.open("w",newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:format(v,".12g") if isinstance(v,float) else v for k,v in row.items()})


if __name__ == "__main__":
    main()
