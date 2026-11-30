# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Measure the extra physical and certified connections carried by neutral components."""
import argparse
from collections import defaultdict

import numpy as np

from augmentation_gap_summary import jackknife
from vacuum_interface_parity_summary import LEVELS


def summarize(paths):
    groups = defaultdict(dict)
    fixed = ('R', 'half', 'beta', 'burn', 'draws', 'seed')
    for path in paths:
        data = np.atleast_1d(np.genfromtxt(path, names=True))
        if (not len(data) or len(data) % (2*len(LEVELS)) or np.any(data['blocks'] != 1)
                or any(np.any(data[k] != data[k][0]) for k in fixed)):
            raise ValueError(f'incomplete relay chain in {path}')
        samples = data.reshape(-1, 2, len(LEVELS))
        group = groups[tuple(data[k][0] for k in fixed[:-1])]
        seed = int(data['seed'][0])
        ordered = [('actual', 'actual_relay'), ('native_exact', 'native_relay'), ('native_relay', 'actual_relay'),
                   ('native_single', 'native_triple'), ('native_triple', 'native_relay'), ('native_wired', 'native_relay'),
                   ('single', 'triple'), ('triple', 'relay'), ('wired', 'relay'), ('exact', 'relay'), ('relay', 'draws')]
        if (seed in group or np.any(samples['sample'] != np.arange(len(samples))[:, None, None])
                or np.any(samples['collar'] != np.asarray(LEVELS))
                or np.any(samples['inner'] != np.arange(2)[None, :, None])
                or np.any(np.diff(samples['actual_relay'], axis=2)) or np.any(np.diff(samples['native_relay'], axis=2)<0)
                or any(np.any(data[x] > data[y]) for x, y in ordered)):
            raise ValueError(f'inconsistent relay observations in {path}')
        group[seed] = samples
    print('R half beta burn draws chains pairs inner collar direct bound extra_over_direct triple_over_single '
          'above_triple above_wire physical extra_physical native_gain unpaid')
    for key, group in sorted(groups.items()):
        for inside in range(2):
            for j, collar in enumerate(LEVELS):
                rows = []
                for sample in group.values():
                    s = sample[:, inside, j]
                    k = s['draws']
                    columns = [s['exact']/k, s['relay']/k, (s['relay']-s['exact'])/k,
                               (s['triple']-s['single'])/k, (s['relay']-s['triple'])/k,
                               (s['relay']-s['wired'])/k, s['actual_relay'], s['actual_relay']-s['actual'],
                               s['native_relay']-s['native_exact'], s['actual_relay']-s['native_relay']]
                    rows.append([len(s), *(x.sum() for x in columns)])
                print(*key, len(rows), sum(x[0] for x in rows), inside, collar, *jackknife(rows, lambda x: x[1:]/x[0]))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('chain', nargs='+')
    summarize(parser.parse_args().chain)
