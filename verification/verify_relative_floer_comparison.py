#!/usr/bin/env python3
"""Exact finite checks for the conditional directed-Floer comparison.

2026-12-12 / v0.7

This verifies the Cox-window algebra, its two positive-weight Hochschild
directions, and the explicit associative deformation.  It does not count
Floer polygons, identify vanishing cycles, or specialize a formal Fukaya
category.  Run from the repository root with Python 3 and SymPy.
"""

from functools import lru_cache
from itertools import combinations, product
from math import comb, factorial

import sympy as sp


# Exponents are ordered (e,u,v,y,z); objects are O(kH+epsilon F).
ZERO = (0, 0, 0, 0, 0)
E, U, V, Y, Z = tuple(
    tuple(int(i == j) for i in range(5)) for j in range(5)
)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


@lru_cache(None)
def basis(i, j):
    h, f = j // 2 - i // 2, j % 2 - i % 2
    answer = []
    for e in range(h + 1):
        if e + f < 0:
            continue
        for y in range(h - e + 1):
            z = h - e - y
            for u in range(e + f + 1):
                answer.append((e, u, e + f - u, y, z))
    return tuple(answer)


def weight(monomial, i, j):
    e, u, v, y, z = monomial
    h, f = j // 2 - i // 2, j % 2 - i % 2
    return y - h, z, u - f


@lru_cache(None)
def cochains(n, w):
    """Normalized cochains relative to the six vertex idempotents."""
    answer = []
    for vertices in combinations(range(6), n + 1):
        for inputs in product(*(basis(vertices[k], vertices[k + 1])
                                for k in range(n))):
            input_weight = tuple(sum(weight(inputs[k], vertices[k],
                                            vertices[k + 1])[r]
                                     for k in range(n)) for r in range(3))
            target_weight = add(input_weight, w)
            for output in basis(vertices[0], vertices[-1]):
                if weight(output, vertices[0], vertices[-1]) == target_weight:
                    answer.append((vertices, inputs, output))
    return tuple(answer)


def differential(n, w):
    source, target = cochains(n, w), cochains(n + 1, w)
    indices = {entry: i for i, entry in enumerate(source)}
    matrix = sp.zeros(len(target), len(source))
    for row, (vertices, inputs, output) in enumerate(target):
        terms = [((vertices[1:], inputs[1:], sub(output, inputs[0])), 1),
                 ((vertices[:-1], inputs[:-1], sub(output, inputs[-1])),
                  (-1) ** (n + 1))]
        for r in range(1, n + 1):
            terms.append(((vertices[:r] + vertices[r + 1:],
                           inputs[:r - 1] +
                           (add(inputs[r - 1], inputs[r]),) + inputs[r + 1:],
                           output), (-1) ** r))
        for entry, coefficient in terms:
            if entry in indices:
                matrix[row, indices[entry]] += coefficient
    return matrix


def infinitesimal(w, t):
    entries = []
    for vertices, inputs, output in cochains(2, w):
        f, g = inputs
        expected = add(sub(sub(add(f, g), E), V), t)
        entries.append(f[0] * g[2] if output == expected else 0)
    return sp.Matrix(entries)


def cubic_functional(w, t, first):
    """Derivative of (u e)*v - (v e)*u, in the u*t coefficient."""
    indices = {entry: i for i, entry in enumerate(cochains(2, w))}
    result = sp.zeros(1, len(indices))
    i = first
    terms = [(((i, i + 2, i + 3), (add(U, E), V), add(U, t)), 1),
             (((i, i + 2, i + 3), (add(V, E), U), add(U, t)), -1),
             (((i, i + 1, i + 2), (V, E), t), -1)]
    for entry, coefficient in terms:
        result[0, indices[entry]] += coefficient
    return result


@lru_cache(None)
def monomial_star(f, g):
    """Coefficients in q_a,q_b for exp((q_a*y+q_b*z)d_e tensor d_v)."""
    result = {}
    for k in range(min(f[0], g[2]) + 1):
        coefficient = comb(f[0], k) * factorial(g[2]) // factorial(g[2] - k)
        for a in range(k + 1):
            b = k - a
            out = list(add(f, g))
            out[0] -= k
            out[2] -= k
            out[3] += a
            out[4] += b
            result[tuple(out), a, b] = coefficient * comb(k, a)
    return result


def star(f, g):
    result = {}
    for (fm, fa, fb), fc in f.items():
        for (gm, ga, gb), gc in g.items():
            for (om, oa, ob), oc in monomial_star(fm, gm).items():
                key = om, fa + ga + oa, fb + gb + ob
                result[key] = result.get(key, 0) + fc * gc * oc
    return {key: value for key, value in result.items() if value}


def mono(m):
    return {(m, 0, 0): 1}


def difference(f, g):
    result = dict(f)
    for key, value in g.items():
        result[key] = result.get(key, 0) - value
    return {key: value for key, value in result.items() if value}


def main():
    expected = [[1, 2, 4, 7, 10, 16], [0, 1, 1, 4, 4, 10],
                [0, 0, 1, 2, 4, 7], [0, 0, 0, 1, 1, 4],
                [0, 0, 0, 0, 1, 2], [0, 0, 0, 0, 0, 1]]
    assert [[len(basis(i, j)) if i <= j else 0 for j in range(6)]
            for i in range(6)] == expected
    assert sum(sum(row) for row in expected) == 84
    print("PASS: the six-object Cox window has dimension 84")

    data = [((1, 0, 0), 24, 102, 129, 24, 77, 1),
            ((0, 1, 0), 24, 102, 129, 24, 77, 1),
            ((2, 0, 0), 4, 18, 28, 4, 14, 0),
            ((1, 1, 0), 4, 18, 28, 4, 14, 0),
            ((0, 2, 0), 4, 18, 28, 4, 14, 0)]
    for w, c1, c2, c3, r1, r2, h2 in data:
        d1, d2 = differential(1, w), differential(2, w)
        assert (len(cochains(1, w)), len(cochains(2, w)),
                len(cochains(3, w))) == (c1, c2, c3)
        assert d2 * d1 == sp.zeros(c3, c1)
        assert (d1.rank(), d2.rank()) == (r1, r2)
        assert c2 - r1 - r2 == h2
        if h2:
            t = Y if w == (1, 0, 0) else Z
            beta = infinitesimal(w, t)
            assert d2 * beta == sp.zeros(c3, 1)
            assert d1.row_join(beta).rank() == r1 + 1
            ell0, ell2 = cubic_functional(w, t, 0), cubic_functional(w, t, 2)
            assert ell0 * d1 == sp.zeros(1, c1)
            assert ell2 * d1 == sp.zeros(1, c1)
            assert (ell0 * beta)[0] == (ell2 * beta)[0] == 1
            # The two parallel cubic relations give the same cohomology class.
            assert d2.col_join(ell0 - ell2).rank() == r2
        print(f"PASS: weight {w}: C1,C2,C3={c1,c2,c3}; "
              f"ranks={r1,r2}; HH2={h2}")

    for p in range(4):
        w = (p, 3 - p, 0)
        assert all(not cochains(n, w) for n in range(1, 6))
    print("PASS: all total-weight-three normalized cochains vanish")

    count = 0
    max_order = 0
    for i, j, k in combinations(range(6), 3):
        for f, g in product(basis(i, j), basis(j, k)):
            for (out, a, b), coefficient in monomial_star(f, g).items():
                assert out in basis(i, k) and coefficient > 0
                assert weight(out, i, k) == add(add(weight(f, i, j),
                                                    weight(g, j, k)), (a, b, 0))
                max_order = max(max_order, a + b)
    for i, j, k, l in combinations(range(6), 4):
        for f, g, h in product(basis(i, j), basis(j, k), basis(k, l)):
            assert star(star(mono(f), mono(g)), mono(h)) == \
                   star(mono(f), star(mono(g), mono(h)))
            count += 1
    assert max_order == 1
    # In this particular window a binary product has order <=1: an input
    # with e-exponent 2 cannot be followed by v-exponent 2.  The general
    # height argument bounds all structure maps and changes of basis by 2.
    print(f"PASS: symbolic two-parameter associativity on {count} triples")

    for x in (U, V):
        for t in (Y, Z):
            assert star(mono(x), mono(t)) == star(mono(t), mono(x))
    for t in (Y, Z):
        assert star(mono(E), mono(t)) == star(mono(t), mono(E))
    assert star(mono(Y), mono(Z)) == star(mono(Z), mono(Y))
    cubic = difference(star(star(mono(U), mono(E)), mono(V)),
                       star(star(mono(V), mono(E)), mono(U)))
    assert cubic == {(add(U, Y), 1, 0): 1, (add(U, Z), 0, 1): 1}
    print("PASS: exactly the two cubic relations acquire u(q_a*y+q_b*z)")
    print("PASS: all finite algebra checks; no Floer count was performed")


if __name__ == "__main__":
    main()
