# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Summarize the mandatory magnetic sites exposed by one or more reserve trees."""
import argparse
from collections import defaultdict

import numpy as np

from augmentation_gap_summary import jackknife

LEVELS = (0, 1, 2, 4, -1)


def summarize(paths):
    groups = defaultdict(dict)
    for path in paths:
        data = np.atleast_1d(np.genfromtxt(path, names=True))
        fixed = ('R', 'half', 'beta', 'burn', 'seed')
        if not len(data) or len(data) % len(LEVELS) or any(np.any(data[k] != data[k][0]) for k in fixed):
            raise ValueError(f'incomplete chain in {path}')
        uniform = int(data['ust'][0]) if 'ust' in data.dtype.names else 0
        if uniform not in (0, 1) or ('ust' in data.dtype.names and np.any(data['ust'] != uniform)):
            raise ValueError(f'inconsistent tree law in {path}')
        key = (*[data[k][0] for k in fixed[:-1]], uniform); seed = int(data['seed'][0])
        samples = data.reshape(-1, len(LEVELS))
        monotone = ('red_sites', 'blue_sites', 'common', 'inner', 'red_bound', 'blue_bound')
        if (seed in groups[key] or np.any(samples['trees'] != np.asarray(LEVELS))
                or np.any(samples['sample'] != np.arange(len(samples))[:, None])
                or any(np.any(np.diff(samples[k], axis=1) < 0) for k in monotone)
                or np.any(np.diff(samples['direct'], axis=1)) or np.any(data['inner'] > data['common'])
                or np.any((data['common'] > 0) & (data['direct'] == 0))):
            raise ValueError(f'inconsistent tree coupling in {path}')
        groups[key][seed] = samples
    print('R half beta burn ust chains pairs trees required_sites both inner one_sided direct')
    for key, group in sorted(groups.items()):
        for i, level in enumerate(LEVELS):
            rows = []
            for samples in group.values():
                s = samples[:, i]
                rows.append([len(s), (s['red_sites'] + s['blue_sites']).sum()/2,
                             (s['common'] > 0).sum(), (s['inner'] > 0).sum(),
                             (s['red_bound'] + s['blue_bound']).sum()/2, s['direct'].sum()])
            print(*key, len(rows), sum(x[0] for x in rows), level, *jackknife(rows, lambda x: x[1:]/x[0]))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('chain', nargs='+')
    summarize(parser.parse_args().chain)
