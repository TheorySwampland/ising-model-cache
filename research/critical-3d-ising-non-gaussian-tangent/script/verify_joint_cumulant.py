"""Exact labeled-slot check of the three-energy cumulant calculation.

This checks the polynomial identity and triangle multiplicities. It does
not test the external Ursell monotonicity theorem or simulate the Ising
model. Coincident physical vertices are allowed by substituting them for
the six formal labels after the identity has been verified.
"""

from collections import Counter
import json


def partitions(items):
    """Enumerate each set partition once, with canonical block order."""
    if not items:
        yield ()
        return
    first, *rest = items
    for tail in partitions(tuple(rest)):
        yield ((first,),) + tail
        for i in range(len(tail)):
            blocks = list(tail)
            blocks[i] = tuple(sorted((first,) + blocks[i]))
            yield tuple(sorted(blocks))


def monomial(blocks):
    return tuple(sorted(tuple(sorted(block)) for block in blocks))


def moment(items):
    return Counter(
        monomial(p)
        for p in partitions(tuple(sorted(items)))
        if all(len(block) % 2 == 0 for block in p)
    )


def multiply(left, right):
    out = Counter()
    for a, ca in left.items():
        for b, cb in right.items():
            out[monomial(a + b)] += ca * cb
    return out


def add_scaled(target, source, coefficient):
    for key, value in source.items():
        target[key] += coefficient * value


def verify():
    slots = tuple(range(6))
    energy = ((0, 1), (2, 3), (4, 5))
    group = {slot: i for i, pair in enumerate(energy) for slot in pair}

    # Expand the ordinary definition of kappa_3 into formal spin cumulants.
    cumulant = moment(slots)
    for pair in energy:
        rest = tuple(x for x in slots if x not in pair)
        add_scaled(cumulant, multiply(moment(pair), moment(rest)), -1)
    disconnected = Counter({(): 1})
    for pair in energy:
        disconnected = multiply(disconnected, moment(pair))
    add_scaled(cumulant, disconnected, 2)
    cumulant = Counter({m: c for m, c in cumulant.items() if c})

    sixth = {m: c for m, c in cumulant.items() if len(m) == 1}
    fourth_pair = {m: c for m, c in cumulant.items() if len(m) == 2}
    triangles = {m: c for m, c in cumulant.items() if len(m) == 3}
    assert len(sixth) == 1 and next(iter(sixth.values())) == 1
    assert len(fourth_pair) == 12 and set(fourth_pair.values()) == {1}
    assert len(triangles) == 8 and set(triangles.values()) == {1}
    assert len(cumulant) == 21
    for triangle in triangles:
        assert all(len(pair) == 2 for pair in triangle)
        assert {tuple(sorted((group[a], group[b]))) for a, b in triangle} == {
            (0, 1), (0, 2), (1, 2)
        }

    # Replacing each negative U4 by its two admissible crossed pairings
    # covers every connected triangle exactly three times.
    lower_cover = Counter()
    for term in fourth_pair:
        pair = next(block for block in term if len(block) == 2)
        four = next(block for block in term if len(block) == 4)
        assert group[pair[0]] != group[pair[1]]
        third_group = ({0, 1, 2} - {group[x] for x in pair}).pop()
        third = tuple(x for x in four if group[x] == third_group)
        remaining = tuple(x for x in four if group[x] != third_group)
        for order in (third, third[::-1]):
            lower_cover[monomial((pair, (remaining[0], order[0]),
                                  (remaining[1], order[1])))] += 1
    assert set(lower_cover) == set(triangles)
    assert set(lower_cover.values()) == {3}

    # Differentiate the two crossed Wick products for energies 0 and 1.
    # Apply the two-term Lebowitz bound to each differentiated G.
    upper_cover = Counter()
    for wick in (((0, 2), (1, 3)), ((0, 3), (1, 2))):
        for differentiated in (0, 1):
            a, b = wick[differentiated]
            fixed = wick[1 - differentiated]
            for c, d in ((4, 5), (5, 4)):
                upper_cover[monomial((fixed, (a, c), (b, d)))] += 1
    assert set(upper_cover) == set(triangles)
    assert set(upper_cover.values()) == {1}

    # Check the partition generator itself independently at this small size.
    all_partitions = tuple(partitions(slots))
    assert len(all_partitions) == len(set(all_partitions)) == 203
    return {
        "six_slot_partitions": 203,
        "surviving_U6_terms": len(sixth),
        "surviving_U4_times_G_terms": len(fourth_pair),
        "connected_triangle_terms": len(triangles),
        "lower_cover_multiplicity": 3,
        "upper_cover_multiplicity": 1,
        "conclusion_given_ursell_signs": "-2*T <= kappa_3 <= T",
        "physical_simulation": False,
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True, indent=2))
