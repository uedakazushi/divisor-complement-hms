#!/usr/bin/env python3
"""Exact finite checks for the v14 graded-generation presentation.
These checks do not prove descent, contraction, devissage, or generation.
"""
from fractions import Fraction
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json


def determinant(rows):
    a = [[Fraction(x) for x in row] for row in rows]
    out = Fraction(1)
    for i in range(len(a)):
        j = next((j for j in range(i, len(a)) if a[j][i]), None)
        if j is None:
            return 0
        if j != i:
            a[i], a[j] = a[j], a[i]
            out = -out
        p = a[i][i]
        out *= p
        for j in range(i + 1, len(a)):
            scale = a[j][i] / p
            for k in range(i + 1, len(a)):
                a[j][k] -= scale * a[i][k]
            a[j][i] = 0
    assert out.denominator == 1
    return int(out)


def add(v, w, modulus=5):
    return tuple((x + y) % modulus for x, y in zip(v, w))


def scale(n, v, modulus=5):
    return tuple((n * x) % modulus for x in v)


def main():
    rel = [[5 * (j == i) - 1 for j in range(5)] for i in range(1, 5)]
    assert all(sum(row) == 0 for row in rel)
    torsion_order = 0
    for cols in combinations(range(5), 4):
        torsion_order = gcd(torsion_order, abs(determinant([[row[j] for j in cols] for row in rel])))
    assert torsion_order == 125
    chi = [5, 0, 0, 0, 0]
    character_period_order = abs(determinant(rel + [chi]))
    assert character_period_order == 625

    t = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (4, 4, 4)]
    zero = (0, 0, 0)
    assert all(scale(5, v) == zero for v in t)
    assert add(add(t[0], t[1]), add(t[2], t[3])) == zero
    T = set(product(range(5), repeat=3))
    for v in t:
        assert {add(lam, v) for lam in T} == T
        for lam in T:
            cur = lam
            for _ in range(5):
                cur = add(cur, v)
            assert cur == lam

    charts = []
    for anchor, pivot in combinations(range(1, 5), 2):
        residual = [i for i in range(1, 5) if i not in (anchor, pivot)]
        # Laurent substitution coordinates (v,a,b,c): y_pivot=v,
        # y0=a/v, y_residual=(b,c), u=v^5.
        substitution = {
            anchor: (0, 0, 0, 0), pivot: (1, 0, 0, 0),
            residual[0]: (0, 0, 1, 0), residual[1]: (0, 0, 0, 1),
            0: (-1, 1, 0, 0),
        }
        monomials = {}
        for i in range(1, 5):
            ex = tuple(5 * n for n in substitution[i])
            monomials[ex] = monomials.get(ex, 0) + 1
        ex = tuple(sum(substitution[i][j] for i in range(5)) for j in range(4))
        monomials[ex] = monomials.get(ex, 0) + 1
        expected = {(0, 0, 0, 0): 1, (5, 0, 0, 0): 1,
                    (0, 0, 5, 0): 1, (0, 0, 0, 5): 1, (0, 1, 1, 1): 1}
        assert monomials == expected
        # Residual weights of (u,a,b,c) are 0,(-1,-1),(1,0),(0,1).
        weights = [(0, 0), (4, 4), (1, 0), (0, 1)]
        V = {(0, 0, 0, 0): 1, (1, 0, 0, 0): 1,
             (0, 0, 5, 0): 1, (0, 0, 0, 5): 1, (0, 1, 1, 1): 1}
        for powers in V:
            assert all(sum(powers[i] * weights[i][j] for i in range(4)) % 5 == 0 for j in range(2))
        derivative = {tuple(powers[j] - (j == 0) for j in range(4)): coefficient * powers[0]
                      for powers, coefficient in V.items() if powers[0]}
        assert derivative == {(0, 0, 0, 0): 1}
        charts.append({'anchor': anchor, 'pivot': pivot, 'residual': residual,
                       'potential': '1+u+b^5+c^5+a*b*c', 'partial_u': 1})

    known = set(product(range(4), repeat=4))
    increments = []
    for coordinate in range(4):
        before = len(known)
        for other_digits in product(range(5), repeat=3):
            line = []
            for digit in range(5):
                item = list(other_digits)
                item.insert(coordinate, digit)
                line.append(tuple(item))
            if all(item in known for item in line[:4]):
                known.add(line[4])
        increments.append(len(known) - before)
    assert increments == [64, 80, 100, 125]
    assert known == set(product(range(5), repeat=4))

    result = {
        'status': 'passed',
        'character_lattice_torsion_order': torsion_order,
        'character_quotient_by_chi_order': character_period_order,
        'torsion_permutation_count': 125,
        'all_four_permutations_order_five': True,
        'product_of_four_permutations': 'identity',
        'pair_charts': charts,
        'generation_filtration_seed_size': 256,
        'generation_filtration_increments': increments,
        'generation_filtration_closure_size': len(known),
        'scope': 'Exact integer identities and finite character/filtration combinatorics only.',
        'not_verified_by_this_script': [
            'fppf descent and connection contraction',
            'graded MF/singularity comparison over regular bases',
            'local-to-global homotopy and devissage proof',
            'integer HMS or Hochschild/Connes groups',
        ],
    }
    target = Path(__file__).with_name('generation_exact.json')
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'status': 'passed', 'charts': len(charts),
                      'seed': 256, 'closure': len(known), 'output': str(target)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
