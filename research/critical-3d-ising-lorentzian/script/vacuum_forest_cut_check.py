"""Compare the one- and two-bridge forest coefficients with direct tree-and-chord enumeration."""
from collections import Counter
from itertools import combinations, product


def connected(vertices, edges, chosen):
    remaining = set(vertices)
    frontier = [min(remaining)]
    remaining.remove(frontier[0])
    for v in frontier:
        for i, (a, b) in enumerate(edges):
            if chosen & (1 << i) and v in (a, b):
                u = a ^ b ^ v
                if u in remaining:
                    remaining.remove(u)
                    frontier.append(u)
    return not remaining


def tree_masks(vertices, edges):
    local = [i for i, (u, v) in enumerate(edges) if u in vertices and v in vertices]
    for subset in combinations(local, len(vertices)-1):
        mask = sum(1 << i for i in subset)
        if connected(vertices, edges, mask):
            yield mask


def reaches_b(edges, mask):
    reached = {0}
    queue = [0]
    for u in queue:
        for i, (v, w) in enumerate(edges):
            if not mask & (1 << i) or u not in (v, w):
                continue
            x = u ^ v ^ w
            if x not in reached:
                reached.add(x)
                queue.append(x)
    return 1 in reached


def verify_two_reserve_trees(n, edges, trees):
    m = len(edges); full = (1 << m)-1
    parities = []
    for mask in range(1 << m):
        boundary = 0
        for i,(a,b) in enumerate(edges):
            if mask & (1 << i):
                boundary ^= (1 << a)|(1 << b)
        if boundary == 3:
            parities.append(mask)
    intersections = Counter(s & t for s in trees for t in trees)
    observed = [0] * (1 << m)
    for reserve, count in intersections.items():
        for mask in parities:
            observed[full ^ (reserve|mask)] += count
    for i in range(m):
        for mask in range(1 << m):
            if not mask & (1 << i):
                observed[mask] += observed[mask | (1 << i)]
    avoid = []
    for mask in range(1 << m):
        includes = sum(t & mask == mask for t in trees)
        avoid.append((-1)**mask.bit_count() * includes**2)
    for i in range(m):
        for mask in range(1 << m):
            if mask & (1 << i):
                avoid[mask] += avoid[mask ^ (1 << i)]
    for missing in range(1 << m):
        components = [{v} for v in range(n)]
        for i,(u,v) in enumerate(edges):
            if missing & (1 << i):
                continue
            left = next(c for c in components if u in c)
            right = next(c for c in components if v in c)
            if left is not right:
                components.remove(right); left.update(right)
        rank = missing.bit_count()-len(components)+1
        count = len(parities) >> rank if any({0,1} <= c for c in components) else 0
        assert observed[missing] == count * avoid[missing]


def verify(n, edges):
    vertices = set(range(n)); full = (1 << len(edges))-1
    if not connected(vertices, edges, full):
        return 0
    trees = list(tree_masks(vertices, edges))
    expected, observed = Counter(), Counter()
    for tree in trees:
        chords = full ^ tree
        open_chords = chords
        while True:
            cover = tree | open_chords
            gates = [i for i in range(len(edges)) if tree & (1 << i) and not reaches_b(edges, cover ^ (1 << i))]
            observed.update((e,) for e in gates)
            observed.update(combinations(gates, 2))
            if not open_chords:
                break
            open_chords = (open_chords-1) & chords
    rank = len(edges)-n+1
    for j in (1, 2):
        for internal in product(range(j+1), repeat=n-2):
            labels = (0,j,*internal)
            blocks = [{v for v in vertices if labels[v] == k} for k in range(j+1)]
            if not all(blocks):
                continue
            forests = 1
            for block in blocks:
                forests *= sum(1 for _ in tree_masks(block, edges))
            if not forests:
                continue
            between = [(i, *sorted((labels[u],labels[v]))) for i,(u,v) in enumerate(edges) if labels[u]!=labels[v]]
            weight = forests * (1 << (rank+j-len(between)))
            options = [[i for i,left,right in between if left == k and right == k+1] for k in range(j)]
            for path in product(*options):
                expected[tuple(sorted(path))] += weight
    assert expected == observed, (n, edges, expected, observed)
    verify_two_reserve_trees(n, edges, trees)
    return len(trees) * (1 << rank)


if __name__ == '__main__':
    k4 = list(combinations(range(4),2)); graphs = 0; configurations = 0
    for mask in range(1 << len(k4)):
        count = verify(4, [e for i,e in enumerate(k4) if mask & (1 << i)])
        graphs += bool(count); configurations += count
    for n,edges in [(5,list(combinations(range(5),2))),
                    (6,[(0,2),(2,3),(3,0),(3,4),(4,1),(1,5),(5,4)]),
                    (6,[(0,2),(0,3),(2,4),(3,4),(2,5),(3,5),(4,1),(5,1)])]:
        configurations += verify(n,edges); graphs += 1
    print(f'{graphs} connected graphs; all one- and two-edge forest coefficients match {configurations} tree-and-chord records; all two-tree absence probabilities match')
