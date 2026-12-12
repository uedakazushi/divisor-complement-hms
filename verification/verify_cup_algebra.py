#!/usr/bin/env python3
"""Finite checks accompanying the CY3 cup-algebra normal form.

Only the standard library is used. These checks verify finite algebra tables,
Hilbert coefficients, and Chern arithmetic. They do not prove spectral-sequence
degeneration, closed--open comparison, or any infinite-dimensional theorem.
"""

from collections import Counter
from itertools import product


def dimensions_from_log(r, e, q, degree):
    ordinary = {0: 1, 2: r - 1, 3: r - e + q}
    circle = {0: 1, 2: q - 3, 3: q - 3, 5: 1}
    return ordinary.get(degree, 0) + sum(
        circle.get(degree - 2 * winding, 0)
        for winding in range(1, degree // 2 + 1)
    )


def dimensions_from_module(r, e, q, degree):
    a, k, g = r - 1, q - r - 2, 2 * r + 2 - e
    generators = {0: 1, 2: a, 3: k, 4: k, 5: a, 7: 1}
    free = sum(count for d, count in generators.items()
               if degree >= d and (degree - d) % 2 == 0)
    return free + (g if degree == 3 else 0)


def check_hilbert_series():
    # name, H^3, c2.H, chi(X), coordinate weight, chi(E), b3(U)
    rows = [
        ("quintic_1", 5, 50, -200, 1, 55, 256),
        ("sextic_1", 3, 42, -204, 1, 45, 250),
        ("octic_1", 2, 44, -296, 1, 46, 343),
        ("decic_1", 1, 34, -288, 1, 35, 324),
        ("sextic_2", 3, 42, -204, 2, 108, 313),
        ("octic_4", 2, 44, -296, 4, 304, 601),
        ("decic_2", 1, 34, -288, 2, 76, 365),
        ("decic_5", 1, 34, -288, 5, 295, 584),
    ]
    geometric = []
    for name, cubic, c2, e, weight, q, b3 in rows:
        assert weight**3 * cubic + weight * c2 == q
        assert 1 - e + q == b3
        geometric.append((name, 1, e, q))
    geometric.extend([
        ("same_cup_counterexample", 3, -144, 450),
        ("free_quintic_quotient", 1, -40, 11),
    ])
    for name, r, e, q in geometric:
        for degree in range(65):
            left = dimensions_from_log(r, e, q, degree)
            right = dimensions_from_module(r, e, q, degree)
            assert left == right, (name, degree, left, right)
        a, k = r - 1, q - r - 2
        assert 1 + a + k == q - 2  # even and odd free ranks
    print("PASS: 10 geometric parameter sets, degrees 0--64; all 8 coordinate boundaries")


def algebra(a, k, g):
    # A basis monomial is (generator_name, power_of_s), or None for zero.
    degrees = {"1": 0, "T": 7}
    weights = {"1": 0, "T": 1}
    pairs = {}
    for left, right, count, dl, dr, wl, wr in [
        ("A", "D", a, 2, 5, 0, 1),
        ("B", "C", k, 3, 4, 0, 1),
    ]:
        for i in range(count):
            x, y = f"{left}{i}", f"{right}{i}"
            degrees[x], degrees[y] = dl, dr
            weights[x], weights[y] = wl, wr
            pairs[x, y] = pairs[y, x] = "T"
    for i in range(g):
        degrees[f"P{i}"] = 3
        weights[f"P{i}"] = 0

    def multiply(x, y):
        if x is None or y is None:
            return None
        u, pu = x
        v, pv = y
        power = pu + pv
        if u == "1":
            base = v
        elif v == "1":
            base = u
        else:
            base = pairs.get((u, v))
            if base is None:
                return None
        if base.startswith("P") and power:
            return None
        return base, power

    return degrees, weights, multiply


def check_products():
    total_triples = 0
    for a, k, g in [(0, 1, 2), (1, 1, 2), (1, 2, 2), (2, 1, 2), (2, 2, 2)]:
        degrees, weights, multiply = algebra(a, k, g)
        basis = [(name, power) for name in degrees for power in range(3)
                 if not (name.startswith("P") and power)]
        for x, y, z in product(basis, repeat=3):
            assert multiply(multiply(x, y), z) == multiply(x, multiply(y, z))
            total_triples += 1
        for x, y in product(basis, repeat=2):
            xy = multiply(x, y)
            yx = multiply(y, x)
            dx, dy = degrees[x[0]] + 2 * x[1], degrees[y[0]] + 2 * y[1]
            if dx % 2 and dy % 2:
                assert xy is None and yx is None
            else:
                assert xy == yx
            if xy is not None:
                assert degrees[xy[0]] + 2 * xy[1] == dx + dy
        # A separate support check excludes every lower-filtration correction
        # for products of the positive module generators (s itself excluded).
        positive = [name for name in degrees if name != "1"]
        for x, y in product(positive, repeat=2):
            degree = degrees[x] + degrees[y]
            winding = weights[x] + weights[y]
            for lower in range(winding):
                allowed = {0, 2, 3} if lower == 0 else {0, 2, 3, 5}
                assert degree - 2 * lower not in allowed
    print(f"PASS: 5 finite normal forms, {total_triples} associativity triples; grading and filtration support")


# Independent Chern arithmetic in Z[x,y,z]/(x^2,y^2,z^3).
CAPS = (1, 1, 2)
ONE = {(0, 0, 0): 1}


def add(*polynomials):
    out = Counter()
    for poly in polynomials:
        for monomial, coefficient in poly.items():
            out[monomial] += coefficient
    return {m: c for m, c in out.items() if c}


def scale(poly, scalar):
    return {m: scalar * c for m, c in poly.items() if scalar * c}


def mul(left, right):
    out = Counter()
    for m, c in left.items():
        for n, d in right.items():
            monomial = tuple(x + y for x, y in zip(m, n))
            if all(x <= cap for x, cap in zip(monomial, CAPS)):
                out[monomial] += c * d
    return {m: c for m, c in out.items() if c}


def power(poly, exponent):
    out = ONE
    for _ in range(exponent):
        out = mul(out, poly)
    return out


def check_chern():
    x, y, z = ({(1, 0, 0): 1}, {(0, 1, 0): 1}, {(0, 0, 1): 1})
    anticanonical = add(scale(x, 2), scale(y, 2), scale(z, 3))
    ambient = mul(mul(power(add(ONE, x), 2), power(add(ONE, y), 2)),
                  power(add(ONE, z), 3))
    inverse = add(*(scale(power(anticanonical, n), (-1)**n) for n in range(4)))
    total = mul(ambient, inverse)
    c1 = {m: c for m, c in total.items() if sum(m) == 1}
    c2 = {m: c for m, c in total.items() if sum(m) == 2}
    c3 = {m: c for m, c in total.items() if sum(m) == 3}
    assert not c1

    def integrate(poly):
        return mul(poly, anticanonical).get((1, 1, 2), 0)

    assert integrate(c3) == -144
    for a, b, c in product(range(1, 11), repeat=3):
        divisor = add(scale(x, a), scale(y, b), scale(z, c))
        assert integrate(power(divisor, 3)) == 18*a*b*c + 6*(a+b)*c*c
        assert integrate(mul(c2, divisor)) == 24*(a+b) + 36*c
    results = []
    for a, b, c in [(1, 2, 3), (1, 8, 1)]:
        divisor = add(scale(x, a), scale(y, b), scale(z, c))
        cubic, linear = integrate(power(divisor, 3)), integrate(mul(c2, divisor))
        results.append((cubic, linear, cubic + linear))
    assert results == [(270, 180, 450), (198, 252, 450)]
    assert [(d // 6, c // 12) for d, c, q in results] == [(45, 15), (33, 21)]
    print("PASS: independent truncated Chern-ring expansion, 1000 divisors and both counterexample polarizations")


if __name__ == "__main__":
    check_hilbert_series()
    check_products()
    check_chern()
    print("All finite checks passed. Infinite and analytic assertions require the written proofs.")
