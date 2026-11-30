"""Summarize independent trials. Uses only the Python standard library."""
import argparse
import csv
import math
from collections import defaultdict
from pathlib import Path


def binomial_cdf(k, n, p):
    """P(Bin(n,p) <= k), summing the outward tail starting at its largest term."""
    if k < 0:
        return 0.0
    if k >= n or p == 0:
        return 1.0
    if p == 1:
        return 0.0
    lower = k < (n + 1) * p
    j = k if lower else k + 1
    term = math.exp(math.lgamma(n + 1) - math.lgamma(j + 1)
                    - math.lgamma(n - j + 1) + j * math.log(p)
                    + (n - j) * math.log1p(-p))
    total = term
    if not term:
        return 0.0 if lower else 1.0
    while (lower and j > 0) or (not lower and j < n):
        if lower:
            term *= (j / (n - j + 1)) * ((1 - p) / p)
            j -= 1
        else:
            term *= ((n - j) / (j + 1)) * (p / (1 - p))
            j += 1
        total += term
        if term < total * 1e-16:
            break
    return max(0.0, min(1.0, total if lower else 1.0 - total))


def upper(k, n, alpha):
    if k == n:
        return 1.0
    if k == 0:
        return -math.expm1(math.log(alpha) / n)
    left, right = 0.0, 1.0
    for _ in range(60):
        p = (left + right) / 2
        if binomial_cdf(k, n, p) > alpha:
            left = p
        else:
            right = p
    return (left + right) / 2


def lower(k, n, alpha):
    return 0.0 if k == 0 else 1.0 - upper(n - k, n, alpha)


def compare_arms(timed):
    """One-sided Fisher tests; the equilibrium test uses the lower field and upper zero arm."""
    raw = {}
    for r in sorted({r for r, _ in timed}):
        first, other = timed[r, 4], timed[r, 0]
        for t in (2, 8):
            column = f"no_at_{t}R2"
            observed = first[column]
            columns = {"finite": column}
            if "upper_at_2R2" in other:
                columns["equilibrium"] = f"upper_at_{t}R2"
            for target, other_column in columns.items():
                total = observed + other[other_column]
                ways = math.comb(first["n"] + other["n"], total)
                raw[r, t, target] = sum(
                    math.comb(first["n"], x) * math.comb(other["n"], total-x)
                    for x in range(observed, min(first["n"], total)+1)
                    if total-x <= other["n"]) / ways
    adjusted = {}
    highest = 0.0
    for rank, key in enumerate(sorted(raw, key=raw.get)):
        highest = min(1.0, max(highest, (len(raw)-rank)*raw[key]))
        adjusted[key] = highest
    return raw, adjusted


def read(path):
    with path.open(newline="") as src:
        return list(csv.DictReader(src))


def group_batches(rows, columns):
    groups = defaultdict(lambda: defaultdict(int))
    for row in rows:
        cell = groups[int(row["R"]), int(row["tau"])]
        if int(row["first_trial"]) != cell["n"]:
            raise ValueError("unexpected or repeated trial interval")
        if cell and not math.isclose(cell.get("chi", float(row["chi_used"])),
                                     float(row["chi_used"])):
            raise ValueError("inconsistent field calibration within arm")
        cell["chi"] = float(row["chi_used"])
        cell["n"] += int(row["n"])
        for col in columns:
            if col in row:
                cell[col] += int(row[col])
    return groups


def summarize(folder):
    prefix = "annular-probe"
    rows = read(folder / (prefix + ".csv")) + read(folder / (prefix + ".bound.csv"))
    timed = group_batches(rows, ["no_at_2R2", "no_at_8R2", "no_at_both",
                                 "upper_at_2R2", "upper_at_8R2",
                                 "coalesced_at_2R2", "coalesced_at_8R2"])
    exact = group_batches(read(folder / (prefix + ".equilibrium.csv")),
                          ["no_cross", "decided_before_full", "sum_horizon_attempts_per_copy"])
    result = []
    n_bounds = 2 * (2 * len(timed)) + 2 * len(exact)
    n_bounds += 2 * sum("upper_at_2R2" in cell for cell in timed.values())
    if len(timed) != 10 or len(exact) != 2 or n_bounds != 52:
        raise ValueError("incomplete preregistered set of geometry and field arms")
    raw, adjusted = compare_arms(timed)
    for (r, tau), cell in sorted(timed.items()):
        n = cell["n"]
        expected_n = {1: 16384, 2: 8192, 3: 4096, 4: 4096, 6: 512}[r]
        if n != expected_n:
            raise ValueError("incomplete trial count")
        if not max(0, cell["no_at_2R2"] + cell["no_at_8R2"] - n) <= cell["no_at_both"] <= min(cell["no_at_2R2"], cell["no_at_8R2"]):
            raise ValueError("inconsistent paired observations")
        for multiple in (2, 8):
            tag = f"{multiple}R2"
            lo = cell["no_at_" + tag]
            hi = cell.get("upper_at_" + tag)
            full = cell.get("coalesced_at_" + tag)
            if hi is not None and not (0 <= lo <= hi <= n and full <= n - (hi - lo)):
                raise ValueError("inconsistent monotone bracket")
            result.append(("finite", r, tau, multiple, n, lo, hi, full))
    for (r, tau), cell in sorted(exact.items()):
        if cell["n"] != 8192:
            raise ValueError("incomplete CFTP")
        result.append(("CFTP", r, tau, "", cell["n"], cell["no_cross"], None, None))

    destination = folder / (prefix + ".summary.csv")
    with destination.open("w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["law", "R", "tau", "T_over_R2", "n", "no_cross", "rate",
                         "one_sided_lower95", "one_sided_upper95", "joint_lower95",
                         "joint_upper95", "upper_event_count", "upper_event_rate",
                         "equilibrium_upper95", "equilibrium_joint_upper95",
                         "event_undecided", "both_spin_pairs_coalesced",
                         "field_larger_fisher_p", "field_larger_holm_p",
                         "equilibrium_field_larger_fisher_p", "equilibrium_field_larger_holm_p"])
        for law, r, tau, mult, n, lo, hi, full in result:
            conf = [lower(lo, n, .05), upper(lo, n, .05),
                    lower(lo, n, .05/n_bounds), upper(lo, n, .05/n_bounds)]
            bracket = [hi, hi/n, upper(hi, n, .05), upper(hi, n, .05/n_bounds),
                       hi-lo, full] if hi is not None else [""] * 6
            comparison = []
            for target in ("finite", "equilibrium"):
                key = (r, mult, target)
                comparison += [raw[key], adjusted[key]] if (law == "finite" and tau == 4 and key in raw) else ["",""]
            items = [law, r, tau, mult, n, lo, lo/n] + conf + bracket + comparison
            writer.writerow([f"{x:.12g}" if isinstance(x, float) else x for x in items])
    print(destination)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("output_folder", type=Path)
    summarize(ap.parse_args().output_folder)
