#!/usr/bin/env python3
"""Exact arithmetic for the v9 K-topology audit, using only the stdlib.

This checks numerical inputs and the consequences of the proved Gysin/AHSS
statements. It does not compute Blanc Ktop of the wrapped category.
"""

from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path
import json


def multiply(left, right):
    result = {}
    for monomial_a, coefficient_a in left.items():
        for monomial_b, coefficient_b in right.items():
            monomial = tuple(a + b for a, b in zip(monomial_a, monomial_b))
            if monomial[0] > 1 or monomial[1] > 1 or monomial[2] > 2:
                continue
            result[monomial] = result.get(monomial, 0) + coefficient_a * coefficient_b
    return {m: c for m, c in result.items() if c}


def add(left, right, scale=1):
    result = dict(left)
    for monomial, coefficient in right.items():
        result[monomial] = result.get(monomial, 0) + scale * coefficient
    return {m: c for m, c in result.items() if c}


def power(polynomial, exponent):
    result = {(0, 0, 0): 1}
    for _ in range(exponent):
        result = multiply(result, polynomial)
    return result


def integrate(polynomial):
    return polynomial.get((1, 1, 2), 0)


def divisor(vector):
    return {(1, 0, 0): vector[0], (0, 1, 0): vector[1], (0, 0, 1): vector[2]}


def main():
    ambient_c1 = divisor((2, 2, 3))
    ambient_c2 = {(1, 1, 0): 4, (1, 0, 1): 6, (0, 1, 1): 6, (0, 0, 2): 3}
    ambient_c3 = {(1, 1, 1): 12, (1, 0, 2): 6, (0, 1, 2): 6}
    cy_c3 = add(ambient_c3, multiply(ambient_c2, ambient_c1), scale=-1)
    e = integrate(multiply(cy_c3, ambient_c1))
    r = 3
    assert e == -144
    results = []
    for name, vector, expected_degree, expected_c2 in (
        ("E1", (1, 2, 3), 270, 180),
        ("E2", (1, 8, 1), 198, 252),
    ):
        E = divisor(vector)
        d = integrate(multiply(power(E, 3), ambient_c1))
        c = integrate(multiply(multiply(ambient_c2, E), ambient_c1))
        q = d + c
        m = reduce(gcd, vector)
        assert (d, c, q, m) == (expected_degree, expected_c2, 450, 1)
        g = 2 * r + 2 - e
        primitive_kernel_rank = q - r - 2
        betti_u = {0: 1, 1: 0, 2: r - 1, 3: g + primitive_kernel_rank}
        assert betti_u == {0: 1, 1: 0, 2: 2, 3: 597}
        assert sum((-1) ** degree * rank for degree, rank in betti_u.items()) == e - q
        ku_even_rank = betti_u[0] + betti_u[2]
        ku_odd_rank = betti_u[1] + betti_u[3]
        p = Fraction(d + q, 6) - 2
        n = q - 3 - p
        assert p.denominator == n.denominator == 1
        p, n = int(p), int(n)
        assert p < n
        assert d == 6 * min(p, n) - q + 12
        assert c == 2 * q - 6 * min(p, n) - 12
        assert n - p == Fraction(2 * q - d, 3) + 1
        # The injective Connes map has a 447-dimensional source over C;
        # hence the negative-cyclic leading coefficient map into it is zero.
        hh_minus_2_rank = q - 3
        hh_minus_1_rank = q - 2
        assert (hh_minus_2_rank, hh_minus_1_rank) == (447, 448)
        results.append({
            "name": name,
            "divisor": list(vector),
            "r": r, "e": e, "d": d, "c": c, "q": q, "m": m,
            "betti_U": betti_u,
            "ordinary_KU_even_rank": ku_even_rank,
            "ordinary_KU_odd_rank": ku_odd_rank,
            "ordinary_KU_torsion": [],
            "HH_minus_2_rank": hh_minus_2_rank,
            "HH_minus_1_rank": hh_minus_1_rank,
            "h_perp_signature": [p, n],
            "real_similarity_recovered_d": 6 * min(p, n) - q + 12,
            "real_similarity_recovered_c": 2 * q - 6 * min(p, n) - 12,
        })
    assert results[0]["ordinary_KU_even_rank"] == results[1]["ordinary_KU_even_rank"] == 3
    assert results[0]["ordinary_KU_odd_rank"] == results[1]["ordinary_KU_odd_rank"] == 597
    report = {
        "status": "PASS",
        "arithmetic": "exact integer Chow-ring arithmetic and rational arithmetic",
        "scope": "numerical verification of Gysin/AHSS consequences; not a calculation of Ktop(W)",
        "results": results,
        "claims_requiring_theory_not_tested_by_this_script": [
            "Integral Lefschetz and complement Gysin sequence",
            "Finite three-dimensional CW type and AHSS collapse",
            "Blanc Ktop comparison theorems and Konovalov derived nil-invariance",
            "Open-closed isomorphism and injectivity of Connes B in degree -2",
            "Chern-Weil c2.E >= 0 and categorical calculus Morita invariance",
        ],
    }
    destination = Path(__file__).with_name("ktop_numerics_exact.json")
    destination.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("PASS: ordinary KU ranks (3,597) for both complements; signatures (118,329) and (106,341)")


if __name__ == "__main__":
    main()
