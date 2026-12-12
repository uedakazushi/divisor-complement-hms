#!/usr/bin/env python3
"""Exact finite checks for the boundary-circle lattice calculation (stdlib only).

This script does not replace the lattice proof.  It independently checks the
Smith formula on small integral lattices, and computes the two geometric
examples in the ambient Chow ring, using exact rational arithmetic throughout.
"""
from fractions import Fraction
from itertools import combinations
from math import gcd
from functools import reduce
from pathlib import Path
import json
import random


def egcd(a, b):
    if not b:
        return abs(a), (1 if a >= 0 else -1), 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def transpose(a):
    return [list(x) for x in zip(*a)]


def mm(a, b):
    bt = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in bt] for row in a]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def det(a):
    """Bareiss determinant, exact including matrices with zero pivots."""
    n = len(a)
    if n == 0:
        return 1
    a = [row[:] for row in a]
    sign, previous = 1, 1
    for k in range(n - 1):
        p = next((i for i in range(k, n) if a[i][k]), None)
        if p is None:
            return 0
        if p != k:
            a[p], a[k] = a[k], a[p]
            sign *= -1
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def smith_by_minors(a):
    """Smith invariant factors via determinantal divisors; small matrices only."""
    n = len(a)
    previous, result = 1, []
    for size in range(1, n + 1):
        divisor = 0
        for rows in combinations(range(n), size):
            for cols in combinations(range(n), size):
                minor = [[a[i][j] for j in cols] for i in rows]
                divisor = gcd(divisor, abs(det(minor)))
        assert divisor and divisor % previous == 0
        result.append(divisor // previous)
        previous = divisor
    assert all(result[i + 1] % result[i] == 0 for i in range(n - 1))
    return result


def primitive_kernel(row):
    """Return K and a unimodular V with row V=(1,0,...,0), K=V[:,1:]."""
    n = len(row)
    v, work = eye(n), list(row)
    for j in range(1, n):
        a, b = work[0], work[j]
        if not (a or b):
            continue
        g, u, w = egcd(a, b)
        first = [v[i][0] for i in range(n)]
        other = [v[i][j] for i in range(n)]
        for i in range(n):
            v[i][0] = u * first[i] + w * other[i]
            v[i][j] = -(b // g) * first[i] + (a // g) * other[i]
        work[0], work[j] = g, 0
    if work[0] == -1:
        for i in range(n):
            v[i][0] *= -1
        work[0] = 1
    assert work == [1] + [0] * (n - 1)
    assert abs(det(v)) == 1
    assert mm([row], v) == [work]
    return [r[1:] for r in v], v


def lattice_case(gram, h0, multiplicities=(1, 2, 3, 6), windings=(1, 2, 3, 4, 5)):
    n = len(gram)
    assert abs(det(gram)) == 1 and gram == transpose(gram)
    assert reduce(gcd, h0) == 1
    lam = mm([h0], gram)[0]
    norm = sum(x * y for x, y in zip(lam, h0))
    assert norm > 0
    kernel, _ = primitive_kernel(lam)
    assert mm([lam], kernel) == [[0] * (n - 1)]
    kernel_gram = mm(mm(transpose(kernel), gram), kernel)
    assert abs(det(kernel_gram)) == norm
    records = []
    for m in multiplicities:
        for k in windings:
            presentation = [[k * x for x in row] + [m * h0[i]]
                            for i, row in enumerate(kernel)]
            measured = smith_by_minors(presentation)
            g = gcd(k, m)
            predicted = [g] + [k] * (n - 2) + [k * m * norm // g]
            assert measured == predicted, (gram, h0, m, k, measured, predicted)
            assert abs(det(presentation)) == (k ** (n - 1)) * m * norm
            records.append({"m": m, "k": k, "smith": measured})
    return {"gram": gram, "h0": h0, "D": norm,
            "kernel_basis_columns": kernel,
            "kernel_gram": kernel_gram, "checks": records}


# Ambient Chow ring Z[x,y,z]/(x^2,y^2,z^3), represented by monomial dictionaries.
ONE = {(0, 0, 0): 1}


def add(*polys):
    out = {}
    for p in polys:
        for a, c in p.items():
            out[a] = out.get(a, 0) + c
    return {a: c for a, c in out.items() if c}


def scale(p, c):
    return {a: c * v for a, v in p.items() if c * v}


def mul(p, q):
    out = {}
    for a, c in p.items():
        for b, d in q.items():
            v = tuple(i + j for i, j in zip(a, b))
            if v[0] <= 1 and v[1] <= 1 and v[2] <= 2:
                out[v] = out.get(v, 0) + c * d
    return {a: c for a, c in out.items() if c}


def power(p, n):
    out = ONE
    for _ in range(n):
        out = mul(out, p)
    return out


def homogeneous(p, degree):
    return {a: c for a, c in p.items() if sum(a) == degree}


def integral(p):
    return p.get((1, 1, 2), 0)


def encode_poly(p):
    return {",".join(map(str, a)): c for a, c in sorted(p.items())}


def fracstr(x):
    return str(Fraction(x))


def geometric_examples():
    x, y, z = ({(1, 0, 0): 1}, {(0, 1, 0): 1}, {(0, 0, 1): 1})
    ambient = mul(mul(power(add(ONE, x), 2), power(add(ONE, y), 2)),
                  power(add(ONE, z), 3))
    hypersurface = add(scale(x, 2), scale(y, 2), scale(z, 3))
    inverse = add(*(scale(power(hypersurface, j), (-1) ** j) for j in range(5)))
    chern_x = mul(ambient, inverse)
    assert not homogeneous(chern_x, 1)
    c2x, c3x = homogeneous(chern_x, 2), homogeneous(chern_x, 3)
    chi_x = integral(mul(c3x, hypersurface))
    assert chi_x == -144
    results = []
    for coefficients, expected in [((1, 2, 3), (270, 180)), ((1, 8, 1), (198, 252))]:
        a, b, c = coefficients
        e = add(scale(x, a), scale(y, b), scale(z, c))
        d = integral(mul(power(e, 3), hypersurface))
        c2e = integral(mul(mul(c2x, e), hypersurface))
        assert (d, c2e) == expected
        chi_e = d + c2e
        assert chi_e == 450
        rank_l, rank_k = chi_e - 2, chi_e - 3
        signature = (d - 2 * chi_e) // 3
        assert 3 * signature == d - 2 * chi_e
        positive, negative = (rank_l + signature) // 2, (rank_l - signature) // 2
        chi_hol = Fraction(d + chi_e, 12)
        pg = chi_hol - 1
        assert positive == 1 + 2 * pg
        variables = [x, y, z]
        ambient_gram = [[integral(mul(mul(mul(v, w), e), hypersurface))
                         for w in variables] for v in variables]
        h_pairings = mm([list(coefficients)], ambient_gram)[0]
        assert sum(t * u for t, u in zip(coefficients, h_pairings)) == d
        projected = [[Fraction(ambient_gram[i][j]) - Fraction(h_pairings[i] * h_pairings[j], d)
                      for j in (0, 1)] for i in (0, 1)]
        projected_det = projected[0][0] * projected[1][1] - projected[0][1] ** 2
        assert projected[0][0] < 0 and projected_det > 0
        m = reduce(gcd, coefficients)
        assert m == 1
        datum = {"rank_SH4": rank_k + 1, "rank_SH5": rank_k,
                 "torsion_SH4_order": m, "torsion_coker_Delta5_order": d // m}
        recovered_d = datum["torsion_SH4_order"] * datum["torsion_coker_Delta5_order"]
        recovered_q = datum["rank_SH5"] + 3
        assert (recovered_d, recovered_q - recovered_d) == (d, c2e)
        results.append({
            "E_class": list(coefficients), "d": d, "c2X_E": c2e,
            "chi_E": chi_e, "b2_E": rank_l, "rank_K": rank_k,
            "m": m, "D": d, "coker_delta": {"cyclic_order": d},
            "smith_delta_free": {"one_count": rank_l - 2, "last_factor": d},
            "signature_E": [positive, negative],
            "signature_K": [positive - 1, negative],
            "signature_ambient_primitive": [0, 2],
            "signature_ambient_perp": [positive - 1, negative - 2],
            "chi_OE": fracstr(chi_hol), "pg_E": fracstr(pg),
            "ambient_gram": ambient_gram, "ambient_gram_determinant": det(ambient_gram),
            "ambient_h_pairings": h_pairings,
            "projected_xy_gram": [[fracstr(v) for v in row] for row in projected],
            "projected_xy_determinant": fracstr(projected_det),
            "SH_low_degree_datum_conditional_on_BV_comparison": datum,
            "Hilbert_polynomial_coefficients_n3_n": [fracstr(Fraction(d, 6)), fracstr(Fraction(c2e, 12))],
        })
    return {"ambient_relation": "x^2=y^2=z^3=0; integral(x*y*z^2)=1",
            "X_class": [2, 2, 3], "c2_X": encode_poly(c2x),
            "c3_X": encode_poly(c3x), "chi_X": chi_x,
            "b2_X_by_integral_Lefschetz": 3,
            "b3_X": 2 * 3 + 2 - chi_x,
            "examples": results}


def main():
    cases = [([[0, 1], [1, 0]], [1, 1]),
             ([[1, 0], [0, 1]], [1, 0]),
             ([[1, 0, 0], [0, 1, 0], [0, 0, -1]], [2, 1, 1])]
    rng = random.Random(20261021)
    for n in (2, 3, 4, 5):
        for _ in range(3):
            u = eye(n)
            for _ in range(4):
                i, j = rng.sample(range(n), 2)
                t = rng.choice((-2, -1, 1, 2))
                for a in range(n):
                    u[a][j] += t * u[a][i]
            signs = [1] + [rng.choice((-1, 1)) for _ in range(n - 1)]
            gram = mm(transpose(u), [[signs[i] * u[i][j] for j in range(n)] for i in range(n)])
            determinant_u = det(u)
            assert abs(determinant_u) == 1
            inverse_u = [[((-1) ** (i + j)) * det(
                [[u[a][b] for b in range(n) if b != i]
                 for a in range(n) if a != j]) // determinant_u
                for j in range(n)] for i in range(n)]
            assert mm(u, inverse_u) == eye(n)
            standard_vector = [rng.randint(3, 5), 1] + [rng.randint(-1, 1) for _ in range(n - 2)]
            h = [row[0] for row in mm(inverse_u, transpose([standard_vector]))]
            assert mm(mm([h], gram), transpose([h]))[0][0] > 0
            cases.append((gram, h))
    checked = [lattice_case(gram, h) for gram, h in cases]
    # Nonprimitive illustration: U, h=2(1,1), d=8, m=2, coker(delta)=Z/4.
    special = checked[0]
    assert special["D"] == 2
    assert next(c for c in special["checks"] if c["m"] == 2 and c["k"] == 1)["smith"] == [1, 4]
    assert next(c for c in special["checks"] if c["m"] == 2 and c["k"] == 2)["smith"] == [2, 4]
    output = {
        "status": "all exact checks passed",
        "scope": "finite checks support, but do not replace, the accompanying proofs",
        "general_formula": {
            "h": "m*h0", "D": "h0.h0", "d": "m^2*D",
            "coker_delta": "Z/(m*D)",
            "smith_delta_on_free_quotient": "diag(1^(rank(L)-2),D)",
            "smith_presentation_of_coker_k_delta": "diag(gcd(k,m), k^(rank(L)-2), k*m*D/gcd(k,m))",
            "recovery": "d=|Tor H2(S)|*|coker(delta)|",
        },
        "small_lattice_count": len(checked),
        "smith_matrix_count": sum(len(c["checks"]) for c in checked),
        "small_lattice_checks": checked,
        "geometric_calculation": geometric_examples(),
    }
    path = Path(__file__).with_name("boundary_bv_lattice_exact.json")
    path.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": output["status"], "lattices": len(checked),
                      "smith_matrices": output["smith_matrix_count"],
                      "example_degrees": [x["d"] for x in output["geometric_calculation"]["examples"]],
                      "output": str(path)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
