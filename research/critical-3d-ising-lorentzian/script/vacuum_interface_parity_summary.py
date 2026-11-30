# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26,<3"]
# ///
"""Summarize independent terminal-parity draws and their comparison to the original physical labels."""
import argparse
from collections import defaultdict

import numpy as np

from augmentation_gap_summary import jackknife

LEVELS = (-1, 0, 1, 2, 4)


def summarize(paths):
    groups = defaultdict(dict)
    for path in paths:
        data = np.atleast_1d(np.genfromtxt(path, names=True))
        fixed = ('R','half','beta','burn','draws','seed')
        if not len(data) or len(data) % (2*len(LEVELS)) or any(np.any(data[k] != data[k][0]) for k in fixed):
            raise ValueError(f'incomplete chain in {path}')
        samples = data.reshape(-1,2,len(LEVELS)); seed = int(data['seed'][0])
        blocks = int(data['blocks'][0]) if 'blocks' in data.dtype.names else 0
        if blocks not in (0,1) or ('blocks' in data.dtype.names and np.any(data['blocks']!=blocks)):
            raise ValueError(f'inconsistent block projection mode in {path}')
        key = (*[data[k][0] for k in fixed[:-1]], blocks)
        if (seed in groups[key] or np.any(samples['sample'] != np.arange(len(samples))[:,None,None])
                or np.any(samples['collar'] != np.asarray(LEVELS)) or np.any(samples['inner'] != np.arange(2)[None,:,None])
                or np.any(np.diff(samples['actual'],axis=2)) or np.any(np.diff(samples['common'],axis=2))
                or any(np.any(np.diff(samples[k],axis=2)<0) for k in ('native_single','native_odd','native_exact'))
                or np.any(data['native_single']>data['native_odd']) or np.any(data['native_odd']>data['native_exact'])
                or np.any(data['native_exact']>data['actual']) or np.any(data['single']>data['parity'])
                or np.any(data['parity']>data['exact']) or np.any(data['exact']>data['draws'])):
            raise ValueError(f'inconsistent projected parities in {path}')
        groups[key][seed]=samples
    print('R half beta burn draws blocks chains pairs inner collar mean_rank active red_blue_modes singleton extra_odd '
          'extra_exact bound native_minus_bound actual native_gap max_search')
    for key,group in sorted(groups.items()):
        for inside in range(2):
            for j,collar in enumerate(LEVELS):
                rows=[];largest=0
                for samples in group.values():
                    s=samples[:,inside,j];k=s['draws'];bound=s['exact']/k
                    rows.append([len(s),(s['red_rank']+s['blue_rank']).sum()/2,(s['active']/k).sum(),
                                 ((s['red_modes']+s['blue_modes'])/(2*k)).sum(),(s['single']/k).sum(),
                                 ((s['parity']-s['single'])/k).sum(),((s['exact']-s['parity'])/k).sum(),
                                 bound.sum(),(s['native_exact']-bound).sum(),s['actual'].sum(),
                                 (s['actual']-s['native_exact']).sum()])
                    largest=max(largest,int(s['max_search'].max()))
                print(*key,len(rows),sum(x[0] for x in rows),inside,collar,*jackknife(rows,lambda x:x[1:]/x[0]),largest)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('chain',nargs='+')
    summarize(parser.parse_args().chain)
