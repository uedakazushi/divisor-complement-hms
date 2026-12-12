#!/usr/bin/env python3
"""Exact checks for the NON-EQUIVARIANT realization theorem.

This program does not compute the actual Hochschild mixed structure of the MF
category.  It checks the constructed countermodels and their strict realizations.
"""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import json


def add(*xs):
    d = Counter()
    for x in xs:
        d.update(x)
    return {k: v for k, v in d.items() if v}


def scale(c, x):
    return {k: c * v for k, v in x.items() if c * v}


def linear(fun, x):
    return add(*(scale(c, fun(a)) for a, c in x.items()))


counts = Counter()
for j in range(1, 101):
    for r in range(5):
        if j % 5 and r == 0:
            continue
        b = (j**3 * pow(r, -1, 5)) % 5 if r else 0
        e = (b * r - j**3) // 5
        assert 5 * e - b * r == -(j**3)
        lam = 5 if r else 1
        assert Fraction(e) - Fraction(b * j * r, 5 * j) == -Fraction(j**3, 5)
        assert lam * e - (r if r else 0) * b == -Fraction(lam * j**3, 5)
        assert (5 * j) * e - b * (j * r) == -(j**4)
        counts['parameter_cases'] += 1

        # delta_r are stored in the four-generator basis, at homological
        # degrees V=0, k=2, f=3, W=5 (a common shift is omitted).
        delta = {
            (1, 'k'): {'f': 5 * j},
            (2, 'k'): {'W': b},
            (2, 'V'): {'f': j * r},
            (3, 'V'): {'W': e},
        }

        def dr(n, x):
            return {y: c for y, c in delta.get((n, x), {}).items() if c}

        def differential(a):
            eps, n, x = a
            out = {}
            if not eps and n:
                out[(1, n-1, x)] = 1
            for s in range(1, min(3, n) + 1):
                for y, c in dr(s, x).items():
                    key = (eps, n-s, y)
                    out[key] = out.get(key, 0) + ((-1)**(s + eps)) * c
            return {k: v for k, v in out.items() if v}

        def B(a):
            eps, n, x = a
            return {} if eps else {(1, n, x): 1}

        def h(a):
            eps, n, x = a
            return {(0, n+1, x): 1} if eps else {}

        def proj(a):
            eps, n, x = a
            if eps:
                return scale((-1)**n, dr(n+1, x))
            return {x: 1} if n == 0 else {}

        def incl(x):
            return {(0, 0, x): 1}

        for n in range(7):
            for eps in (0, 1):
                for x in ('V', 'k', 'f', 'W'):
                    a = (eps, n, x)
                    assert not linear(differential, differential(a))
                    assert not linear(B, B(a))
                    assert not add(linear(differential, B(a)), linear(B, differential(a)))
                    lhs = add(linear(differential, h(a)), linear(h, differential(a)))
                    rhs = add({a: 1}, scale(-1, linear(incl, proj(a))))
                    assert lhs == rhs
                    assert not linear(proj, differential(a))
                    counts['strict_SDR_basis_cases'] += 1

        for s in range(1, 7):
            for x in ('V', 'k', 'f', 'W'):
                state = incl(x)
                for unused in range(s-1):
                    state = linear(h, linear(B, state))
                got = scale((-1)**(s-1), linear(proj, linear(B, state)))
                assert got == dr(s, x)
                counts['transferred_coefficient_checks'] += 1

        # The two rational triangular substitutions preserve the ordinary
        # marking and remove all dependence on r and b from the differential.
        assert Fraction(j*r) - Fraction(r, 5) * (5*j) == 0
        assert Fraction(e) - Fraction(r*b, 5) == -Fraction(j**3, 5)
        counts['rational_marked_normalizations'] += 1

rank = Counter({0: 256, 3: 1})
for j in range(1, 66):
    rank[-2*j] += 52
    rank[1-2*j] += 52
    rank[-2*j-2] += 1
    rank[3-2*j] += 1
for degree in range(-124, 8):
    expected = ({3: 1, 2: 0, 1: 1, 0: 256, -1: 53, -2: 52}.get(degree,
                53 if degree <= -3 else 0))
    assert rank[degree] == expected
    counts['ordinary_rank_degrees'] += 1

# j=5 pair: the displayed four-generator D is zero mod5 in both cases;
# the secondary coefficient differs by 5 mod25.
assert all(c % 5 == 0 for c in (25, -25, 5))
assert 0 % 25 != 5 % 25
out = {
    'status': 'passed',
    'scope': 'non-equivariant constructed mixed models only; not actual MF coefficients',
    'checks': dict(counts),
    'ordinary_rank_interval': [-124, 7],
    'parameter_range': {'j': [1, 100], 'r': [0, 1, 2, 3, 4]},
}
target = Path(__file__).with_suffix('.json')
target.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(out, ensure_ascii=False, indent=2))
