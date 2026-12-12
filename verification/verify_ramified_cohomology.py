#!/usr/bin/env python3
"""Finite exact checks for v16_generation_analysis.md (Python stdlib only).

This does not prove the End-to-graph SDR, MF generation, or A-side comparisons.
It checks the explicit integer basis changes, Clifford conjugation, group-ring
identities through a stated q-adic order, and the graded cohomology counts.
"""
from pathlib import Path
from math import comb, gcd
import json


def add(a, b):
    c = dict(a)
    for k, v in b.items():
        c[k] = c.get(k, 0) + v
        if c[k] == 0:
            del c[k]
    return c


def scale(a, n):
    return {k: n*v for k, v in a.items() if n*v}


# Polynomials in q,x, with exact integer coefficients.
def pmul(a, b):
    c = {}
    for (u, v), av in a.items():
        for (r, s), bv in b.items():
            key = (u+r, v+s)
            c[key] = c.get(key, 0) + av*bv
    return {k: v for k, v in c.items() if v}


def madd(a, b):
    c = dict(a)
    for key, val in b.items():
        c[key] = add(c.get(key, {}), val)
        if not c[key]:
            del c[key]
    return c


def mscale(a, p):
    return {key: pmul(val, p) for key, val in a.items() if pmul(val, p)}


def mmul(a, b):
    c = {}
    byrow = {}
    for (k, j), val in b.items():
        byrow.setdefault(k, []).append((j, val))
    for (i, k), av in a.items():
        for j, bv in byrow.get(k, []):
            c[(i, j)] = add(c.get((i, j), {}), pmul(av, bv))
    return {k: v for k, v in c.items() if v}


def exterior_operator(index, contraction=False):
    ans = {}
    for mask in range(16):
        occupied = bool(mask & (1 << index))
        if occupied != contraction:
            continue
        sign = -1 if (mask & ((1 << index)-1)).bit_count() % 2 else 1
        out = mask ^ (1 << index)
        ans[(out, mask)] = {(0, 0): sign}
    return ans


identity = {(i, i): {(0, 0): 1} for i in range(16)}
epsilon = exterior_operator(0)
iota1 = exterior_operator(0, True)
iota4 = exterior_operator(3, True)
double_iota = mmul(iota1, iota4)
assert not mmul(double_iota, double_iota)
assert not mmul(mmul(double_iota, epsilon), double_iota)
commutator = madd(mmul(epsilon, double_iota), mscale(mmul(double_iota, epsilon), {(0, 0): -1}))
assert commutator == iota4
U = madd(identity, mscale(double_iota, {(2, 3): -1}))
U_inverse = madd(identity, mscale(double_iota, {(2, 3): 1}))
assert mmul(U_inverse, U) == identity
D = madd(mscale(epsilon, {(1, 1): 1}), mscale(iota4, {(3, 4): 1}))
assert mmul(mmul(U_inverse, D), U) == mscale(epsilon, {(1, 1): 1})


def imul(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def det(a):
    if not a:
        return 1
    return sum(((-1)**j)*a[0][j]*det([row[:j]+row[j+1:] for row in a[1:]])
               for j in range(len(a)))


cyclic_difference = [[int(i == j)-int(i == (j+1) % 5) for j in range(5)] for i in range(5)]
domain = [[int(i == j) if j < 4 else 1 for j in range(5)] for i in range(5)]
codomain = [[int(i == j)-int(i == j+1) if j < 4 else int(i == 4)
             for j in range(5)] for i in range(5)]
smith = [[int(i == j and i < 4) for j in range(5)] for i in range(5)]
assert det(domain) == det(codomain) == 1
assert imul(cyclic_difference, domain) == imul(codomain, smith)


# Group ring Z[q]/q^(ORDER+1)[(Z/5)^3]. Exponents of p are reduced modulo 5.
ORDER = 10
one = {(0, 0, 0, 0): 1}
q = {(1, 0, 0, 0): 1}


def gmul(a, b):
    c = {}
    for ka, av in a.items():
        for kb, bv in b.items():
            n = ka[0]+kb[0]
            if n > ORDER:
                continue
            key = (n,) + tuple((ka[i]+kb[i]) % 5 for i in range(1, 4))
            c[key] = c.get(key, 0) + av*bv
    return {k: v for k, v in c.items() if v}


def gpow(a, n):
    out = one
    for _ in range(n):
        out = gmul(out, a)
    return out


def gprod(items):
    out = one
    for a in items:
        out = gmul(out, a)
    return out


def augment(a):
    out = {}
    for (n, _, _, _), val in a.items():
        key = (n, 0, 0, 0)
        out[key] = out.get(key, 0)+val
    return {k: v for k, v in out.items() if v}


h = one
for _ in range(ORDER+1):
    h = add(one, gmul(q, add(scale(one, 3), gpow(h, 5))))
assert h == add(one, gmul(q, add(scale(one, 3), gpow(h, 5))))
v = [one, one, one, h]
u = [gmul(q, vi) for vi in v]
phi = {}
for ui in u:
    phi = add(phi, gpow(ui, 5))
phi = add(phi, scale(gprod(u), -1))
assert add(phi, gpow(q, 4)) == {}

p = [{(0, 1, 0, 0): 1}, {(0, 0, 1, 0): 1}, {(0, 0, 0, 1): 1}, {(0, 4, 4, 4): 1}]
assert gprod(p) == one
norms = []
for pi in p:
    assert gpow(pi, 5) == one
    norm = {}
    for j in range(5):
        norm = add(norm, gpow(pi, j))
    norms.append(norm)
norm_T = gprod(norms[:3])
assert len(norm_T) == 125
assert all(coef == 1 for coef in norm_T.values())
assert augment(norm_T) == scale(one, 125)
for pi in p:
    assert gmul(pi, norm_T) == norm_T

e = []
a = []
prefix = one
for i in range(4):
    ei = add(gmul(gmul(q, gpow(v[i], 4)), norms[i]),
             scale(gmul(gprod([v[j] for j in range(4) if j != i]), prefix), -1))
    e.append(ei)
    a.append(gmul(v[i], add(one, scale(p[i], -1))))
    prefix = gmul(prefix, p[i])
relation = {}
for ai, ei in zip(a, e):
    relation = add(relation, gmul(ai, ei))
assert relation == {}

leading_inverse = scale(p[3], -1)
positive = add(gmul(e[3], leading_inverse), scale(one, -1))
series = {}
for j in range(ORDER+1):
    series = add(series, scale(gpow(positive, j), (-1)**j))
e4_inverse = gmul(leading_inverse, series)
assert gmul(e[3], e4_inverse) == one
gradient_unit = add(scale(gmul(q, gpow(h, 4)), 5), scale(one, -1))
assert augment(e[3]) == gradient_unit
assert gradient_unit[(0, 0, 0, 0)] == -1
# In characteristic five the norm vector remains nonzero although its augmentation vanishes.
assert any(c % 5 for c in norm_T.values())
assert all(c % 5 == 0 for c in augment(norm_T).values())


# A tuple is (free rank, R/(q) multiplicity, R/(q^3) multiplicity).
def weight_count(w):
    free = torsion1 = torsion3 = 0
    for j in range(4):
        if w >= 3*j and (w-3*j) % 2 == 0:
            power = (w-3*j)//2
            if power < 4:
                free += comb(3, j)
            else:
                torsion3 += comb(3, j)
    for j in range(4):
        exterior_length = j+1
        if w >= 3*exterior_length and (w-3*exterior_length) % 2 == 0:
            power = (w-3*exterior_length)//2
            if power == 0:
                free += 124*comb(3, j)
            else:
                torsion1 += 124*comb(3, j)
    return free, torsion1, torsion3


def et(n):
    return weight_count(5*n)


def er(n):
    return tuple(sum(weight_count(5*n+2*(s-r))[j] for r in range(5) for s in range(5))
                 for j in range(3))


def special_weight(w):
    return sum(125*comb(4, j) for j in range(5)
               if w >= 3*j and (w-3*j) % 2 == 0)


def special_et(n):
    return special_weight(5*n)


def special_er(n):
    return sum(special_weight(5*n+2*(s-r)) for r in range(5) for s in range(5))


for family, special in [(et, special_et), (er, special_er)]:
    for n in range(-3, 13):
        current, following = family(n), family(n+1)
        assert sum(current)+following[1]+following[2] == special(n)
assert [et(n)[0] for n in range(4)] == [1, 3, 3, 1]
assert [er(n)[0] for n in range(-1, 5)] == [127, 767, 1666, 1666, 767, 127]
assert sum(er(n)[0] for n in range(-2, 7)) == 5120
for n in range(-3, 8):
    assert er(n)[0] == er(3-n)[0]
assert sum(comb(3, j)*4**j for j in range(1, 4)) == 124

report = {
    'status': 'passed',
    'arithmetic': 'exact integers; Python standard library only',
    'checks': {
        'cyclic_difference_integer_basis_determinants': [det(domain), det(codomain)],
        'cyclic_difference_smith_diagonal': [1, 1, 1, 1, 0],
        'clifford_conjugation_matrix_size': 16,
        'clifford_conjugation': 'U^-1(q*x*epsilon1+q^3*x^4*iota4)U=q*x*epsilon1',
        'formal_curve_verified_mod_q_power': ORDER+1,
        'group_ring': 'Z[q]/q^11[(Z/5)^3]',
        'group_ring_fourth_wedge_coefficient': 0,
        'e4_inverse_verified': True,
        'gradient_unit_constant_coefficient': -1,
        'norm_vector_primitive_over_Z': True,
        'norm_vector_nonzero_in_char5_but_augmentation_zero': True,
        'short_blocks_count': 124,
        'universal_coefficient_degrees_checked': list(range(-3, 13)),
        'generic_ET_dimensions': [et(n)[0] for n in range(4)],
        'generic_ER_dimensions_degrees_minus1_to4': [er(n)[0] for n in range(-1, 5)],
        'generic_ER_total_dimension': 5120,
    },
    'table_column_order': ['free_R_rank', 'R_mod_q_multiplicity', 'R_mod_q3_multiplicity'],
    'ET_table_degrees_minus2_to8': {str(n): et(n) for n in range(-2, 9)},
    'ER_table_degrees_minus2_to8': {str(n): er(n) for n in range(-2, 9)},
    'proof_limits': [
        'The End-to-graph SDR is proved in the accompanying note, not by these checks.',
        'The full family is not represented by a huge truncated matrix or sampled numerically.',
        'Formal group-ring identities are checked only modulo q^11 here; the note gives exact algebraic proofs.',
        'Weight counts and UCT dimensions check the stated module decomposition, not a dg-algebra formality claim.',
        'No claim about universal Jacobian annihilators, relative generation, or A-side effectivity is tested.',
    ],
}
destination = Path(__file__).with_name('ramified_cohomology_exact.json')
destination.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n')
print(json.dumps({'status': report['status'], 'output': str(destination), 'generic_ER_total_dimension': 5120}))
