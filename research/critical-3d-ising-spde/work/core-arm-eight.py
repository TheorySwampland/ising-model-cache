"""One-sided finite-box tests for the fixed three local screening events."""
import argparse
import csv
import math
import runpy
from collections import Counter
from pathlib import Path

base = runpy.run_path(str(Path(__file__).with_name("annular-probe.py")))
lower, upper, cdf = (base[k] for k in ("lower", "upper", "binomial_cdf"))
PLAN = 896
THRESHOLD = 1 / 129


def write_rows(path, header, rows):
    with path.open("w", newline="") as dest:
        writer = csv.writer(dest, lineterminator="\n")
        writer.writerow(header)
        for row in rows:
            writer.writerow([f"{v:.13g}" if isinstance(v, float) else v for v in row])


def summarize(folder, allow_cap=False):
    earlier = Counter()
    with (folder / "core-arm-probe.csv").open(newline="") as raw:
        for row in csv.DictReader(raw):
            l = int(row["L"])
            if int(row["field"]):
                earlier[l, "n"] += 1
                earlier[l, "double"] += int(row["class_envelope"]) == 2
    if (earlier[4, "n"], earlier[4, "double"], earlier[6, "n"], earlier[6, "double"]) != (9600, 6, 1152, 1):
        raise ValueError("frozen L4/L6 reference changed")

    counts = Counter()
    observed = 0
    with (folder / "core-arm-eight.csv").open(newline="") as raw:
        for row in csv.DictReader(raw):
            if allow_cap and not row.get("attempts_second"):
                break
            i = int(row["sample"])
            ref, wide, certified, replays, unresolved, n1, n2 = [int(row[k]) for k in (
                "class_numeric", "class_wide", "upper_double", "replays", "unresolved",
                "attempts_first", "attempts_second")]
            if i != observed or not 0 <= ref <= wide <= 2:
                raise ValueError("sample order or graph monotonicity")
            if certified not in (0, 1) or unresolved not in (0, 1) or not 0 <= replays <= 6:
                raise ValueError("invalid interval subdivision")
            if (ref == 2 and not certified) or (wide < 2 and (certified or replays or unresolved)):
                raise ValueError("inconsistent refined upper event")
            if unresolved and not certified:
                raise ValueError("unresolved trial must be conservatively positive")
            for law, k in (("numeric", ref), ("coarse_interval", wide)):
                counts[law, k] += 1
            counts["refined"] += certified
            counts["replays"] += replays
            counts["unresolved"] += unresolved
            counts["first"] += n1
            counts["second"] += n2
            observed += 1
    if observed != PLAN and not (allow_cap and 0 < observed < PLAN):
        raise ValueError("incomplete frozen production")
    if counts["replays"] > PLAN // 5:
        raise ValueError("refinement cap exceeded")
    missing = PLAN - observed
    primary = {4: (9600, 6), 6: (1152, 1), 8: (PLAN, counts["refined"] + missing)}
    tests = []
    point_upper = {}
    p_values = {}
    for l, (n, k) in primary.items():
        point = upper(k, n, .05)
        joint = upper(k, n, .05/3)
        point_upper[l] = point
        p_values[l] = cdf(k, n, THRESHOLD)
        width = 2*l + 1
        point_rate = -math.log(129*point)/(3*width) if point < THRESHOLD else ""
        rate = -math.log(129*joint)/(3*width) if joint < THRESHOLD else ""
        tests.append([l, 8/l**2, 8*l**2, n, k, k/n, point, joint, 129*point, 129*joint,
                      int(point < THRESHOLD), int(joint < THRESHOLD), p_values[l],
                      point_rate, rate])
    holm = {}
    highest = 0.
    for rank, l in enumerate(sorted(p_values, key=p_values.get)):
        highest = max(highest, min(1., (len(p_values)-rank)*p_values[l]))
        holm[l] = highest
    for row in tests:
        row.append(holm[row[0]])
    write_rows(folder / "core-arm-eight.summary.csv",
               ["L", "physical_field_variance", "thermal_age", "planned_n", "upper_double_hits",
                "upper_event_rate", "upper95_pointwise", "upper95_three", "129_upper_pointwise",
                "129_upper_three", "passes_pointwise", "passes_three", "threshold_binomial_p",
                "exponent_per_shell_width_pointwise", "exponent_per_shell_width_three",
                "threshold_holm_adjusted_p"], tests)
    common_upper = max(point_upper.values())
    write_rows(folder / "core-arm-eight.global.csv",
               ["sizes", "threshold", "intersection_union_p", "upper95_maximum_rate",
                "129_upper_maximum", "common_threshold_passed"],
               [["4;6;8", THRESHOLD, max(p_values.values()), common_upper,
                 129*common_upper, int(common_upper < THRESHOLD)]])
    categories = []
    for law in ("numeric", "coarse_interval"):
        for i, name in enumerate(("no_contact", "contact_without_two", "two_arms")):
            k = counts[law, i]
            categories.append([law, name, observed, k, k/observed, lower(k, observed, .05),
                               upper(k, observed, .05)])
    k = counts["refined"] + missing
    categories.append(["four_intervals_union_upper", "two_arms", PLAN, k, k/PLAN, "",
                       upper(k, PLAN, .05)])
    write_rows(folder / "core-arm-eight.classification.csv",
               ["sampling_law", "event", "n", "hits", "rate", "lower95_pointwise",
                "upper95_pointwise"], categories)
    diagnostics = [observed, missing, counts["coarse_interval", 2], counts["refined"],
                   counts["replays"], PLAN//5, counts["unresolved"], counts["first"]/observed,
                   counts["second"]/observed]
    write_rows(folder / "core-arm-eight.replay.csv",
               ["complete_pairs", "unrun_conservative", "coarse_double", "refined_upper_double",
                "extra_replayed_pairs", "extra_replay_cap", "unresolved_conservative",
                "mean_attempts_first", "mean_attempts_second"], [diagnostics])
    return tests, categories, diagnostics


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_folder", type=Path)
    parser.add_argument("--cpu-cap-reached", action="store_true",
                        help="count any incomplete scheduled pair as a positive upper event")
    args = parser.parse_args()
    for group in summarize(args.output_folder, args.cpu_cap_reached):
        print(group)
