"""Aggregate the preregistered independent free-core trajectories (standard library)."""
import argparse
import csv
import math
import runpy
from collections import Counter
from pathlib import Path

old_analysis = runpy.run_path(str(Path(__file__).with_name("annular-probe.py")))
lower, upper = old_analysis["lower"], old_analysis["upper"]
ZERO_COUNT = {4: 3200, 6: 384}
NAMES = ("no_contact", "contact_without_two", "two_arms", "no_two")
LAWS = ("numeric", "interval")
ALPHA = 0.05
# Two decreasing equilibrium events, two laws, two sizes, two field arms.
FAMILY = 2 * 2 * 2 * 2


def fisher_logp(hits_field, n_field, hits_zero, n_zero):
    """Exact conditional upper-tail probability, in natural log units."""
    total = hits_field + hits_zero

    def log_choose(n, k):
        return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)

    denom = log_choose(n_field + n_zero, total)
    terms = [log_choose(n_field, x) + log_choose(n_zero, total - x) - denom
             for x in range(hits_field, min(n_field, total) + 1) if total - x <= n_zero]
    largest = max(terms)
    return min(0., largest + math.log(sum(math.exp(x - largest) for x in terms)))


def scientific_probability(log_p):
    exponent = math.floor(log_p / math.log(10))
    mantissa = math.exp(log_p - exponent * math.log(10))
    return f"{mantissa:.12g}e{exponent:+d}"


def summarize(folder):
    path = folder / "core-arm-probe.csv"
    counts = Counter()
    attempts = Counter()
    seen = Counter()
    transitions = Counter()
    with path.open(newline="") as source:
        for row in csv.DictReader(source):
            l, arm, sample, ref, env, n1, n2 = [int(value) for value in row.values()]
            if l not in ZERO_COUNT or arm not in (0, 1) or sample != seen[l, arm]:
                raise ValueError("unexpected cell or nonconsecutive sample")
            if not 0 <= ref <= env <= 2 or min(n1, n2) < 0:
                raise ValueError("invalid trajectory or temperature coupling")
            seen[l, arm] += 1
            transitions[l, arm, ref, env] += 1
            attempts[l, arm, 1] += n1
            attempts[l, arm, 2] += n2
            for law, value in zip(LAWS, (ref, env)):
                counts[l, arm, law, NAMES[value]] += 1
                counts[l, arm, law, "no_two"] += value != 2
    summary = []
    for l, minimum in ZERO_COUNT.items():
        for arm in (0, 1):
            n = minimum * (3 if arm else 1)
            if seen[l, arm] != n:
                raise ValueError(f"sample count {seen[l, arm]} != {n}")
            for law in LAWS:
                for event in NAMES:
                    k = counts[l, arm, law, event]
                    joint = lower(k, n, ALPHA/FAMILY) if event in ("no_contact", "no_two") else ""
                    summary.append([l, arm, 8/l**2 if arm else 0., 8*l*l, law, event, n, k,
                                    k/n, lower(k, n, ALPHA), upper(k, n, ALPHA), joint])
    def write(suffix, header, rows):
        with (folder / f"core-arm-probe.{suffix}.csv").open("w", newline="") as out:
            writer = csv.writer(out, lineterminator="\n")
            writer.writerow(header)
            for row in rows:
                writer.writerow([f"{x:.13g}" if isinstance(x, float) else x for x in row])

    write("summary", ["L", "field", "variance_per_site", "age", "sampling_law", "event", "n",
                      "hits", "rate", "lower95_pointwise", "upper95_pointwise", "lower95_joint16"],
          summary)
    modes = [(r, e) for r in range(3) for e in range(r, 3)]
    write("coupling", ["L", "field", "n", "mean_attempts_first", "mean_attempts_second"] +
          [f"numeric{r}_envelope{e}" for r, e in modes],
          [[l, a, n, attempts[l, a, 1]/n, attempts[l, a, 2]/n] +
           [transitions[l, a, r, e] for r, e in modes] for (l, a), n in sorted(seen.items())])
    tests = {l: fisher_logp(counts[l, 1, "numeric", "no_two"], seen[l, 1],
                            counts[l, 0, "numeric", "no_two"], seen[l, 0]) for l in ZERO_COUNT}
    adjusted = {}
    previous = -math.inf
    for rank, l in enumerate(sorted(tests, key=tests.get)):
        previous = max(previous, min(0., tests[l] + math.log(len(tests)-rank)))
        adjusted[l] = previous
    write("comparison", ["L", "law", "event", "test", "p", "holm_p", "log10_p", "holm_log10_p"],
          [[l, "numeric_finite_age", "no_two", "one_sided_Fisher_field_greater",
            scientific_probability(tests[l]), scientific_probability(adjusted[l]), tests[l]/math.log(10),
            adjusted[l]/math.log(10)] for l in ZERO_COUNT])
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_folder", type=Path)
    values = summarize(parser.parse_args().output_folder)
    for row in values:
        print(*row)
