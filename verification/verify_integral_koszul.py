#!/usr/bin/env python3
"""Exact presentation checks for the v13 quintic Koszul model.

These checks detect matrix, sign, and character transcription errors.
They do not prove generation, Hochschild comparison, or integral HMS.
The all-coefficient cohomology and obstruction theorems have separate proofs.
"""

import itertools
import json
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def nonzero_smith(matrix):
    diagonal = smith_normal_form(matrix, domain=ZZ)
    return [abs(int(diagonal[i, i])) for i in range(min(diagonal.shape))
            if diagonal[i, i] != 0]


def zero_matrix(matrix):
    return all(sp.expand(entry) == 0 for entry in matrix)


relation = sp.Matrix([
    [5 * int(i == j) - 1 for j in range(5)] for i in range(1, 5)
])
assert nonzero_smith(relation) == [1, 5, 5, 5]
mod_chi = relation.col_join(sp.ones(1, 5))
assert nonzero_smith(mod_chi) == [1, 5, 5, 5, 5]

x = sp.symbols('x0:5')
x0, x1, x2, x3, x4 = x
w = [x1**4 + x0*x2*x3*x4, x2**4, x3**4, x4**4]
potential = sum(x[i]**5 for i in range(1, 5)) + sp.prod(x)
identity = sp.eye(16)
wedges, contractions = [], []
for i in range(4):
    wedge, contraction = sp.zeros(16), sp.zeros(16)
    for mask in range(16):
        sign = (-1)**sum(bool(mask & (1 << j)) for j in range(i))
        if mask & (1 << i):
            contraction[mask ^ (1 << i), mask] = sign
        else:
            wedge[mask | (1 << i), mask] = sign
    wedges.append(wedge)
    contractions.append(contraction)
    assert wedge*wedge == sp.zeros(16)
    assert contraction*contraction == sp.zeros(16)

for i, j in itertools.product(range(4), repeat=2):
    assert wedges[i]*wedges[j] + wedges[j]*wedges[i] == sp.zeros(16)
    assert contractions[i]*contractions[j] + contractions[j]*contractions[i] == sp.zeros(16)
    assert contractions[i]*wedges[j] + wedges[j]*contractions[i] == int(i == j)*identity

delta = sp.zeros(16)
for i in range(4):
    delta += x[i+1]*contractions[i] + w[i]*wedges[i]
assert zero_matrix(delta*delta - potential*identity)

a = sp.zeros(4)
for i in range(4):
    a[i, i] = x[i+1]**3
a[0, 1] = x0*x3*x4
etas = []
for i in range(4):
    assert sp.expand(sum(a[i,j]*x[j+1] for j in range(4)) - w[i]) == 0
    eta = contractions[i] - sum((a[i,j]*wedges[j] for j in range(4)), sp.zeros(16))
    assert zero_matrix(delta*eta + eta*delta)
    assert zero_matrix(eta*eta + a[i,i]*identity)
    etas.append(eta)
for i, j in itertools.product(range(4), repeat=2):
    assert zero_matrix(etas[i]*etas[j] + etas[j]*etas[i] + (a[i,j]+a[j,i])*identity)

# Canonical weights: e0=2g; t4=-(t1+t2+t3); alpha=5g.
torsion_weights = [(0,0,0), (1,0,0), (0,1,0), (0,0,1), (-1,-1,-1)]
variable_weights = [(2,)+t for t in torsion_weights]
theta_weights = [(-3,)+torsion_weights[i] for i in range(1,5)]
basis_weights = [tuple(sum(theta_weights[i][j] for i in range(4) if mask & (1 << i))
                       for j in range(4)) for mask in range(16)]
for row, column in itertools.product(range(16), repeat=2):
    if delta[row,column] == 0:
        continue
    for monomial, coefficient in sp.Poly(delta[row,column], *x).terms():
        weighted = [sum(monomial[i]*variable_weights[i][j] for i in range(5))
                    + basis_weights[row][j] - basis_weights[column][j]
                    for j in range(4)]
        assert weighted[0] == 5
        assert all(value % 5 == 0 for value in weighted[1:])

# All sixteen exterior supports, rather than sampled group elements.
torsion_zero_supports = []
for mask in range(16):
    t = [sum(torsion_weights[i+1][j] for i in range(4) if mask & (1 << i)) % 5
         for j in range(3)]
    if t == [0,0,0]:
        torsion_zero_supports.append(mask)
assert torsion_zero_supports == [0,15]
self_hom_fixture = {}
for degree in range(-6, 21):
    basis = []
    for mask in torsion_zero_supports:
        numerator = 5*degree - 3*mask.bit_count()
        if numerator >= 0 and numerator % 2 == 0:
            basis.append({'x0_exponent':numerator//2,'eta_support':mask})
    expected = 0 if degree < 0 or degree % 2 else (1 if degree < 4 else 2)
    assert len(basis) == expected
    self_hom_fixture[str(degree)] = basis
assert self_hom_fixture['2'] == [{'x0_exponent':5,'eta_support':0}]

# One-variable fivefold obstruction: exact polynomial, not numerical evaluation.
y, s = sp.symbols('y s')
theta = sp.Matrix([[0,0],[1,0]])
iota = sp.Matrix([[0,1],[0,0]])
delta_one = y*iota + y**4*theta
eta_one = iota-y**3*theta
b = s*eta_one+s**2*y**2*theta-s**3*y*theta+s**4*theta
assert zero_matrix(delta_one*b+b*delta_one+b*b-s**5*sp.eye(2))
assert sp.expand((y+s)*(y**4-s*y**3+s**2*y**2-s**3*y+s**4)-y**5-s**5) == 0

# Star volumes in the ordinary quintic's reflexive simplex.
vertices = [sp.eye(4)[:,i] for i in range(4)] + [-sp.ones(4,1)]
star_volumes = [abs(int(sp.Matrix.hstack(*(v for j,v in enumerate(vertices) if j != omitted)).det()))
                for omitted in range(5)]
assert star_volumes == [1]*5

# Diagnostic identity-sector Euler map; NOT the equivariant HH group in char 5.
euler = sp.zeros(6,5)
euler[5,0] = 1
for i in range(1,5):
    euler[i,i] = 5
    euler[5,i] = 1
assert nonzero_smith(euler) == [1,5,5,5,5]

report = {
    'scope':'Presentation and symbolic-identity checks only; not an HMS or Hochschild-comparison proof.',
    'character_relation_smith':nonzero_smith(relation),
    'character_group_free_rank':1,
    'character_mod_chi_smith':nonzero_smith(mod_chi),
    'number_of_character_representatives':625,
    'koszul_total_rank':16,
    'delta_squared_equals_W':True,
    'all_matrix_entries_have_degree_alpha':True,
    'closed_eta_and_clifford_correction_identities':True,
    'torsion_zero_exterior_supports':torsion_zero_supports,
    'self_hom_finite_degree_fixture':self_hom_fixture,
    'one_variable_fivefold_obstruction_equals_unit':True,
    'quintic_star_volumes':star_volumes,
    'quintic_characteristic_condition_lcm':1,
    'diagnostic_identity_sector_euler_smith_not_HH':nonzero_smith(euler),
}
destination = Path(__file__).with_name('integral_koszul_exact.json')
destination.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print('PASS: character lattice, degree convention, rank-16 MF square, End identities, fivefold obstruction, and star volumes.')
print('Scope: exact presentation checks only; no generation, full HH/Connes, or integral HMS claim.')
