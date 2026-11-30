# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Compare positive two-arm site prices with the earlier bypass-bridge prices."""
import argparse
from collections import defaultdict

import numpy as np

from augmentation_gap_summary import jackknife


def summarize(paths):
    groups = defaultdict(dict)
    fixed = ('R', 'half', 'beta', 'burn', 'seed')
    for path in paths:
        data = np.atleast_1d(np.genfromtxt(path, names=True))
        if not len(data) or any(np.any(data[k] != data[k][0]) for k in fixed):
            raise ValueError(f'inconsistent chain in {path}')
        group = groups[tuple(data[k][0] for k in fixed[:-1])]
        seed = int(data['seed'][0])
        ordered = [('narrow', 'eligible'), ('eligible', 'trails'), ('actual', 'trails'),
                   ('trails', 'common'), ('visit', 'actual'), ('visit', 'eligible'),
                   ('narrow_best', 'best'), ('best', 'expected'), ('expected', 'eligible')]
        if (seed in group or not np.array_equal(data['sample'], np.arange(len(data)))
                or any(np.any(data[x] > data[y]+1e-10) for x, y in ordered)
                or np.any((data['best'] > 0) != (data['eligible'] > 0))
                or np.any((data['narrow_best'] > 0) != (data['narrow'] > 0))
                or np.any(data['rank_sum'] > 32*data['trails']) or np.any(data['best'] > 1)):
            raise ValueError(f'inconsistent paid visits in {path}')
        columns = [data[k] for k in ('common', 'trails', 'eligible', 'narrow')]
        columns += [data[k] > 0 for k in ('trails', 'eligible', 'narrow')]
        columns += [data['best'], data['narrow_best'], data['expected'], data['visit']-data['expected'],
                    data['visit'] > 0, data['actual'] > 0, data['rank_sum']]
        group[seed] = [len(data), *(x.sum() for x in columns)]
    print('R half beta burn chains pairs common trails eligible narrow has_trails has_eligible has_narrow '
          'best narrow_best expected visit_minus_expected paid actual rank_per_trail')
    for key, group in sorted(groups.items()):
        rows = list(group.values())
        def measure(x):
            return np.r_[x[1:-1]/x[0], x[-1]/x[2] if x[2] else 0]
        print(*key, len(rows), sum(row[0] for row in rows), *jackknife(rows, measure))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('chain', nargs='+')
    summarize(parser.parse_args().chain)
