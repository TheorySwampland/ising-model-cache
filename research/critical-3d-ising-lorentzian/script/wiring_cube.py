"""Verify the edge-disjoint tree certificate for the cubic Ising parity completion."""

edges = [(v,v+d) for v in range(27) for d in (1,3,9) if (v//d)%3 < 2]
first = 0x1e9128b1a69d9c
second = 0x216ed34e596262


def verify(mask):
    assert mask.bit_length() <= len(edges) and mask.bit_count() == 26
    connected = {0}
    while True:
        old = len(connected)
        for i,(x,y) in enumerate(edges):
            if mask & (1 << i) and (x in connected or y in connected):
                connected.update((x,y))
        if len(connected) == old:
            break
    assert len(connected) == 27


if __name__ == "__main__":
    assert len(edges) == 54 and first & second == 0
    verify(first)
    verify(second)
    print("Two disjoint spanning trees verified on 27 vertices and 54 bonds.")
