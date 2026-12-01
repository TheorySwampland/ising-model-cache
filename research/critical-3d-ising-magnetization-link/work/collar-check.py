# /// script
# requires-python = ">=3.10"
# dependencies = ["networkx>=3,<4"]
# ///
"""Check persistent ranks against graph cycles and face boundaries in full edge coordinates."""
import itertools
import math
import random
import runpy
import subprocess
import sys
from pathlib import Path

import networkx as nx
GRAPH=runpy.run_path(str(Path(__file__).with_name("window-check.py")))
POINTS=GRAPH["POINTS"]
FACES=GRAPH["unit_faces"]()
FINE=[(x,y,z) for z,y,x in itertools.product(range(-2,19),repeat=3)]
OFFSETS=[(x,y,z) for x,y,z in itertools.product(range(-2,3),repeat=3) if abs(x)+abs(y)+abs(z)<=2]


def add(pivots,row):
    while row:
        p=row.bit_length()-1
        if p not in pivots:
            pivots[p]=row
            return
        row^=pivots[p]


def reference(fine):
    sets=[[set() for _ in range(5)] for _ in range(2)]
    interface=[0,0]
    for x,y,z in POINTS:
        neighborhoods=[[fine[(2*x+i,2*y+j,2*z+k)] for i,j,k in OFFSETS if abs(i)+abs(j)+abs(k)<=r]
                       for r in (1,2)]
        center=fine[(2*x,2*y,2*z)]
        for r,neighbor in enumerate(neighborhoods):
            interface[r]+=min(neighbor)<0<max(neighbor)
        for color,sign in enumerate((-1,1)):
            chosen=[all(sign*v>0 for v in neighborhoods[1]),all(sign*v>0 for v in neighborhoods[0]),
                    sign*center>0,any(sign*v>0 for v in neighborhoods[0]),any(sign*v>0 for v in neighborhoods[1])]
            for stage,keep in enumerate(chosen):
                if keep: sets[color][stage].add((x,y,z))
    answer=[]
    relaxed_half=[]; relaxed_inner=[]
    for stages in sets:
        cycles=[[sum(1<<e for e in cycle) for cycle in GRAPH["basis"](vertices)] for vertices in stages]
        base_edges=0
        for z in cycles[2]: base_edges|=z
        small=nx.Graph()
        for i,(u,v) in enumerate(GRAPH["EDGES"]):
            if base_edges>>i & 1 and u in stages[1] and v in stages[1]: small.add_edge(u,v)
        inherited=[sum(1<<GRAPH["EDGE_ID"][tuple(sorted((u,v)))] for u,v in zip(c,c[1:]+c[:1]))
                   for c in nx.cycle_basis(small)]
        for b in range(5):
            covered=0
            for loop in cycles[b]: covered|=loop
            boundaries={}
            for f in FACES:
                if f&covered==f: add(boundaries,f)
            for a in range(b+1):
                combined=boundaries.copy()
                for z in cycles[a]: add(combined,z)
                answer.append(len(combined)-len(boundaries))
            if b in (2,3):
                combined=boundaries.copy()
                for z in inherited: add(combined,z)
                (relaxed_half if b==3 else relaxed_inner).append(len(combined)-len(boundaries))
    core="".join("+" if v in sets[1][1] else "-" if v in sets[0][1] else "." for v in POINTS)
    return tuple(answer+interface+relaxed_half+relaxed_inner),core


def fixtures():
    def cylinder(test):
        return {q:(1 if test(max(abs(q[0]-8),abs(q[1]-8)),q[2]) else -1) for q in FINE}
    samples=[cylinder(lambda d,z:d>=4),cylinder(lambda d,z:d>=1),cylinder(lambda d,z:d==8),
             cylinder(lambda d,z:d>=4 or z==8),cylinder(lambda d,z:d<=2 or d>=6)]
    samples.append(cylinder(lambda d,z:3<=d<=8 and abs(z-8)<=2))
    rng=random.Random(9370231)
    samples.extend([{q:-v for q,v in sample.items()} for sample in list(samples)])
    for _ in range(3):
        samples.append({q:rng.choice([-1,-1,0,1,1]) for q in FINE})
    for _ in range(3):
        phases=[rng.uniform(0,2*math.pi) for _ in range(4)]
        samples.append({(x,y,z):1 if math.sin(0.43*x+phases[0])+math.cos(0.39*y+phases[1])
                        +math.sin(0.46*z+phases[2])+0.8*math.cos(0.31*(x-y+z)+phases[3])>0 else -1
                        for x,y,z in FINE})
    return samples


if __name__=="__main__":
    samples=fixtures()
    lines=["".join("+" if sample[q]>0 else "-" if sample[q]<0 else "." for q in FINE) for sample in samples]
    triples=subprocess.check_output([sys.argv[1],"--classify-detail"],text=True,input="\n".join(lines)+"\n")
    found=[tuple(map(int,s.split(","))) for s in triples.splitlines()]
    assert len(found)==len(samples)
    cores=[]
    for k,(sample,result) in enumerate(zip(samples,found)):
        expected,core=reference(sample)
        assert result[:-1]==expected,(k,result,expected)
        cores.append(core)
    ranks=subprocess.check_output([sys.argv[2],"--classify"],text=True,input="\n".join(cores)+"\n")
    assert [int(row.split(",")[-1]) for row in ranks.splitlines()]==[t[-1] for t in found]
    def pos(k,a,b):
        return found[k][15+b*(b+1)//2+a]
    assert pos(0,0,4)==1                          # Thick annulus survives both sides.
    assert (pos(1,1,2),pos(1,2,3))==(1,0)        # Dilation fills its narrow bore.
    assert (pos(2,1,2),pos(2,2,3))==(0,1)        # Erosion cuts its thin material.
    assert pos(3,1,1)>0 and pos(3,1,2)==0        # Removing a septum creates a hole.
    assert pos(4,1,3)==1 and found[4][7]==1       # Both nested colors have a surviving hole.
    assert pos(5,1,3)==0 and found[5][33]==1       # Shortened ring still maps to a base tunnel.
    print(len(found),"complete filtration matches including both colors, wall and aperture fixtures")
