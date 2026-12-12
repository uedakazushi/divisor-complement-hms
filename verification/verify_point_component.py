#!/usr/bin/env python3
"""Exact finite checks for the old thimble, the monomial quotients and one chain."""
import json
from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod, gcd
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O.")

axes = range(4)
masks = list(product(range(2), repeat=4))
characters = list(product(range(5), repeat=3))


def char(p):
    """Quotient by the diagonal. A coordinate function has weight -chi_i."""
    return tuple((p[j]-p[3]) % 5 for j in range(3))


def windows():
    data = json.loads(Path(__file__).with_name("global_triangulation_exact.json").read_text())
    local = data["facets"][0]
    rays = [tuple(p[1:]) for p in data["points"]]
    vertices = [tuple(5*int(i == j) for i in axes) for j in axes]
    inner = [tuple(1+int(i == j) for i in axes) for j in axes]
    center = {data["points"].index([0, *v]) for v in inner}
    at, = [i for i, t in enumerate(local["tetrahedra"]) if set(t) == center]
    support = local["support_coefficients"][at]
    for i, p in enumerate(data["points"]):
        if p[0]:
            continue
        gap = data["height"][i] - support[-1] - sum(a*b for a, b in zip(support[:3], rays[i]))
        assert gap >= 0 and (gap == 0) == (i in center)
    prefixes = set()
    for order in permutations(axes):
        current = list(vertices)
        for k, j in enumerate(order, start=1):
            raw = [5 if i in order[:k-1] else (k+1 if i == j else 1) for i in axes]
            a = [u//gcd(*raw) for u in raw]
            m = sum(a)
            assert m == (5, 10, 15, 4)[k-1]
            assert tuple(sum(a[i]*current[i][h] for i in axes)
                         for h in axes) == tuple(m*x for x in inner[j])
            if k == 1:
                degrees = {s: m-sum(v*t for v,t in zip(a,s)) if any(s) else 0
                           for s in masks}
                assert all(0 <= c < m for c in degrees.values())
                for s in masks:
                    for i in axes:
                        if s[i]:
                            t = tuple(v-int(i == h) for h, v in enumerate(s))
                            assert degrees[t]-degrees[s] == a[i]-m*int(sum(s) == 1)
            else:
                assert 0 < m-sum(a[i] for i in order[:k-1]) < m
            current[j] = inner[j]
            prefixes.add(frozenset(order[:k]))
    assert len(prefixes) == 15
    # The graph of allowed twists includes the nonexceptional fifth component.
    proper = [frozenset(s) for k in range(1, 5) for s in combinations(range(5), k)]
    reached = {frozenset([0])}
    for _ in range(5):
        reached |= {s for s in proper if any(len(s ^ t) == 1 for t in reached)}
    assert reached == set(proper) and len(reached) == 30
    print("24 star orders, 15 supported faces, 30 component sums")


def point_quotients():
    residues = [a for a in product(range(5), repeat=4) if sum(a) % 5 == 0]
    assert sorted(char(tuple(-x for x in a)) for a in residues) == characters
    counts = []
    steps = 0
    # Tensoring source and target by the same character cancels it from Hom.
    for ell in product(range(1, 5), repeat=4):
        if min(ell) != 1:
            continue
        counts.append(prod(ell))
        monomials = list(product(*(range(n) for n in ell)))
        assert [p for p in monomials if char(p) == (0,)*3] == [(0,)*4]
        for j in axes:
            if ell[j] == 4 or not any(i != j and ell[i] == 1 for i in axes):
                continue
            hits = []
            for s in masks:
                w = char(tuple(s[i]*ell[i] for i in axes))
                for p in monomials:
                    if p[j] == 0 and w == char(p[:j]+(ell[j],)+p[j+1:]):
                        hits.append((s,p))
            assert hits == [(tuple(int(i == j) for i in axes),(0,)*4)]
            steps += 1
    assert len(counts) == 175 and max(counts) == 64 and sum(counts) == 10**4-9**4
    print(len(characters)*len(counts), "quotients,", steps, "one-coordinate extensions")


def euler_bound():
    # Coefficients of (1-z^l)*sum_{p<r} z^{-p} in Z[z]/(z^5-1).
    from collections import Counter
    table = {}
    for l, r, b in product(range(1, 5),range(1, 5),range(5)):
        f = [0]*5
        for p in range(r):
            f[(-p-b)%5] += 1
            f[(l-p-b)%5] -= 1
        assert all(abs(v) <= 1 for v in f)
        table[l,r,b] = f
    lengths = [v for v in product(range(1, 5),repeat=4) if min(v) == 1]
    values = Counter()
    for ell,r in product(lengths, repeat=2):
        # Use a representative b with b[j]=0 at the chosen thin coordinate.
        j = r.index(1)
        a,c,d = [[table[ell[i], r[i], b] for b in range(5)] for i in axes if i!=j]
        h = ell[j]
        for x,y,z in product(a,c,d):
            values[x[0]*y[0]*z[0] - x[h]*y[h]*z[h]] += 1
    assert set(values) == set(range(-2,3)) and sum(values.values()) == 175**2 * 125
    print("old Euler numbers, multiplicities:", sorted(values.items()))


def chain():
    pairs = 0
    for d in range(2, 51):
        t = [Fraction(d-2*i, 8*d) for i in range(d+1)]
        y = [4*c/(1-4*c*c) for c in t]
        eta = [(a+b)/2 for a,b in zip(y, y[1:])]
        sides = [tuple(int(s < x) for s in eta) for x in y]
        for i, j in combinations(range(d+1), 2):
            crossings = [p-q for p,q in zip(sides[i], sides[j])]
            assert crossings == [int(i < h <= j) for h in range(1,d+1)]
            assert sum(crossings) == j-i
            pairs += 1
        for i in range(1,d):
            cuts = [k for k, x in enumerate(y) if eta[i-1] > x > eta[i]]
            assert cuts == [i]
            for w in (0,-1):
                first = [a-i*w for a in range(d-i)]
                second = [a+(d-i)*(1+w) for a in range(i)]
                assert sorted(first+second) == list(range(d))
    print(pairs, "ordered pairs i<j in chains, d=2..50")


if __name__ == "__main__":
    windows()
    point_quotients()
    euler_bound()
    chain()
