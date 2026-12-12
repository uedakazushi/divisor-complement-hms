#!/usr/bin/env python3
"""Exact elementary verification of the seven / three possible obstruction edges.

The proof that every smooth crepant toric subdivision contains one such edge
is the half-lattice-point lemma, not an enumeration of triangulations.
"""

import itertools
from collections import Counter

from verify_sextic_stack_triangulation import det4


def check(name, exponents, weights, h, twice_q, expected_edge_types):
    junior = [p for p in itertools.product(range(h + 1), repeat=4)
              if sum(p) == h and all(p[i] % weights[i] == 0 for i in range(4))]
    assert sum(twice_q) == 2 * h
    assert all(twice_q[i] % weights[i] == 0 for i in range(4))
    assert any(twice_q[i] % (2 * weights[i]) != 0 for i in range(4))
    edges = [(p, q) for p, q in itertools.combinations(junior, 2)
             if tuple(p[i] + q[i] for i in range(4)) == twice_q]
    types = Counter()
    for p, q in edges:
        exceptional = [min(p) > 0, min(q) > 0]
        assert sum(exceptional) <= 1
        if exceptional[0]:
            p, q = q, p
            exceptional = list(reversed(exceptional))
        raw = [(p[i] // weights[i], q[i] // weights[i]) for i in range(4)]
        raw.append((1, 1))
        residual = [(r[0] - int(exceptional[0]), r[1] - int(exceptional[1]))
                    for r in raw]
        if not any(exceptional):
            assert all(sum(r) >= 2 for r in residual)
            types["singular strict transform"] += 1
        else:
            assert Counter(residual) == Counter({(2, 0): 1, (1, 0): 3, (0, 1): 1})
            types["tangency with exceptional component"] += 1
    assert types == Counter(expected_edge_types)
    # The five support exponents form a unimodular simplex in the invariant
    # character lattice: determinant in Z^4 equals that lattice's index.
    matrix = [[(exponents[i] if i == j else 0) - 1 for j in range(4)]
              for i in range(4)]
    order = 1
    for a in exponents:
        order *= a
    order //= h
    assert abs(det4(matrix)) == order
    print(f"{name}: {len(junior)} junior points, {len(edges)} midpoint edges, {dict(types)}")


if __name__ == '__main__':
    check("sextic", (3, 6, 6, 6), (2, 1, 1, 1), 6, (6, 2, 2, 2),
          {"singular strict transform": 4, "tangency with exceptional component": 3})
    check("decic", (2, 5, 10, 10), (5, 2, 1, 1), 10, (10, 6, 2, 2),
          {"singular strict transform": 1, "tangency with exceptional component": 2})
    print("VERIFIED: every possible half-lattice midpoint edge obstructs SNC.")
