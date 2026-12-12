#!/usr/bin/env python3
"""Exact signed Clifford certificate for v15, using the standard library.

This verifies the finite algebraic identities. It does not substitute for
the proof of the formal image theorem, generation, or Floer comparison.
"""
from collections import defaultdict
from pathlib import Path
import json

def add(a, b):
    out = dict(a)
    for monomial, coefficient in b.items():
        out[monomial] = out.get(monomial, 0) + coefficient
    return {m: c for m, c in out.items() if c}

def mul(a, b):
    out = defaultdict(int)
    for u, c in a.items():
        for v, d in b.items():
            out[tuple(x + y for x, y in zip(u, v))] += c * d
    return {m: c for m, c in out.items() if c}

def variable(n, j):
    exponent = [0] * n
    exponent[j] = 1
    return {tuple(exponent): 1}

def scale(a, coefficient):
    return {m: coefficient * c for m, c in a.items() if coefficient * c}

def mmul(a, b):
    out = {}
    right = defaultdict(list)
    for (j, k), polynomial in b.items():
        right[j].append((k, polynomial))
    for (i, j), p in a.items():
        for k, q in right[j]:
            key = (i, k)
            out[key] = add(out.get(key, {}), mul(p, q))
    return {key: value for key, value in out.items() if value}

def madd(a, b):
    out = dict(a)
    for key, value in b.items():
        out[key] = add(out.get(key, {}), value)
    return {key: value for key, value in out.items() if value}

def derivative(a, j):
    out = {}
    for m, c in a.items():
        if m[j]:
            v = list(m)
            v[j] -= 1
            out[tuple(v)] = c * m[j]
    return out

def mpow(p, exponent):
    n = len(next(iter(p)))
    out = {(0,) * n: 1}
    for _ in range(exponent):
        out = mul(out, p)
    return out

certificates = []
for d in range(1, 6):
    n = 2 * d + 1
    z = variable(n, 2 * d)
    a = [variable(n, j) for j in range(d)]
    b = [variable(n, d + j) for j in range(d)]
    beta = {}
    theta = []
    iota = []
    for j in range(d):
        th, io = {}, {}
        for mask in range(1 << d):
            sign = (-1) ** bin(mask & ((1 << j) - 1)).count('1')
            if mask & (1 << j):
                io[(mask ^ (1 << j), mask)] = {(0,) * n: sign}
            else:
                th[(mask | (1 << j), mask)] = {(0,) * n: sign}
        theta.append(th)
        iota.append(io)
        for key, signpoly in io.items():
            beta[key] = add(beta.get(key, {}), mul(a[j], signpoly))
        for key, signpoly in th.items():
            beta[key] = add(beta.get(key, {}), mul(mul(b[j], z), signpoly))
    fz = {}
    for aj, bj in zip(a, b):
        fz = add(fz, mul(mul(aj, bj), z))
    assert mmul(beta, beta) == {(i, i): fz for i in range(1 << d)}
    ident = {(i, i): {(0,) * n: 1} for i in range(1 << d)}
    for i in range(d):
        for j in range(d):
            assert madd(mmul(iota[i], theta[j]), mmul(theta[j], iota[i])) == (ident if i == j else {})
            assert madd(mmul(iota[i], iota[j]), mmul(iota[j], iota[i])) == {}
            assert madd(mmul(theta[i], theta[j]), mmul(theta[j], theta[i])) == {}
    # Every off-diagonal nonzero entry changes parity: it anticommutes
    # with the parity sign multiplying the original differential.
    assert all((bin(row).count('1') - bin(col).count('1')) % 2 == 1 for row, col in beta)
    certificates.append({"exterior_generators": d, "matrix_rank": 1 << d,
                         "square_is_sum_aibi_times_z": True,
                         "all_signed_Clifford_relations": True})

n = 3
D, q, z = (variable(n, j) for j in range(n))
one = {(0,) * n: 1}
derivative_checks = []
for e in range(2, 8):
    f = add(mpow(q, e), scale(mpow(q, e + 1), 2))
    f_over_q = add(mpow(q, e - 1), scale(mpow(q, e), 2))
    matrix = {(0, 0): D, (0, 1): q, (1, 0): mul(f_over_q, z),
              (1, 1): scale(D, -1)}
    square = add(mul(D, D), mul(f, z))
    assert mmul(matrix, matrix) == {(0, 0): square, (1, 1): square}
    c = {(1, 0): one}
    assert madd(mmul(matrix, c), mmul(c, matrix)) == {(0, 0): q, (1, 1): q}
    dm = {key: derivative(p, 1) for key, p in matrix.items() if derivative(p, 1)}
    dz = mul(derivative(f, 1), z)
    assert madd(mmul(matrix, dm), mmul(dm, matrix)) == {(0, 0): dz, (1, 1): dz}
    derivative_checks.append(e)

report = {"arithmetic": "exact polynomials over Z; no floating point",
          "Clifford_certificates": certificates,
          "doubling_and_derivative_orders": derivative_checks,
          "scope": "Finite identities only. General proofs are in paper III."}
path = Path(__file__).with_name("uncurved_image_exact.json")
path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(report, ensure_ascii=False, indent=2))
