#!/usr/bin/env python3
"""Exact finite checks for v9 cyclic notes; Python standard library only.

These checks audit the formulas and selected finite truncations. They do not
replace the algebraic proofs or verify any analytic Floer comparison.
The v11 manuscript proves the additive S1 normal form separately.
Cup-normalized and integral u-linear comparisons have a distinct scope.
All chain groups are cohomologically graded; u has degree +2.
"""
from fractions import Fraction as Q
import json
from pathlib import Path


CHECKS = []


def check(name, condition, **data):
    if not condition:
        raise AssertionError(name)
    CHECKS.append({"name": name, **data})


def rank(columns):
    """Exact sparse column reduction, with arbitrary hashable row labels."""
    pivots = {}
    for column in columns:
        v = {x: Q(c) for x, c in column.items() if c}
        while v:
            pivot = min(v, key=repr)
            if pivot not in pivots:
                c = v[pivot]
                pivots[pivot] = {x: y / c for x, y in v.items()}
                break
            c = v[pivot]
            for x, y in pivots[pivot].items():
                v[x] = v.get(x, Q(0)) - c * y
                if not v[x]:
                    del v[x]
    return len(pivots)


def add(v, key, value):
    v[key] = v.get(key, Q(0)) + value
    if not v[key]:
        del v[key]


def apply(operator, v):
    out = {}
    for x, c in v.items():
        for y, d in operator(x).items():
            add(out, y, c * d)
    return out


def negative_dimensions(degrees, operations, maximum):
    """operations[r](basis) defines delta_r; r=0 is permitted.

    Targets through maximum+1 are retained, so the top degree is not
    spuriously converted to cycles by truncation.
    """
    chains = {}
    for n in range(maximum + 2):
        chains[n] = [(p, x) for x, deg in degrees.items()
                     for p in range((n - deg) // 2 + 1)
                     if deg + 2 * p == n]

    def differential(px):
        p, x = px
        out = {}
        for r, op in operations.items():
            for y, c in op(x).items():
                assert degrees[y] + 2 * (p + r) == degrees[x] + 2 * p + 1
                add(out, (p + r, y), c)
        return out

    for n in range(maximum):
        for px in chains[n]:
            assert apply(differential, differential(px)) == {}
    ranks = {n: rank([differential(x) for x in chains[n]])
             for n in range(maximum + 1)}
    return {n: len(chains[n]) - ranks[n] - ranks.get(n - 1, 0)
            for n in range(maximum + 1)}


def cartan_model(b2, d, winding):
    base = {"1": 0, "h": 2, "z": 4}
    base.update({f"v{i}": 2 for i in range(b2 - 1)})
    degrees = dict(base)
    degrees.update({f"theta:{x}": deg + 1 for x, deg in base.items()})

    def b(x):
        if x == "theta:1":
            return {"h": Q(1)}
        if x == "theta:h":
            return {"z": Q(d)}
        return {}

    def B(x):
        return {x[6:]: Q(winding)} if x.startswith("theta:") else {}

    for x in degrees:
        assert apply(b, b(x)) == {}
        assert apply(B, B(x)) == {}
        anti = apply(b, B(x))
        for y, c in apply(B, b(x)).items():
            add(anti, y, c)
        assert not anti

    def D(px):
        p, x = px
        out = {(p, y): c for y, c in b(x).items()}
        for y, c in B(x).items():
            add(out, (p + 1, y), c)
        return out

    lift = {(0, "theta:z"): Q(1),
            (1, "theta:h"): -Q(winding, d),
            (2, "theta:1"): Q(winding ** 2, d)}
    result = apply(D, lift)
    check("Cartan exact three-term lift", result == {(3, "1"): Q(winding ** 3, d)},
          b2=b2, d=d, winding=winding, coefficient=str(Q(winding ** 3, d)))
    dims = negative_dimensions(degrees, {0: b, 1: B}, 14)
    expected = {n: (1 if n in (0, 4) else b2 if n == 2 else 0) for n in range(15)}
    check("Cartan Borel graded dimensions", dims == expected, b2=b2, d=d, winding=winding)


def ring_basis(a, k, g, maximum):
    """Use normal-form diagonal M=I; matrices have rational coefficients."""
    degrees, weights = {}, {}
    for n in range(maximum // 2 + 1):
        degrees[("s", n, 0)] = 2 * n
        weights[("s", n, 0)] = n
    for tag, count, deg, offset in (("A", a, 2, 0), ("B", k, 3, 0),
                                   ("C", k, 4, 1), ("D", a, 5, 1),
                                   ("tau", 1, 7, 1)):
        for i in range(count):
            for n in range((maximum - deg) // 2 + 1):
                degrees[(tag, n, i)] = deg + 2 * n
                weights[(tag, n, i)] = n + offset
    for i in range(g):
        degrees[("P", 0, i)] = 3
        weights[("P", 0, i)] = 0

    def delta(x):
        tag, n, i = x
        if tag == "B" and n:
            return {("C", n - 1, i): Q(n)}
        if tag == "D":
            return {("A", n + 1, i): Q(n + 1)}
        return {}

    return degrees, weights, delta


def expected_bv(a, k, g, n):
    if n == 0:
        return 1
    if n == 2:
        return a + 1
    if n == 3:
        return k + g
    if n >= 4 and n % 2 == 0:
        return 1
    if n >= 7 and n % 2 == 1:
        return 1
    return 0


def expected_pure_negative(a, k, g, n):
    if n % 2 == 0:
        m = n // 2
        return m + 1 + (a if m >= 1 else 0) + (a + k if m >= 2 else 0)
    m = (n - 1) // 2
    return (k + g if m >= 1 else 0) + (m - 2 if m >= 3 else 0)


def expected_cartan_negative(a, k, g, n):
    if n == 0:
        return 1
    if n % 2:
        return k + g if n >= 3 else 0
    m = n // 2
    return 1 + a + (a + k if m >= 2 else 0) + min(3, m)


def test_ring(a, k, g, maximum=18):
    degrees, weights, delta = ring_basis(a, k, g, maximum + 1)
    for x in degrees:
        assert apply(delta, delta(x)) == {}
        for y in delta(x):
            assert degrees[y] == degrees[x] - 1
            assert weights[y] == weights[x]
    counts = {}
    for n in range(maximum + 1):
        current = [x for x, deg in degrees.items() if deg == n]
        incoming = [x for x, deg in degrees.items() if deg == n + 1]
        counts[n] = len(current) - rank([delta(x) for x in current]) - rank([delta(x) for x in incoming])
    check("Full cup-normal-form BV homology", all(counts[n] == expected_bv(a, k, g, n)
                                                for n in counts), a=a, k=k, g=g,
          degrees_checked=maximum + 1)
    pure = negative_dimensions(degrees, {1: delta}, maximum)
    check("Pure BV negative dimensions including column-zero torsion",
          all(pure[n] == expected_pure_negative(a, k, g, n) for n in pure),
          a=a, k=k, g=g, degrees_checked=maximum + 1)

    if g:
        for r in (2, 3, 5):
            def higher(x, order=r):
                return {("P", 0, 0): Q(1)} if x == ("s", order + 1, 0) else {}
            for x in degrees:
                assert apply(higher, higher(x)) == {}
                assert apply(delta, higher(x)) == {}
                assert apply(higher, delta(x)) == {}
                for y in higher(x):
                    assert degrees[y] == degrees[x] + 1 - 2 * r
                    assert weights[y] <= weights[x]
                if weights[x] == 0:
                    assert higher(x) == {}
            actual = negative_dimensions(degrees, {1: delta, r: higher}, maximum)
            expected = {n: pure[n] - (1 if n >= 2 * r + 2 and n % 2 == 0 else 0)
                                    - (1 if n >= 2 * r + 3 and n % 2 == 1 else 0)
                        for n in pure}
            check("Arbitrarily late higher differential model", actual == expected,
                  a=a, k=k, g=g, order=r, degrees_checked=maximum + 1)

    def cartan_higher(x):
        tag, n, i = x
        return {("s", n + 1, 0): Q((n + 1) ** 3, 270)} if tag == "tau" else {}

    actual = negative_dimensions(degrees, {1: delta, 3: cartan_higher}, maximum)
    check("Conditional Cartan-normal negative dimensions",
          all(actual[n] == expected_cartan_negative(a, k, g, n) for n in actual),
          a=a, k=k, g=g, degrees_checked=maximum + 1)


def staircase(order):
    e, p = "e", "p"
    degrees = {e: 2 * order + 2, p: 3}
    for i in range(1, order):
        degrees[f"x{i}"] = 2 * order + 2 - 2 * i
        degrees[f"y{i}"] = degrees[f"x{i}"] + 1

    def b(x):
        return {"y" + x[1:]: Q(1)} if x.startswith("x") else {}

    def B(x):
        if x == e:
            return {"y1": Q(1)}
        if x.startswith("x"):
            i = int(x[1:])
            return {f"y{i+1}": Q(1)} if i < order - 1 else {p: Q((-1) ** (order - 1))}
        return {}

    def D(px):
        q, x = px
        out = {(q, y): c for y, c in b(x).items()}
        for y, c in B(x).items():
            add(out, (q + 1, y), c)
        return out

    lift = {(0, e): Q(1)}
    lift.update({(i, f"x{i}"): Q((-1) ** i) for i in range(1, order)})
    check("Strict mixed staircase transgression",
          apply(D, lift) == {(order, p): Q(1)}, order=order)
    dims = negative_dimensions(degrees, {0: b, 1: B}, 2 * order + 8)
    expected = {n: (1 if n >= 3 and n % 2 and (n - 3) // 2 < order else 0)
                for n in dims}
    check("Strict mixed staircase negative homology", dims == expected, order=order)


def rescaling():
    # Use rational lambda,gamma with rational square root; this audits all towers.
    lam, gamma, c = Q(4), Q(36), Q(1, 270)
    b = Q(3)
    cp = c * lam / gamma
    check("Cup scaling AD and BC", lam * b * b == gamma)
    for j in range(1, 9):
        check("Higher scalar transformation", c * j ** 3 * lam ** j ==
              cp * j ** 3 * lam ** (j - 1) * gamma, winding=j)


def main():
    for b2 in (1, 2, 5):
        for d in (198, 270):
            for j in (1, 2, 3, 5):
                cartan_model(b2, d, j)
    for a, k, g in ((0, 0, 1), (0, 2, 1), (2, 0, 2), (1, 2, 3)):
        test_ring(a, k, g)
    # Large geometric dimensions are checked by sparse matrices through degree 14.
    test_ring(2, 445, 152, maximum=14)
    for r in (2, 3, 5, 8):
        staircase(r)
    rescaling()
    certificate = {
        "status": "PASS", "arithmetic": "exact rational, Python standard library only",
        "check_count": len(CHECKS), "checks": CHECKS,
        "scope": "Finite algebra checks only; the v11 additive S1 theorem has a separate proof. These tests do not establish geometric comparisons.",
        "example": {"a": 2, "k": 445, "g": 152,
                    "bv_homology_dimensions_0_to_12": [expected_bv(2, 445, 152, n) for n in range(13)],
                    "pure_bv_negative_dimensions_0_to_12": [expected_pure_negative(2, 445, 152, n) for n in range(13)],
                    "additive_normal_form_negative_dimensions_0_to_12": [expected_cartan_negative(2, 445, 152, n) for n in range(13)]}
    }
    destination = Path(__file__).resolve().with_name("cyclic_verification_exact.json")
    destination.write_text(json.dumps(certificate, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"PASS: {len(CHECKS)} exact checks.")
    print("24 local Cartan models; 5 cup/BV rank cases (including a=2,k=445,g=152).")
    print("15 higher-operation countermodels; 4 strict mixed staircases; 8 scalar tower checks.")
    print("All degree-truncated cohomology computations include the next-degree target.")
    print("Analytic Floer comparison and cup-normalized/integral u-linear naturality are not tested.")
    print(f"Certificate: {destination.name}")


if __name__ == "__main__":
    main()
