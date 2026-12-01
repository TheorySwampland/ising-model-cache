# /// script
# dependencies = ["numpy"]
# ///
"""All displacement orbits of the exact conditional FK estimator, via large-cluster FFT."""
import os
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","VECLIB_MAXIMUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
import itertools
import sys
import subprocess
import tempfile
from pathlib import Path
import numpy as np
PLAN=[(16,1536,24,16,12),(24,2048,24,16,16),(32,3072,24,16,16)]
def setup(l):
    n=l**3;axes=np.indices((l,l,l),dtype=np.int16).reshape(3,n)
    coord=np.minimum(axes,l-axes).T.copy();coord.sort(axis=1)
    keys=[(i,j,k) for k in range(l//2+1) for j in range(k+1) for i in range(j+1)]
    lookup=np.empty((l,l,l),dtype=np.int16)
    for k,t in enumerate(keys):
        for a,b,c in set(itertools.permutations(t)):lookup[a,b,c]=k
    orb=lookup[tuple(coord.T)];mult=np.bincount(orb,minlength=len(keys))
    return axes,keys,lookup,orb,mult
def sample(labels,l,geometry,cut=56):
    axes,keys,lookup,orb,mult=geometry;n=len(labels);shape=(l,)*3
    sizes=np.bincount(labels,minlength=n);frac=sizes/n;s2=frac@frac;s4=(frac**2)@(frac**2)
    D=len(keys);counts=np.zeros(D);weighted=np.zeros(D)
    order=np.argsort(labels,kind='stable');ss=sizes[labels[order]]
    begin=np.cumsum(sizes)-sizes;rank=np.arange(n)-begin[labels[order]]
    small=(ss<=cut);counts[0]+=small.sum();weighted[0]+=(ss[small].astype(float)**2).sum()/n**2
    for h in range(1,cut):
        mask=small&(rank+h<ss);ii=np.flatnonzero(mask)
        if not ii.size:break
        diff=np.abs(axes[:,order[ii]]-axes[:,order[ii+h]]);diff=np.minimum(diff,l-diff)
        o=lookup[tuple(diff)];counts+=2*np.bincount(o,minlength=D)
        weighted+=2*np.bincount(o,weights=(ss[ii]/n)**2,minlength=D)
    power=np.zeros((l,l,l//2+1));weighted_power=np.zeros_like(power)
    for cluster in np.flatnonzero(sizes>cut):
        a=np.fft.rfftn((labels==cluster).reshape(shape));q=np.abs(a)**2
        power+=q;weighted_power+=q*frac[cluster]**2
    def orbit_fourier(p):
        return np.bincount(orb,weights=np.fft.irfftn(p,s=shape,axes=(0,1,2)).ravel(),minlength=D)
    same=(counts+orbit_fourier(power))/(n*mult)
    same_sq=(weighted+orbit_fourier(weighted_power))/(n*mult)
    world=orbit_fourier(np.abs(np.fft.rfftn(frac[labels].reshape(shape)))**2)/(n*mult)
    distinct=2*(world-same_sq)
    assert max(abs(same@mult/n-s2),abs(same[0]-1),abs(same_sq@mult/n-s4),abs(distinct[0]))<2e-11
    assert np.min(distinct)>-1e-12
    return np.r_[s2,3*s2**2-2*s4,same[1],np.stack((same[1:],s2*same[1:],distinct[1:]),axis=1).ravel()]
def run(native,directory,l,burn,nb,ns,stride):
    geo=setup(l);n=l**3
    for ch in range(4):
        path=directory/f'spectrum-{l}-{ch}.txt'
        with tempfile.TemporaryFile() as snapshots,path.open('w') as f:
            subprocess.run([str(native),'snap',str(l),str(ch),str(burn),str(nb*ns),str(stride)],stdout=snapshots,check=True)
            snapshots.seek(0)
            f.write(f'F,{l},{ch},{burn},{nb},{ns},{stride}\n')
            for t in geo[1][1:]:f.write('D,'+','.join(map(str,t))+'\n')
            for b in range(nb):
                vals=[]
                for _ in range(ns):
                    raw=snapshots.read(2*n)
                    if len(raw)!=2*n:raise RuntimeError('incomplete true FK snapshot')
                    vals.append(sample(np.frombuffer(raw,dtype=np.uint16),l,geo))
                f.write('B,'+str(b)+','+','.join(map(str,np.mean(vals,axis=0)))+'\n')
if __name__=='__main__':
    native=Path(sys.argv[1]).resolve();directory=Path(sys.argv[2])
    for spec in PLAN:run(native,directory,*spec)
