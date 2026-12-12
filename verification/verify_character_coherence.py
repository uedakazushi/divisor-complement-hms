#!/usr/bin/env python3
"""Independent finite check of the character-coherence obstruction space.

This is exact arithmetic over F_5, not an actual bar/MF secondary-operation
calculation.  In particular it does not determine c_5.

The proven cyclic presentation of P gives
P/5P = F_5[x,y,z]/(x^4,y^4,z^4,((1+x)(1+y)(1+z)-1)^4).
We compute its dimension and the simultaneous kernel of x,y,z.  Since P^H=0,
the latter is H^1(H,P)[5].  The accompanying proof independently shows that
5 H^1(H,P)=0 and H^1(H,P)=(F_5)^2.
"""
from __future__ import annotations

from itertools import product
from pathlib import Path
import argparse
import json

PRIME = 5
MONOMIALS = tuple(product(range(4), repeat=3))


def multiply(a, b):
    ans = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            mon = tuple(x+y for x, y in zip(ma, mb))
            if max(mon) >= 4:
                continue
            ans[mon] = (ans.get(mon, 0) + ca*cb) % PRIME
    return {mon: c for mon, c in ans.items() if c}


def vector(poly):
    return [poly.get(mon, 0) % PRIME for mon in MONOMIALS]


def rref(matrix):
    matrix = [row[:] for row in matrix if any(row)]
    pivots = []
    r = 0
    ncols = len(matrix[0]) if matrix else 0
    for c in range(ncols):
        pivot = next((i for i in range(r, len(matrix)) if matrix[i][c]), None)
        if pivot is None:
            continue
        matrix[r], matrix[pivot] = matrix[pivot], matrix[r]
        inverse = pow(matrix[r][c], -1, PRIME)
        matrix[r] = [inverse*x % PRIME for x in matrix[r]]
        for i in range(len(matrix)):
            if i != r and matrix[i][c]:
                coeff = matrix[i][c]
                matrix[i] = [(a-coeff*b) % PRIME
                             for a, b in zip(matrix[i], matrix[r])]
        pivots.append(c)
        r += 1
    return matrix[:r], pivots


def matvec(matrix, vec):
    return [sum(a*b for a, b in zip(row, vec)) % PRIME for row in matrix]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path,
                        default=Path(__file__).with_name('character_coherence_exact.json'))
    args = parser.parse_args()

    h = {mon: 1 for mon in product(range(2), repeat=3) if any(mon)}
    h4 = multiply(multiply(h, h), multiply(h, h))
    raw_relations = [vector(multiply(h4, {mon: 1})) for mon in MONOMIALS]
    relations, relation_pivots = rref(raw_relations)
    free = [i for i in range(64) if i not in relation_pivots]
    assert len(relation_pivots) == 12
    assert len(free) == 52

    def project(vec):
        vec = vec[:]
        for row, c in zip(relations, relation_pivots):
            if vec[c]:
                coeff = vec[c]
                vec = [(a-coeff*b) % PRIME for a, b in zip(vec, row)]
        assert all(vec[c] == 0 for c in relation_pivots)
        return [vec[c] for c in free]

    assert all(not any(project(row)) for row in raw_relations)
    multiplication = []
    for axis in range(3):
        unit_mon = tuple(int(i == axis) for i in range(3))
        columns = [project(vector(multiply({MONOMIALS[c]: 1}, {unit_mon: 1})))
                   for c in free]
        multiplication.append([list(row) for row in zip(*columns)])

    # Check that all operators descend and satisfy the defining relations.
    for axis in range(3):
        unit_mon = tuple(int(i == axis) for i in range(3))
        for row in relations:
            poly = {mon: coeff for mon, coeff in zip(MONOMIALS, row) if coeff}
            assert not any(project(vector(multiply(poly, {unit_mon: 1}))))

    stacked = [row for matrix in multiplication for row in matrix]
    socle_rref, socle_pivots = rref(stacked)
    assert len(socle_pivots) == 50
    socle_basis = []
    for c in range(52):
        if c in socle_pivots:
            continue
        vec = [0]*52
        vec[c] = 1
        for row, pivot in zip(socle_rref, socle_pivots):
            vec[pivot] = -row[c] % PRIME
        assert not any(matvec(stacked, vec))
        socle_basis.append(vec)
    assert len(socle_basis) == 2
    assert len(rref(socle_basis)[1]) == 2

    # These sparse representatives make the two independent classes inspectable.
    expected = [
        {(3,0,3): 2, (3,1,2): 3, (3,2,1): 2,
         (3,2,2): 2, (3,3,0): 3, (3,3,1): 1},
        {(3,3,2): 1},
    ]
    assert [project(vector(poly)) for poly in expected] == socle_basis

    data = {
        'status': 'passed',
        'scope': 'Independent exact mod-5 lattice/cohomology check; no actual MF c_5 computed',
        'field': PRIME,
        'ambient_dimension': 64,
        'relation_rank': 12,
        'quotient_dimension': 52,
        'stacked_multiplication_rank': 50,
        'socle_dimension': 2,
        'relation_pivot_monomials': [MONOMIALS[c] for c in relation_pivots],
        'quotient_basis_monomials': [MONOMIALS[c] for c in free],
        'relation_rref': relations,
        'socle_pivots': socle_pivots,
        'socle_rref': socle_rref,
        'socle_representatives': [
            [{'exponents': mon, 'coefficient': coeff} for mon, coeff in poly.items()]
            for poly in expected
        ],
    }
    args.output.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({k: data[k] for k in
        ('status', 'scope', 'quotient_dimension', 'socle_dimension')}, ensure_ascii=False))


if __name__ == '__main__':
    main()
