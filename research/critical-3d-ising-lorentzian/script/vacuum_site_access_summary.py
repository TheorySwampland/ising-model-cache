# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Report geometry-only contact prices for two marked double-vacuum clusters."""
import argparse
from collections import defaultdict

import numpy as np

from augmentation_gap_summary import jackknife


def summarize(paths):
    groups = defaultdict(dict)
    for path in paths:
        chain = np.atleast_1d(np.genfromtxt(path, names=True))
        fixed = ("R", "half", "beta", "burn", "seed")
        if not len(chain) or any(np.any(chain[k] != chain[k][0]) for k in fixed):
            raise ValueError(f"invalid chain in {path}")
        key = tuple(chain[k][0] for k in fixed[:-1]); seed = int(chain['seed'][0])
        if (seed in groups[key] or np.any(chain['sample'] != np.arange(len(chain)))
                or np.any(chain['paid'] > chain['actual_inner']) or np.any(chain['paid'] > chain['narrow'])
                or np.any(chain['actual_inner'] > chain['common']) or np.any(chain['narrow'] > chain['common'])
                or np.any((chain['actual_inner'] > 0) & (chain['actual_any'] == 0))
                or np.any(chain['bridge_best'] > chain['site_best'])
                or np.any((chain['site_best'] > 0) != (chain['narrow'] > 0))
                or not np.allclose(chain['combined'], np.maximum(chain['site_best'], chain['mandatory_union']))):
            raise ValueError(f"inconsistent access statistics in {path}")
        rows = [np.ones(len(chain)), chain['common'], chain['narrow'], chain['common'] > 0,
                chain['narrow'] > 0, chain['paid'] > 0, chain['actual_inner'] > 0, chain['actual_any'],
                chain['bridge_best'], chain['site_best'], chain['mandatory_union'], chain['combined'],
                (chain['red_mandatory'] + chain['blue_mandatory']) / 2]
        groups[key][seed] = [np.sum(column) for column in rows]
    print('R half beta burn chains pairs common narrow meets has_narrow paid direct_inner direct_any '
          'bridge_best site_best mandatory_union combined required_sites narrow_fraction')
    for key, group in sorted(groups.items()):
        rows = list(group.values())
        def measure(row):
            fraction = row[2] / row[1] if row[1] else 0.0
            return np.r_[row[1:]/row[0], fraction]
        print(*key, len(rows), int(sum(row[0] for row in rows)), *jackknife(rows, measure))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('chain', nargs='+')
    summarize(parser.parse_args().chain)
