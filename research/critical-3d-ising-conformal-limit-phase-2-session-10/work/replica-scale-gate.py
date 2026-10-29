#!/usr/bin/env python3
"""Exact covered-cell LP certificate for a two-source Ising kurtosis gate.

Run with Python's standard library only:
  UV_CACHE_DIR=/tmp/session10-uv-cache uv run --no-project python \
      replica-scale-gate.py --output replica-scale-gate.json

Replay a saved certificate, without cell search:
  UV_CACHE_DIR=/tmp/session10-uv-cache uv run --no-project python \
      replica-scale-gate.py --verify replica-scale-gate.json

Every number that enters a proof is a fractions.Fraction.  No numerical LP
solver is used.  The search solves only two-dimensional affine programs;
the saved nonnegative duals certify the associated replica moment LP.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
import json
from math import comb
from pathlib import Path


Poly = dict[tuple[int, int], F]
Box = tuple[tuple[F, F], tuple[F, F]]
Row = tuple[F, F, F]  # a*r + b*s + c >= 0

BASELINE = "c2dee357a8aec69ab20467a588e44bd14622b964"
DOMAIN: Box = ((F(1, 5), F(1)), (F(1, 25), F(1)))
ALPHA = F(6, 5)
TARGET = F(1)


def clean(p: Poly) -> Poly:
    return {k: v for k, v in p.items() if v}


def add(p: Poly, q: Poly) -> Poly:
    out = p.copy()
    for k, v in q.items():
        out[k] = out.get(k, F(0)) + v
    return clean(out)


def scale(a: F, p: Poly) -> Poly:
    return clean({k: a * v for k, v in p.items()})


def mul(p: Poly, q: Poly) -> Poly:
    out: Poly = {}
    for (i, j), a in p.items():
        for (k, l), b in q.items():
            key = (i + k, j + l)
            out[key] = out.get(key, F(0)) + a * b
    return clean(out)


def gate_polynomial() -> Poly:
    v1 = {(0, 0): F(2), (1, 0): F(2)}
    m1 = scale(F(4), v1)
    v2 = {(0, 0): F(3), (1, 0): F(4), (0, 1): F(2)}
    m2 = add(scale(F(10), v2), {(0, 0): F(-9)})
    return add(scale(ALPHA, mul(m1, mul(v2, v2))),
               scale(F(-1), mul(m2, mul(v1, v1))))


def shift(p: Poly, center: tuple[F, F]) -> Poly:
    """Exact coefficients of p(center + x)."""
    out: Poly = {}
    cr, cs = center
    for (i, j), a in p.items():
        for k in range(i + 1):
            for l in range(j + 1):
                key = (k, l)
                term = a * comb(i, k) * comb(j, l) * cr ** (i-k) * cs ** (j-l)
                out[key] = out.get(key, F(0)) + term
    return clean(out)


def affine_envelope(p: Poly, box: Box) -> tuple[Row, F]:
    center = tuple((lo + hi) / 2 for lo, hi in box)
    half = tuple((hi - lo) / 2 for lo, hi in box)
    q = shift(p, center)
    ar, ass = q.get((1, 0), F(0)), q.get((0, 1), F(0))
    constant = q.get((0, 0), F(0)) - ar * center[0] - ass * center[1]
    error = sum((abs(a) * half[0] ** i * half[1] ** j
                 for (i, j), a in q.items() if i + j >= 2), F(0))
    return (ar, ass, constant), error


def cell_rows(box: Box) -> list[Row]:
    (lr, ur), (ls, us) = box
    cr = (lr + ur) / 2
    return [(F(1), F(0), -lr), (F(-1), F(0), ur),
            (F(0), F(1), -ls), (F(0), F(-1), us),
            (-2 * cr, F(1), cr * cr)]


def value(row: Row, point: tuple[F, F]) -> F:
    return row[0] * point[0] + row[1] * point[1] + row[2]


def intersection(a: Row, b: Row) -> tuple[F, F] | None:
    det = a[0] * b[1] - a[1] * b[0]
    if not det:
        return None
    return ((a[1] * b[2] - a[2] * b[1]) / det,
            (a[2] * b[0] - a[0] * b[2]) / det)


def affine_minimum_dual(objective: Row, rows: list[Row]) -> tuple[F, list[F]]:
    """Find a feasible vertex and its nonnegative exact normal-cone dual."""
    candidates = []
    for i, j in combinations(range(len(rows)), 2):
        point = intersection(rows[i], rows[j])
        if point is not None and all(value(g, point) >= 0 for g in rows):
            candidates.append((value(objective, point), point))
    if not candidates:
        raise ArithmeticError("No feasible vertex; exclusion should have been caught.")
    optimum, point = min(candidates)
    active = [i for i, row in enumerate(rows) if value(row, point) == 0]
    for i, j in combinations(active, 2):
        a, b = rows[i], rows[j]
        det = a[0] * b[1] - b[0] * a[1]
        if not det:
            continue
        li = (objective[0] * b[1] - b[0] * objective[1]) / det
        lj = (a[0] * objective[1] - objective[0] * a[1]) / det
        if li >= 0 and lj >= 0:
            dual = [F(0)] * len(rows)
            dual[i], dual[j] = li, lj
            assert objective[2] - sum((d * g[2] for d, g in zip(dual, rows)), F(0)) == optimum
            return optimum, dual
    raise ArithmeticError("The exact bounded LP has no recovered two-row dual.")


def split(box: Box) -> list[Box]:
    (lr, ur), (ls, us) = box
    mr, ms = (lr + ur) / 2, (ls + us) / 2
    return [((lr, mr), (ls, ms)), ((lr, mr), (ms, us)),
            ((mr, ur), (ls, ms)), ((mr, ur), (ms, us))]


def serial(values) -> list[str]:
    return [str(x) for x in values]


def search(p: Poly, box: Box, depth: int = 0) -> dict:
    rows = cell_rows(box)
    cr = sum(box[0], F(0)) / 2
    maximum_last_row = value(rows[4], (box[0][0], box[1][1]))
    if maximum_last_row < 0:
        # g_5 + 2*c_r*g_1 + g_4 is the strictly negative constant below.
        dual = [2 * cr, F(0), F(0), F(1), F(1)]
        return {"kind": "excluded", "dual": serial(dual),
                "constant": str(maximum_last_row)}
    affine, error = affine_envelope(p, box)
    minimum, dual = affine_minimum_dual(affine, rows)
    lower = minimum - error
    if lower >= TARGET:
        return {"kind": "lower", "affine": serial(affine),
                "error": str(error), "dual": serial(dual), "lower": str(lower)}
    if depth >= 12:
        raise ArithmeticError(f"Unresolved cell at depth {depth}: {box}; lower={lower}")
    return {"kind": "split", "children": [search(p, child, depth + 1) for child in split(box)]}


def check_linear_identity(coefficients: list[F], rows: list[Row], wanted: Row) -> None:
    assert len(coefficients) == len(rows) and all(x >= 0 for x in coefficients)
    actual = tuple(sum((a * row[j] for a, row in zip(coefficients, rows)), F(0)) for j in range(3))
    assert actual == wanted, (actual, wanted)


def replay_node(node: dict, p: Poly, box: Box, counters: Counter,
                lowers: list[F], errors: list[F], depth: int = 0) -> None:
    """Check cover, affine Taylor bound and every dual identity independently of search."""
    counters["max_depth"] = max(counters["max_depth"], depth)
    kind = node["kind"]
    if kind == "split":
        assert len(node["children"]) == 4
        counters["split_nodes"] += 1
        for child_node, child_box in zip(node["children"], split(box)):
            replay_node(child_node, p, child_box, counters, lowers, errors, depth + 1)
        return
    rows = cell_rows(box)
    dual = [F(x) for x in node["dual"]]
    if kind == "excluded":
        constant = F(node["constant"])
        assert constant < 0
        check_linear_identity(dual, rows, (F(0), F(0), constant))
        counters["excluded_leaves"] += 1
        return
    assert kind == "lower"
    affine = tuple(F(x) for x in node["affine"])
    error, lower = F(node["error"]), F(node["lower"])
    exact_affine, necessary_error = affine_envelope(p, box)
    assert affine == exact_affine and error >= necessary_error
    assert lower >= TARGET
    # Jhat-lower = (Jhat-T+error) + sum_i dual_i*g_i.
    check_linear_identity(dual, rows, (affine[0], affine[1], affine[2] - error - lower))
    counters["certified_leaves"] += 1
    counters["nonzero_dual_terms"] += sum(x != 0 for x in dual)
    lowers.append(lower)
    errors.append(error)


def source_identity_checks() -> dict:
    """Exact source polynomial identities on all eight three-spin configurations."""
    checked = 0
    for a in (-1, 1):
        for b in (-1, 1):
            for c in (-1, 1):
                ra = F(a*b + a*c, 2)
                ss = b*c
                v1 = F((a+b)**2 + (a+c)**2, 2)
                m1 = F((a+b)**4 + (a+c)**4, 2)
                assert v1 == 2 + 2*ra and m1 == 8 + 8*ra
                assert (a+b+c)**2 == 3 + 4*ra + 2*ss
                assert (a+b+c)**4 == 21 + 40*ra + 20*ss
                checked += 1
    return {"source_configurations_checked": checked,
            "identities": ["V1=2+2r", "M1=8+8r", "V2=3+4r+2s", "M2=21+40r+20s"]}


def verify(document: dict) -> dict:
    assert document["baseline"] == BASELINE
    assert document["alpha"] == str(ALPHA) and document["target_lower"] == str(TARGET)
    assert document["domain"] == [serial(x) for x in DOMAIN]
    p = gate_polynomial()
    assert document["polynomial"] == {f"{i},{j}": str(a) for (i, j), a in sorted(p.items())}
    counters: Counter = Counter()
    lowers: list[F] = []
    errors: list[F] = []
    replay_node(document["tree"], p, DOMAIN, counters, lowers, errors)
    assert len(lowers) and counters["certified_leaves"] + counters["excluded_leaves"] == 3*counters["split_nodes"] + 1
    return {"status": "PASS", **source_identity_checks(), **dict(counters),
            "minimum_certified_leaf_lower": str(min(lowers)),
            "maximum_used_Taylor_error": str(max(errors)),
            "uniform_conclusion": "(6/5)*M1*V2^2-M2*V1^2 >= 1",
            "critical_parameter_interval": ["1/5", "1/4"],
            "analytic_inputs": ["zero-field free state", "cubic symmetry", "GKS1/GKS2", "t>=1/5"],
            "numerically_estimated_inputs": [],
            "scope": "Microscopic two-source gate in the actual zero-field cubic-lattice free state; no all-scale induction or physical-marginal value is computed."}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.verify:
        document = json.loads(args.verify.read_text())
        print(json.dumps(verify(document), indent=2))
        return
    p = gate_polynomial()
    document = {"format": "exact-affine-replica-cell-certificate-v1", "baseline": BASELINE,
                "alpha": str(ALPHA), "target_lower": str(TARGET),
                "domain": [serial(x) for x in DOMAIN],
                "polynomial": {f"{i},{j}": str(a) for (i, j), a in sorted(p.items())},
                "tree": search(p, DOMAIN)}
    document["report"] = verify(document)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(document, indent=2) + "\n")
    print(json.dumps(document["report"], indent=2))


if __name__ == "__main__":
    main()
