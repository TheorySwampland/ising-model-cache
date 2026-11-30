# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Classify unavoidable intersections into common singletons, incompatible two-site cuts, and larger cuts."""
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
        if not len(data) or len(data) % (2*len(LEVELS)) or any(np.any(data[k] != data[k][0]) for k in fixed):
            raise ValueError(f'incomplete chain in {path}')
        key = tuple(data[k][0] for k in fixed[:-1]); seed = int(data['seed'][0])
        samples = data.reshape(-1, len(LEVELS), 2)
        if (seed in groups[key] or np.any(samples['trees'] != np.asarray(LEVELS)[None,:,None])
                or np.any(samples['inner'] != np.arange(2))
                or np.any(samples['sample'] != np.arange(len(samples))[:,None,None])
                or any(np.any(np.diff(samples[k], axis=1) < 0) for k in ('singleton','binary','forced'))
                or np.any(np.diff(samples['shared_routes'], axis=1) > 0) or np.any(np.diff(samples['actual'], axis=1))
                or any(np.any(samples[k][:,:,1] > samples[k][:,:,0]) for k in ('singleton','binary','forced','actual','shared_routes'))
                or np.any(data['singleton'] > data['binary']) or np.any(data['binary'] > data['forced'])
                or np.any(data['forced'] > data['actual'])):
            raise ValueError(f'inconsistent path and cut certificates in {path}')
        groups[key][seed] = samples
    print('R half beta burn chains pairs trees inner shared_routes shared_positive singleton pair_only higher_only forced actual missing max_search')
    for key,group in sorted(groups.items()):
        for j,level in enumerate(LEVELS):
            for inside in range(2):
                rows = []; largest = 0
                for samples in group.values():
                    s = samples[:,j,inside]
                    rows.append([len(s),s['shared_routes'].sum(),(s['shared_routes']>0).sum(),s['singleton'].sum(),
                                 (s['binary']-s['singleton']).sum(),(s['forced']-s['binary']).sum(),
                                 s['forced'].sum(),s['actual'].sum(),(s['actual']-s['forced']).sum()])
                    largest = max(largest,int(s['searches'].max()))
                print(*key,len(rows),sum(x[0] for x in rows),level,inside,*jackknife(rows,lambda x:x[1:]/x[0]),largest)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('chain',nargs='+')
    summarize(parser.parse_args().chain)
