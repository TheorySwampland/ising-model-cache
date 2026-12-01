"""Compare angular meshes at the same *expected* predictable bracket.

All observations use deterministic physical times t=u/S. At stationarity the
mean bracket rate at mesh m is proportional to sinc(pi/m)^4. For coarse mesh
m and fine mesh n, coarse time u_star = u r_n/r_m matches the fine mean bracket
at u. The spectral representation makes D_m(u) = E[(Z(u)-Z(0))^2] increasing
and concave. The chord from u to next_u and the previous chord extended past u
therefore bound D_m(u_star) from below and above, respectively.

The reported differences have the sign fine minus coarse for the cancellation
fraction 1-D/E[B2]. `unmatched_difference` uses each mesh's own sample mean
bracket at u. `unmatched_known_rate` uses the exact mean-rate ratio and the
same fine-mesh denominator as the matched bounds. Standard errors delete one
shared independent starting path across every required mesh and time. The
outward 1.96-SE limits give approximate joint 95% coverage for the two bounds
at each listed comparison, conditional on the spatial source calibration.

The separate area analysis estimates the forward oriented polygonal area in
the (N,A) plane. Stationarity and reversibility identify its expectation with
half the sum of segment squared displacements minus half the terminal squared
displacement. The full-area readout uses the endpoint bracket identity. The
identities hold in expectation. ``missing_fraction`` uses the secant estimate
in its numerator, and ``polygon_missing_fraction`` uses the observed polygon.

The supplementary mixture analysis was chosen after the complete-cohort
archive was sealed. It retains every currently paired path for the baseline,
previous slope and denominator. Only its forward coarse-mesh
slope uses the deterministic subset continued to the next observation. Its
two-stratum errors delete the same group from both means before taking ratios.
"""

import argparse
from collections import defaultdict
import csv
import gzip
import math
import os
from pathlib import Path
from statistics import stdev
import tempfile


OUT = Path(__file__).resolve().parents[1] / "output"
STEM = "rotor-trajectory-probe"
WINDOWS = ((0.0625, 0.25, 1.0), (0.25, 1.0, 4.0), (1.0, 4.0, 8.0))
TIMES = {u for window in WINDOWS for u in window}
COLUMNS = (
    "R", "coarse_m", "fine_m", "u", "coarse_u_star", "prev_u", "next_u",
    "fine_over_coarse_rate", "paths", "mean_coarse_B2", "mean_fine_B2",
    "matched_lower", "matched_lower_se", "matched_upper", "matched_upper_se",
    "outer95_lower", "outer95_upper", "unmatched_difference", "unmatched_se",
    "unmatched_known_rate", "unmatched_known_rate_se",
)
MIXTURE_COLUMNS = (
    *COLUMNS[:9], "paths_next", "paths_current_only", "paths_next_both", "delete_groups",
    *COLUMNS[9:11], "baseline_d2_difference", "baseline_d2_difference_se",
    "lower_d2_correction", "lower_d2_correction_se", "upper_d2_correction", "upper_d2_correction_se",
    *COLUMNS[11:],
)
AREA_TARGETS = (1.0, 4.0, 16.0)
AREA_METRICS = ("polygon", "secant", "full", "missing_area", "missing_fraction",
                "polygon_missing_fraction", "polygon_minus_secant", "B2",
                "terminal_increment2", "sum_segment_increment2")
AREA_COLUMNS = ("R", "m", "u", "paths", "delete_groups", "observed_u", "segments",
                *(label for metric in AREA_METRICS for label in (metric, metric+"_se")))


def read_paths(filename):
    filename = Path(filename)
    opener = gzip.open if filename.suffix == ".gz" else open
    samples = defaultdict(lambda: defaultdict(lambda: defaultdict(dict)))
    with opener(filename, "rt", newline="") as stream:
        reader = csv.DictReader(stream)
        required = {"R", "m", "path", "u", "Z0", "Z", "B2"}
        missing = required - set(reader.fieldnames or ())
        if missing:
            raise ValueError(f"missing trajectory columns {sorted(missing)}")
        for row in reader:
            if (row.get("clock") or "physical") != "physical":
                continue
            u = float(row["u"])
            if u not in TIMES:
                continue
            radius, mesh, path = (int(row[k]) for k in ("R", "m", "path"))
            if mesh < 4 or mesh % 2:
                raise ValueError(f"unsupported angular grid {mesh}")
            delta = float(row["Z"]) - float(row["Z0"])
            bracket = float(row["B2"])
            if not math.isfinite(delta*delta) or not math.isfinite(bracket) or bracket < 0:
                raise ValueError("invalid displacement or bracket")
            cell = samples[radius][mesh][u]
            if path in cell:
                raise ValueError(f"duplicate trajectory {(radius, mesh, path, u)}")
            cell[path] = (delta*delta, bracket)
    if not samples:
        raise ValueError("no deterministic clock observations")
    return samples


def bracket_rate_factor(mesh):
    angle = math.pi / mesh
    return (math.sin(angle) / angle)**4


def estimates(sums, rate_ratio):
    lower, upper, d_coarse, d_fine, b_coarse, b_fine = sums
    if min(b_coarse, b_fine) <= 0:
        raise ValueError("positive average brackets required at both meshes")
    return (lower/b_fine, upper/b_fine, d_coarse/b_coarse - d_fine/b_fine,
            (rate_ratio*d_coarse - d_fine)/b_fine)


def compare(radius, coarse_m, fine_m, meshes, window):
    previous, u, following = window
    coarse, fine = meshes[coarse_m], meshes[fine_m]
    rate_ratio = bracket_rate_factor(fine_m) / bracket_rate_factor(coarse_m)
    target = u * rate_ratio
    if not u <= target <= following:
        raise ValueError("matched time lies outside the sampled chord")
    if not {previous, u, following} <= coarse.keys() or u not in fine:
        raise ValueError(f"missing physical times for {(radius, coarse_m, fine_m, u)}")
    if not coarse[following].keys() <= coarse[u].keys() <= coarse[previous].keys():
        raise ValueError("coarse path identities change between scheduled observations")
    identifiers = coarse[following].keys() & fine[u].keys()
    if u == 4.0:
        if following not in fine or not fine[following].keys() <= fine[u].keys():
            raise ValueError("missing or inconsistent fine-mesh late trajectories")
        identifiers &= fine[following].keys()
    n = len(identifiers)
    if n < 2:
        raise ValueError(f"too few paired paths for {(radius, coarse_m, fine_m, u)}")

    forward_weight = (target-u) / (following-u)
    backward_weight = (target-u) / (u-previous)
    units = []
    for path in sorted(identifiers):
        d0, b0 = coarse[u][path]
        d1, b1 = fine[u][path]
        lower = d0-d1 + forward_weight*(coarse[following][path][0]-d0)
        upper = d0-d1 + backward_weight*(d0-coarse[previous][path][0])
        units.append((lower, upper, d0, d1, b0, b1))

    totals = tuple(map(math.fsum, zip(*units, strict=True)))
    lower, upper, unmatched, unmatched_rate = estimates(totals, rate_ratio)
    deleted = [estimates(tuple(x-y for x, y in zip(totals, unit, strict=True)), rate_ratio)
               for unit in units]
    factor = (n-1) / math.sqrt(n)
    se_lo, se_hi, se_unmatched, se_rate = (factor*stdev(v) for v in zip(*deleted, strict=True))
    return dict(zip(COLUMNS, (
        radius, coarse_m, fine_m, u, target, previous, following, rate_ratio, n,
        totals[4]/n, totals[5]/n, lower, se_lo, upper, se_hi,
        lower-1.96*se_lo, upper+1.96*se_hi, unmatched, se_unmatched, unmatched_rate, se_rate,
    ), strict=True))


def write_table(output_path, columns, rows):
    output_path = Path(output_path)
    with tempfile.NamedTemporaryFile("w", encoding="utf8", newline="", dir=output_path.parent,
                                     delete=False) as tmp:
        writer = csv.DictWriter(tmp, columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        name = tmp.name
    os.chmod(name, 0o644)
    os.replace(name, output_path)


def mesh_pairs(radius, meshes):
    ordered = sorted(meshes)
    if len(ordered) < 2:
        raise ValueError(f"only one mesh available for R={radius}")
    pairs = list(zip(ordered[:-1], ordered[1:], strict=True))
    if radius == 6 and 8 in meshes and 32 in meshes and (8, 32) not in pairs:
        pairs.append((8, 32))
    return pairs


def summarize(raw_path, output_path=None):
    samples = read_paths(raw_path)
    rows = []
    for radius, meshes in sorted(samples.items()):
        for coarse, fine in mesh_pairs(radius, meshes):
            rows.extend(compare(radius, coarse, fine, meshes, window) for window in WINDOWS)
    if output_path is not None:
        write_table(output_path, COLUMNS, rows)
    return rows


def mixture_estimates(sums, n, next_sum, n_next, forward, backward, rate_ratio):
    diff, d_previous, d_coarse, d_fine, b_coarse, b_fine = (x/n for x in sums)
    if min(b_coarse, b_fine) <= 0:
        raise ValueError("positive average brackets required at both meshes")
    lower_adjustment = forward * next_sum/n_next
    upper_adjustment = backward * d_previous
    return (diff, lower_adjustment, upper_adjustment,
            (diff+lower_adjustment)/b_fine, (diff+upper_adjustment)/b_fine,
            d_coarse/b_coarse - d_fine/b_fine, (rate_ratio*d_coarse-d_fine)/b_fine)


def mixture_window(radius, coarse_m, fine_m, meshes, window):
    previous, u, following = window
    coarse, fine = meshes[coarse_m], meshes[fine_m]
    if not {previous, u, following} <= coarse.keys() or u not in fine:
        raise ValueError(f"missing physical times for {(radius, coarse_m, fine_m, u)}")
    if not coarse[following].keys() <= coarse[u].keys() <= coarse[previous].keys():
        raise ValueError("coarse path identities change between scheduled observations")
    fine_next = fine.get(following, {})
    if not fine_next.keys() <= fine[u].keys():
        raise ValueError("fine path identities change between scheduled observations")
    current = coarse[u].keys() & fine[u].keys()
    complete = current & coarse[following].keys()
    n, n_next = len(current), len(complete)
    if n < 2 or not n_next:
        raise ValueError(f"missing required cohorts for {(radius, coarse_m, fine_m, u)}")
    ratio = bracket_rate_factor(fine_m) / bracket_rate_factor(coarse_m)
    target = u*ratio
    if not u <= target <= following:
        raise ValueError("matched time lies outside the sampled chord")
    forward, backward = (target-u)/(following-u), (target-u)/(u-previous)

    # Sorted round-robin membership strata mirror the production delete groups.
    strata = (sorted(current-complete), sorted(complete))
    limit = min(32, n_next)
    groups = next((g for g in range(limit, 7, -1) if all(len(s) % g == 0 for s in strata)), limit)
    batch = [[] for _ in range(groups)]
    late = [[] for _ in range(groups)]
    offset = 0
    for ids in strata:
        for i, path in enumerate(ids):
            group = (offset+i) % groups
            dc, bc = coarse[u][path]
            df, bf = fine[u][path]
            batch[group].append((dc-df, dc-coarse[previous][path][0], dc, df, bc, bf))
            if path in complete:
                late[group].append(coarse[following][path][0]-dc)
        offset = (offset+len(ids)) % groups

    parts = [tuple(map(math.fsum, zip(*sample, strict=True))) for sample in batch]
    next_parts = [math.fsum(sample) for sample in late]
    totals = tuple(map(math.fsum, zip(*parts, strict=True)))
    next_total = math.fsum(next_parts)
    values = mixture_estimates(totals, n, next_total, n_next, forward, backward, ratio)
    if groups > 1:
        deletions = [mixture_estimates(
            tuple(x-y for x, y in zip(totals, parts[g], strict=True)), n-len(batch[g]),
            next_total-next_parts[g], n_next-len(late[g]), forward, backward, ratio,
        ) for g in range(groups)]
        errors = [(groups-1)/math.sqrt(groups)*stdev(col) for col in zip(*deletions, strict=True)]
    else:
        errors = [math.nan]*len(values)
    diff, adj_lo, adj_hi, lo, hi, unmatched, unmatched_rate = values
    se_diff, se_adj_lo, se_adj_hi, se_lo, se_hi, se_unmatched, se_rate = errors
    return dict(zip(MIXTURE_COLUMNS, (
        radius, coarse_m, fine_m, u, target, previous, following, ratio, n,
        n_next, n-n_next, len(complete & fine_next.keys()), groups, totals[4]/n, totals[5]/n,
        diff, se_diff, adj_lo, se_adj_lo, adj_hi, se_adj_hi, lo, se_lo, hi, se_hi,
        lo-1.96*se_lo, hi+1.96*se_hi, unmatched, se_unmatched, unmatched_rate, se_rate,
    ), strict=True))


def mixture(raw_path, output_path=None):
    """Same population chord bounds using all current pairs and a separate forward cohort."""
    rows = []
    for radius, meshes in sorted(read_paths(raw_path).items()):
        for coarse, fine in mesh_pairs(radius, meshes):
            rows.extend(mixture_window(radius, coarse, fine, meshes, w) for w in WINDOWS)
    if output_path is not None:
        write_table(output_path, MIXTURE_COLUMNS, rows)
    return rows


def area_paths(raw_path):
    raw_path = Path(raw_path)
    opener = gzip.open if raw_path.suffix == ".gz" else open
    meshes = defaultdict(lambda: defaultdict(dict))
    with opener(raw_path, "rt", newline="") as stream:
        reader = csv.DictReader(stream)
        required = {"R", "m", "path", "u", "Z0", "Z", "A", "B2"}
        missing = required - set(reader.fieldnames or ())
        if missing:
            raise ValueError(f"missing area columns {sorted(missing)}")
        for row in reader:
            if (row.get("clock") or "physical") != "physical":
                continue
            radius, mesh, path = (int(row[k]) for k in ("R", "m", "path"))
            u, z0, z, a, b = (float(row[k]) for k in ("u", "Z0", "Z", "A", "B2"))
            if not all(map(math.isfinite, (u, z0, z, a, b))) or u < 0 or b < 0:
                raise ValueError("invalid physical area observation")
            if u == 0:
                if z != z0 or a != 0 or b != 0:
                    raise ValueError("area path has inconsistent initial values")
                continue
            if u > max(AREA_TARGETS):
                continue
            cell = meshes[radius, mesh][u]
            if path in cell:
                raise ValueError(f"duplicate area observation {(radius, mesh, path, u)}")
            cell[path] = (z0, z, a, b)
    if not meshes:
        raise ValueError("no deterministic area observations")
    return meshes


def path_area(cells, times, path):
    start = cells[times[0]][path][0]
    previous_z = start
    previous_n = previous_a = previous_b = 0.0
    wedges, increments = [], []
    for u in times:
        z0, z, a, b = cells[u][path]
        if z0 != start or b < previous_b:
            raise ValueError(f"inconsistent initial state or decreasing bracket for path {path}")
        n = z - start + a
        wedges.append(previous_n*(a-previous_a) - previous_a*(n-previous_n))
        increments.append((z-previous_z)**2)
        previous_z, previous_n, previous_a, previous_b = z, n, a, b
    terminal = (previous_z-start)**2
    segments = math.fsum(increments)
    polygon = 0.5 * math.fsum(wedges)
    return (polygon, 0.5*(segments-terminal), 0.5*(previous_b-terminal),
            previous_b, terminal, segments)


def area_metrics(sums, count):
    polygon, secant, full, b, terminal, segments = (x/count for x in sums)
    missing = full - secant
    return (polygon, secant, full, missing, missing/full if full else math.nan,
            (full-polygon)/full if full else math.nan, polygon-secant, b, terminal, segments)


def area(raw_path, output_path=None):
    """Return one row per mesh and terminal u, deleting paired path groups."""
    rows = []
    for (radius, mesh), cells in sorted(area_paths(raw_path).items()):
        for target in AREA_TARGETS:
            if target not in cells:
                raise ValueError(f"missing terminal area clock {(radius, mesh, target)}")
            times = sorted(u for u in cells if u <= target)
            ids = sorted(cells[target]); n = len(ids)
            if n < 2 or any(not cells[target].keys() <= cells[u].keys() for u in times):
                raise ValueError(f"incomplete paired area paths for {(radius, mesh, target)}")
            units = [path_area(cells, times, path) for path in ids]
            limit = min(32, n)
            groups = next((g for g in range(limit, 7, -1) if n % g == 0), limit)
            sums = tuple(map(math.fsum, zip(*units, strict=True)))
            values = area_metrics(sums, n)
            deleted = []
            for group in range(groups):
                batch = units[group::groups]
                part = map(math.fsum, zip(*batch, strict=True))
                deleted.append(area_metrics(tuple(x-y for x, y in zip(sums, part, strict=True)),
                                            n-len(batch)))
            factor = (groups-1)/math.sqrt(groups)
            errors = [factor*stdev(col) if all(map(math.isfinite, col)) else math.nan
                      for col in zip(*deleted, strict=True)]
            detail = (x for pair in zip(values, errors, strict=True) for x in pair)
            clock = " ".join(f"{u:g}" for u in (0, *times))
            rows.append(dict(zip(AREA_COLUMNS, (radius, mesh, target, n, groups, clock,
                                                 len(times), *detail), strict=True)))
    if output_path is not None:
        write_table(output_path, AREA_COLUMNS, rows)
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", type=Path, default=OUT/(STEM+".csv.gz"))
    parser.add_argument("--output", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--area", action="store_true", help="summarize oriented areas at u=1,4,16")
    mode.add_argument("--mixture", action="store_true", help="use all current pairs in the clock bounds")
    args = parser.parse_args()
    if args.area:
        compute, suffix = area, ".area.csv"
    elif args.mixture:
        compute, suffix = mixture, ".mixture.csv"
    else:
        compute, suffix = summarize, ".clock.csv"
    output = args.output or OUT/(STEM+suffix)
    result = compute(args.raw, output)
    print(f"Wrote {len(result)} deterministic-clock summaries to {output}")
