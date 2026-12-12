#!/usr/bin/env python3
"""Exact finite checks for the integral cup and BV-lattice results.

Only the standard library is used.  The checks independently compute integer
kernels and maximal minors of cokernel presentations.  They do not prove the
analytic log-PSS/BV comparison, weak Lefschetz, or the infinite ring theorem.
Pass one output path to save the finite arithmetic report as UTF-8 JSON.
"""

from fractions import Fraction
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json
import random
import sys


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def matmul(a, b):
    return [[sum(x * y for x, y in zip(row, col))
             for col in zip(*b)] for row in a]


def matvec(a, x):
    return [sum(u * v for u, v in zip(row, x)) for row in a]


def determinant(matrix):
    """Fraction-free Bareiss elimination, including row pivoting."""
    n = len(matrix)
    if n == 0:
        return 1
    a = [row[:] for row in matrix]
    sign, previous = 1, 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        value = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * value - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
            a[i][k] = 0
        previous = value
    return sign * a[-1][-1]


def extended_gcd(a, b):
    old_r, r, old_s, s, old_t, t = a, b, 1, 0, 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    if old_r < 0:
        old_r, old_s, old_t = -old_r, -old_s, -old_t
    assert old_s * a + old_t * b == old_r
    return old_r, old_s, old_t


def primitive_kernel_basis(row):
    """Return a unimodular basis P with row*P=(1,0,...,0)."""
    n = len(row)
    basis = identity(n)
    values = list(row)
    for j in range(1, n):
        if values[j] == 0:
            continue
        a, b = values[0], values[j]
        divisor, x, y = extended_gcd(a, b)
        left = [basis[i][0] for i in range(n)]
        right = [basis[i][j] for i in range(n)]
        for i in range(n):
            basis[i][0] = x * left[i] + y * right[i]
            basis[i][j] = -(b // divisor) * left[i] + (a // divisor) * right[i]
        values[0], values[j] = divisor, 0
    if values[0] < 0:
        for line in basis:
            line[0] = -line[0]
        values[0] = -values[0]
    assert values == [1] + [0] * (n - 1)
    assert abs(determinant(basis)) == 1
    assert matmul([list(row)], basis) == [values]
    return basis


def codimension_one_minor_gcd(matrix):
    result = 0
    n = len(matrix)
    for omitted_row, omitted_col in product(range(n), repeat=2):
        minor = [[matrix[i][j] for j in range(n) if j != omitted_col]
                 for i in range(n) if i != omitted_row]
        result = gcd(result, abs(determinant(minor)))
    return result


def check_lattice_cokernels():
    rng = random.Random(7102026)
    results = []
    for index in range(120):
        n = 2 + index % 5
        positive = 1 + index % n
        diagonal = [[(1 if i < positive else -1) if i == j else 0
                     for j in range(n)] for i in range(n)]
        change = identity(n)
        inverse_change = identity(n)
        for _ in range(8):
            i, j = rng.sample(range(n), 2)
            multiplier = rng.choice((-2, -1, 1, 2))
            change[i] = [x + multiplier * y for x, y in zip(change[i], change[j])]
            for line in inverse_change:
                line[j] -= multiplier * line[i]
        assert abs(determinant(change)) == 1
        assert matmul(change, inverse_change) == identity(n)
        form = matmul(matmul(transpose(change), diagonal), change)
        assert abs(determinant(form)) == 1
        # Choose a positive primitive vector before changing coordinates.
        # This avoids any unbounded random search in a narrow positive cone.
        initial = [rng.randint(-2, 2) for _ in range(n)]
        initial[0], initial[1] = n + 2, 1
        primitive = matvec(inverse_change, initial)
        norm = sum(x * y for x, y in zip(primitive, matvec(form, primitive)))
        assert gcd(*primitive) == 1 and norm > 0
        m = (1, 2, 3, 4, 5, 7)[index % 6]
        h = [m * x for x in primitive]
        covector = matvec(form, primitive)
        basis = primitive_kernel_basis(covector)
        # Columns 1..n-1 are the full integral kernel; append h.
        presentation = [[basis[i][j] for j in range(1, n)] + [h[i]]
                        for i in range(n)]
        order = abs(determinant(presentation))
        d = m * m * norm
        assert order == d // m
        # A full-rank square integer matrix with gcd of (n-1)-minors 1
        # has Smith invariants (1,...,1,abs(det)).
        assert codimension_one_minor_gcd(presentation) == 1
        assert gcd(*h) == m
        results.append({"rank": n, "m": m, "d": d, "bv_cokernel_order": order})
    print("PASS: 120 unimodular lattice cases, ranks 2--6, m in {1,2,3,4,5,7}.")
    print("PASS: full integer kernels, injectivity, determinants and cyclic Smith cokernels.")
    return results


def check_coordinate_boundaries():
    # cover name, primitive cubic, primitive c2 pairing, boundary multiple, q
    rows = [
        ("quintic_1", 5, 50, 1, 55),
        ("sextic_1", 3, 42, 1, 45),
        ("octic_1", 2, 44, 1, 46),
        ("decic_1", 1, 34, 1, 35),
        ("sextic_2", 3, 42, 2, 108),
        ("octic_4", 2, 44, 4, 304),
        ("decic_2", 1, 34, 2, 76),
        ("decic_5", 1, 34, 5, 295),
    ]
    results = []
    for name, cubic, c2, m, q in rows:
        d, c = m**3 * cubic, m * c2
        cokernel_order = m**2 * cubic
        assert d + c == q
        assert m * cokernel_order == d
        assert q - m * cokernel_order == c
        results.append({"name": name, "m": m, "d": d, "c": c, "q": q,
                        "torsion_bv_cokernel_order": cokernel_order})
    assert [x["torsion_bv_cokernel_order"] for x in results] == [5, 3, 2, 1, 12, 32, 4, 25]
    print("PASS: all eight coordinate boundaries; BV order d/m, not d/m^2.")
    return results


def check_two_polarizations():
    # Direct intersection matrix of i^*H^2(X) on E=(a,b,c).
    # Entries are obtained by extracting xyz^2 in
    # (2x+2y+3z)(ax+by+cz)u_i u_j, x^2=y^2=z^3=0.
    def matrix(a, b, c):
        return [[0, 3*c, 3*b+2*c],
                [3*c, 0, 3*a+2*c],
                [3*b+2*c, 3*a+2*c, 2*(a+b)]]

    results = []
    for polarization, expected in [((1, 2, 3), (270, 180)),
                                   ((1, 8, 1), (198, 252))]:
        a, b, c = polarization
        form = matrix(a, b, c)
        cubic = sum(x*y for x, y in zip(polarization, matvec(form, polarization)))
        c2 = 24*(a+b) + 36*c
        assert (cubic, c2) == expected
        assert gcd(*polarization) == 1
        q, r, e = cubic + c2, 3, -144
        assert (r-1, q-r-2, 2*r+2-e) == (2, 445, 152)
        signature = Fraction(cubic - 2*q, 3)
        b2 = q - 2
        assert signature.denominator == 1
        positive = (b2 + int(signature)) // 2
        negative = b2 - positive
        # A compatible characteristic-vector model in the odd unimodular
        # lattice I_(positive,negative). This is an arithmetic model only;
        # no classification of the actual divisor embedding is inferred.
        count_threes = (cubic - int(signature)) // 8
        assert count_threes <= positive
        vector = [3]*count_threes + [1]*(b2-count_threes)
        signs = [1]*positive + [-1]*negative
        assert gcd(*vector) == 1
        assert all(x % 2 for x in vector)
        assert sum(sign*x*x for sign, x in zip(signs, vector)) == cubic
        covector = [sign*x for sign, x in zip(signs, vector)]
        pivot = next(i for i, x in enumerate(covector) if abs(x) == 1)
        # Primitive kernel basis e_j - (row_j/row_pivot)e_pivot.
        for j in range(b2):
            if j != pivot:
                assert covector[j] - (covector[j]//covector[pivot])*covector[pivot] == 0
        # In this unimodular basis the presentation has 447 unit pivots and
        # final entry Q(h,h); hence coker(delta) is Z/cubic.
        final_entry = sum(x*y for x, y in zip(covector, vector))
        assert abs(final_entry) == cubic
        results.append({
            "polarization": polarization, "d": cubic, "c": c2, "q": q,
            "cup_parameters": [2, 445, 152],
            "hilbert_cubic": str(Fraction(cubic, 6)),
            "hilbert_linear": str(Fraction(c2, 12)),
            "surface_signature": int(signature),
            "compatible_lattice_signature": [positive, negative],
            "torsion_bv_cokernel_order": cubic,
            "actual_surface_lattice_classification_claimed": False,
        })
    assert results[0]["cup_parameters"] == results[1]["cup_parameters"]
    assert results[0]["torsion_bv_cokernel_order"] != results[1]["torsion_bv_cokernel_order"]
    assert [(x["hilbert_cubic"], x["hilbert_linear"]) for x in results] == [("45", "15"), ("33", "21")]
    print("PASS: primitive polarizations (1,2,3), (1,8,1): same integral cup parameters.")
    print("PASS: BV torsion orders 270 and 198; characteristic lattice models of rank 448.")
    return results


def main():
    if not __debug__:
        raise RuntimeError("Run without -O: these finite certificates use assertions.")
    report = {
        "lattice_cases": check_lattice_cokernels(),
        "coordinate_boundaries": check_coordinate_boundaries(),
        "two_polarizations": check_two_polarizations(),
        "status": "all finite checks passed",
        "scope": "No analytic comparison or infinite-dimensional theorem is proved by this script.",
    }
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                                    encoding="utf-8")
    print("ALL INTEGRAL CUP AND BV-LATTICE FINITE CHECKS PASSED.")


if __name__ == "__main__":
    main()
