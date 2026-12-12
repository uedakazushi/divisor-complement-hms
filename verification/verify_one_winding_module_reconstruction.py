#!/usr/bin/env python3
"""Exact independent presentation-matrix check of the one-winding theorem.

Only the standard library is used. This checks finite algebra, not a Floer
comparison or geometric realization of the unimodular lattice data.
"""
from functools import reduce
from itertools import combinations, permutations
from math import gcd
import json


def det(matrix):
    n = len(matrix)
    result = 0
    for permutation in permutations(range(n)):
        inversions = sum(permutation[i] > permutation[j]
                         for i in range(n) for j in range(i+1, n))
        term = -1 if inversions % 2 else 1
        for i in range(n):
            term *= matrix[i][permutation[i]]
        result += term
    return result


def torsion_order_full_column_rank(matrix):
    """Order of coker torsion is gcd of all maximal minors."""
    n = len(matrix[0])
    minors = [abs(det([matrix[i] for i in rows]))
              for rows in combinations(range(len(matrix)), n)]
    result = reduce(gcd, minors)
    assert result > 0
    return result


def primitive_left_nullvector(matrix):
    """For an (n+1) x n matrix, use the alternating maximal minors."""
    n = len(matrix[0])
    assert len(matrix) == n+1
    vector = [(-1)**i * det([row for r, row in enumerate(matrix) if r != i])
              for i in range(n+1)]
    content = reduce(gcd, map(abs, vector))
    assert content > 0
    vector = [x//content for x in vector]
    assert all(sum(vector[r]*matrix[r][c] for r in range(n+1)) == 0
               for c in range(n))
    return vector


cases = 0
forms = [[[1, 0], [0, 1]], [[1, 0], [0, -1]], [[0, 1], [1, 0]]]
for Q in forms:
    b = len(Q)
    for a in range(1, 5):
        for c in range(1, 5):
            if gcd(a, c) != 1:
                continue
            h0 = [a, c]
            D = sum(h0[i]*Q[i][k]*h0[k] for i in range(b) for k in range(b))
            if D <= 0:
                continue
            for m in range(1, 5):
                h = [m*x for x in h0]
                d = m*m*D
                for j in range(1, 13):
                    relation2 = [[x] for x in h] + [[-j]]
                    u = [0, 0, 1]
                    g_observed = torsion_order_full_column_rank(relation2)
                    enlarged = [relation2[i]+[u[i]] for i in range(b+1)]
                    enlarged_torsion = torsion_order_full_column_rank(enlarged)
                    div_u = enlarged_torsion // g_observed
                    assert g_observed * div_u == m

                    # Degree-four generators: z, M*u, u^2.
                    # Relations: h*x - j*x*u, h*u - j*u^2.
                    relation4 = [[0]*(b+1) for _ in range(b+2)]
                    for i in range(b):
                        relation4[0][i] = sum(h[k]*Q[k][i] for k in range(b))
                        relation4[i+1][i] = -j
                        relation4[i+1][b] = h[i]
                    relation4[b+1][b] = -j
                    tor4 = torsion_order_full_column_rank(relation4)
                    assert tor4 % j**(b-1) == 0
                    rho = tor4 // j**(b-1)
                    free_quotient = primitive_left_nullvector(relation4)
                    div_u2 = abs(free_quotient[-1])
                    assert rho * div_u2 == d
                    assert rho == gcd(j*j, m*j, d)
                    assert rho == gcd(d, j*gcd(m, j))
                    cases += 1

identity_cases = 0
for m in range(1, 21):
    for D in range(1, 31):
        d = m*m*D
        for j in range(1, 41):
            g = gcd(m, j)
            rho = g*g*gcd(D, j//g)
            assert rho == gcd(j*j, m*j, d)
            assert (rho == d) == (j % (d//m) == 0)
            identity_cases += 1

print(json.dumps({
    'status': 'PASS',
    'independent_unimodular_presentation_cases': cases,
    'arithmetic_identity_cases': identity_cases,
    'scope': 'Integral presentation matrices and arithmetic only; no Floer comparison.'
}, indent=2))
