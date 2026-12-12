#!/usr/bin/env python3
"""Exact arithmetic for the four hypergeometric CY3 monodromy lattices.

The geometric identification of the lattices uses Doran--Morgan,
arXiv:math/0505272, Theorem 3.2 and Proposition 2.11.  For the sextic
and decic the lattice is already unique among all invariant unimodular
integral lattices (Table 1).  This script verifies matrix consequences;
it does not substitute for that geometric input.

Only the Python standard library is used.  Run from any directory.
"""

from fractions import Fraction
from functools import reduce
from itertools import permutations
from math import comb, gcd, prod
from pathlib import Path
import json


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4))
             for j in range(4)] for i in range(4)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def power(a, n):
    ans = identity()
    for _ in range(n):
        ans = mm(ans, a)
    return ans


def identity():
    return [[int(i == j) for j in range(4)] for i in range(4)]


def subtract_identity(a):
    return [[a[i][j] - int(i == j) for j in range(4)] for i in range(4)]


def determinant(a):
    total = 0
    for p in permutations(range(4)):
        inversions = sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))
        total += (-1)**inversions * prod(a[i][p[i]] for i in range(4))
    return total


def charpoly(a):
    # Newton identities: coefficients of x^4+c1*x^3+...+c4.
    traces = [sum(power(a, k)[i][i] for i in range(4)) for k in range(1, 5)]
    coefficients = [Fraction(1)]
    for k in range(1, 5):
        coefficients.append(-sum(coefficients[k - i] * traces[i - 1]
                                 for i in range(1, k + 1)) / k)
    assert all(c.denominator == 1 for c in coefficients)
    return [int(c) for c in coefficients]


MODELS = [
    ("quintic", [1, 1, 1, 1, 1], 5, 5, [1, 2, 3, 4]),
    ("sextic", [1, 2, 1, 1, 1], 3, 4, [1, 2, 4, 5]),
    ("octic", [1, 4, 1, 1, 1], 2, 4, [1, 3, 5, 7]),
    ("decic", [1, 5, 2, 1, 1], 1, 3, [1, 3, 7, 9]),
]


def main():
    results = []
    for name, weights, degree, a, alpha_numerators in MODELS:
        h = sum(weights)
        constant = Fraction(h**h, prod(w**w for w in weights))
        assert constant.denominator == 1
        c = int(constant)
        critical_t = Fraction((-1)**h, c)
        assert Fraction(h, prod(weights)) == degree
        t0 = [[1, 0, 0, 0], [1, 1, 0, 0],
              [0, degree, 1, 0], [0, 0, 1, 1]]
        t1 = [[1, -a, -1, -1], [0, 1, 0, 0],
              [0, 0, 1, 0], [0, 0, 0, 1]]
        pairing = [[0, -a, -1, -1], [a, 0, 1, 0],
                   [1, -1, 0, 0], [1, 0, 0, 0]]
        assert determinant(pairing) == 1
        assert mm(mm(transpose(t0), pairing), t0) == pairing
        assert mm(mm(transpose(t1), pairing), t1) == pairing
        nilpotent = subtract_identity(t0)
        cube = power(nilpotent, 3)
        assert cube == [[0, 0, 0, 0], [0, 0, 0, 0],
                        [0, 0, 0, 0], [degree, 0, 0, 0]]
        assert power(nilpotent, 4) == [[0] * 4 for _ in range(4)]
        polynomial = charpoly(mm(t0, t1))
        assert polynomial == [1, a - 4, 6 - 2 * a + degree, a - 4, 1]
        changes = []
        for b in (1, 2, 3, 4):
            tb = power(t0, b)
            assert tb == [[1, 0, 0, 0], [b, 1, 0, 0],
                          [degree * comb(b, 2), degree * b, 1, 0],
                          [degree * comb(b, 3), degree * comb(b, 2), b, 1]]
            cube_b = power(subtract_identity(tb), 3)
            kappa = reduce(gcd, (abs(x) for row in cube_b for x in row), 0)
            assert kappa == b**3 * degree
            candidates = []
            for index in range(1, kappa + 1):
                if kappa % (index * index) == 0:
                    candidates.append({"integral_edge_index": index,
                                       "quadruple_points_if_snc_sphere":
                                       kappa // (index * index)})
            changes.append({"base_change_degree": b, "T0_power": tb,
                            "highest_monodromy_divisibility": kappa,
                            "arithmetic_candidates_only": candidates})
        results.append({"model": name, "weights": weights, "h": h,
                        "D_cubed": degree, "DM_a": a,
                        "hypergeometric_alpha": [str(Fraction(k, h))
                                                 for k in alpha_numerators],
                        "normalized_z_coefficient": (-1)**h * c,
                        "conifold_t": str(critical_t),
                        "T0": t0, "T1": t1, "pairing": pairing,
                        "charpoly_T0T1_descending": polynomial,
                        "base_changes": changes})
        print(f"{name}: z={(-1)**h*c}*t, conifold t={critical_t}, "
              f"DM(m,a)=({degree},{a}), div((T0-I)^3)={degree}")
    destination = Path(__file__).with_name("doran_morgan_exact.json")
    destination.write_text(json.dumps(results, indent=2) + "\n")
    print(f"Saved exact data: {destination.name}")


if __name__ == "__main__":
    main()
