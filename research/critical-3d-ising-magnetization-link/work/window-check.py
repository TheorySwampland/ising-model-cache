# /// script
# requires-python = ">=3.10"
# dependencies = ["networkx>=3,<4"]
# ///
"""Cross-check the window statistic with a different cycle basis and an oblique diagram."""
import itertools
import random
import subprocess
import sys

import networkx as nx

SIDE = 9
POINTS = [(x,y,z) for z,y,x in itertools.product(range(SIDE),repeat=3)]
EDGES = []
for point in POINTS:
    for axis in range(3):
        dest = list(point)
        dest[axis] += 1
        if dest[axis] < SIDE:
            EDGES.append((point,tuple(dest)))
EDGE_ID = {e:i for i,e in enumerate(EDGES)}


def unit_faces():
    faces = []
    for v in POINTS:
        for a,b in itertools.combinations(range(3),2):
            if v[a]+1 == SIDE or v[b]+1 == SIDE:
                continue
            u,w,far = list(v),list(v),list(v)
            u[a] += 1; w[b] += 1; far[a] += 1; far[b] += 1
            edges = [(v,tuple(u)),(v,tuple(w)),(tuple(w),tuple(far)),(tuple(u),tuple(far))]
            faces.append(sum(1 << EDGE_ID[e] for e in edges))
    return faces


def tunnel_count(cycles,faces):
    covered = 0
    for cycle in cycles:
        covered |= sum(1 << edge for edge in cycle)
    pivots = {}
    for face in faces:
        if face & covered != face:
            continue
        while face:
            pivot = face.bit_length()-1
            if pivot not in pivots:
                pivots[pivot] = face
                break
            face ^= pivots[pivot]
    return len(cycles)-len(pivots)


def projection(point):
    x,y,z = point
    return (47*x-17*z,47*y-29*z)


def oriented_edge(e):
    a,b = e
    x,y = projection(a)
    u,v = projection(b)
    return x,y,u-x,v-y,a[2],b[2]-a[2]


def over_mask(source, diagram):
    x,y,dx,dy,z,dz = source
    mask = 0
    for j,(u,v,du,dv,h,dh) in enumerate(diagram):
        det = dx*dv-dy*du
        if det == 0:
            continue
        a = (u-x)*dv-(v-y)*du
        b = (u-x)*dy-(v-y)*dx
        if det < 0:
            det,a,b = -det,-a,-b
        if 0 < a < det and 0 < b < det and (z-h)*det+a*dz-b*dh > 0:
            mask |= 1 << j
    return mask


def basis(vertices):
    graph = nx.Graph()
    graph.add_edges_from((a,b) for a,b in EDGES if a in vertices and b in vertices)
    result = []
    for component in nx.biconnected_components(graph):
        if len(component) < 3 or max(max(v)-min(v) for v in zip(*component)) < 7:
            continue
        for cycle in nx.cycle_basis(graph.subgraph(component)):
            result.append([EDGE_ID[tuple(sorted((a,b)))] for a,b in zip(cycle,cycle[1:]+cycle[:1])])
    return result


def reference(plus,minus,diagram,faces):
    left,right = basis(plus),basis(minus)
    targets = [sum(1 << e for e in cycle) for cycle in right]
    pivots = {}
    for cycle in left:
        mask = 0
        for e in cycle:
            mask ^= diagram[e]
        column = sum(((mask & target).bit_count()%2) << j for j,target in enumerate(targets))
        while column:
            pivot = column.bit_length()-1
            if pivot not in pivots:
                pivots[pivot] = column
                break
            column ^= pivots[pivot]
    tunnels = (tunnel_count(left,faces),tunnel_count(right,faces)) if left and right else (-1,-1)
    return len(left),len(right),len(pivots),*tunnels


def rectangle(a,range_a,b,range_b,c,height):
    ring = set()
    for x in range(range_a[0],range_a[1]+1):
        for y in range(range_b[0],range_b[1]+1):
            if x in range_a or y in range_b:
                ring.add(tuple({a:x,b:y,c:height}[k] for k in range(3)))
    return ring


def fixtures():
    pos = rectangle(0,(0,7),1,(0,5),2,3)
    linked = rectangle(1,(2,8),2,(0,7),0,3)
    parallel = rectangle(0,(0,7),1,(0,5),2,6)
    tail = rectangle(0,(0,2),1,(0,2),2,3) | {(i,0,3) for i in range(3,9)}
    plate = {(x,y,3) for x in range(8) for y in range(6)}
    solid = {(x,y,z) for x in range(8) for y in range(4) for z in range(3)}
    cases = [(pos,parallel,(1,1,0,1,1)), (pos-{(0,0,3)},linked,(0,1,0,-1,-1)),
             (tail,parallel,(0,1,0,-1,-1)), (plate,parallel,(35,1,0,0,1)), (solid,parallel,None)]
    for axes in itertools.permutations(range(3)):
        for flip in (False,True):
            def transform(points):
                return {tuple(8-p[i] if flip and j == 0 else p[i] for j,i in enumerate(axes)) for p in points}
            cases.append((transform(pos),transform(linked),(1,1,1,1,1)))
    rng = random.Random(5033809)
    for probability,empty in [(0.50,0.0),(0.44,0.06),(0.57,0.0),(0.36,0.22)]:
        for _ in range(4):
            p,n = set(),set()
            for v in POINTS:
                u = rng.random()
                if u < probability:
                    p.add(v)
                elif u >= probability+empty:
                    n.add(v)
            cases.append((p,n,None))
    return cases


if __name__ == "__main__":
    cases = fixtures()
    patterns = []
    for plus,minus,_ in cases:
        assert not plus & minus
        patterns.append("".join("+" if v in plus else "-" if v in minus else "." for v in POINTS))
    measured = subprocess.check_output([sys.argv[1],"--classify-tunnels"],text=True,input="\n".join(patterns)+"\n")
    triples = [tuple(map(int,s.split(","))) for s in measured.splitlines()]
    assert len(triples) == len(cases)
    edges = [oriented_edge(e) for e in EDGES]
    diagram = [over_mask(e,edges) for e in edges]
    faces = unit_faces()
    for (plus,minus,expected),found in zip(cases,triples):
        independent = reference(plus,minus,diagram,faces)
        assert independent == found, (independent,found)
        assert expected is None or expected == found, (expected,found)
    assert max(min(t[:2]) for t in triples) > 64
    assert max(t[2] for t in triples) >= 2
    print(f"{len(triples)} exact matches; largest smaller basis {max(min(t[:2]) for t in triples)}, largest pairing rank {max(t[2] for t in triples)}")
