#!/usr/bin/env python3
"""Exact finite checks for the free diagonal quotients and sextic pencil.

This checks arithmetic identities, character orders, finite group actions and
Euler numbers. It is not a numerical substitute for equivariant HMS, compact
generation, or the topological universal coefficient argument in the text.
"""
from fractions import Fraction
from itertools import product, combinations
from math import gcd, lcm, prod
import json


def quotient_case(name, exponents, order, weights):
    a = tuple(exponents)
    b = tuple(weights)
    m = order
    assert len(a) == len(b) == 4 and m > 1
    assert all(ai >= 2 and ai % m == 0 for ai in a)
    assert all(gcd(bi, m) == 1 for bi in b)
    assert sum(b) % m == 0
    assert sum((Fraction(1, ai) for ai in a), Fraction(0)) < 1
    k = sum(b) // m
    c = tuple(ai * bi // m for ai, bi in zip(a, b))
    h = lcm(*a)
    wi = tuple(h // ai for ai in a)
    w0 = h - sum(wi)
    assert w0 > 0
    assert k * h == sum(ci * w for ci, w in zip(c, wi))
    assert all(m * ci == ai * bi for ci, ai, bi in zip(c, a, b))
    assert m * 2 * k == sum(2 * bi for bi in b)
    for power in range(1, m):
        assert all((power * bi) % m != 0 for bi in b)
    # In L=<chi,chi_i>/(a_i chi_i-chi), d*epsilon=0 is equivalent
    # to integrality of n_i=-d*b_i/m, plus the chi coefficient identity.
    epsilon_orders = []
    for d in range(1, m + 1):
        ni = tuple(Fraction(-d * bi, m) for bi in b)
        killed = all(n.denominator == 1 for n in ni)
        if killed:
            assert -sum(ni) == d * k
            epsilon_orders.append(d)
    assert epsilon_orders == [m]
    phase_counts = {}
    for r in product(*(range(ai) for ai in a)):
        phase = -sum(ci * ri * (h // ai) for ci, ri, ai in zip(c, r, a)) % h
        assert phase % (h // m) == 0
        phase_counts[phase] = phase_counts.get(phase, 0) + 1
    assert len(phase_counts) == m
    assert set(phase_counts.values()) == {prod(a) // m}
    matching_coordinates = []
    for index, (ai, bi) in enumerate(zip(a, b), 1):
        q = ai // m
        if q >= 2:
            edges = [frozenset(((power * bi * q) % ai,
                                (power * bi * q + 1) % ai))
                     for power in range(m)]
            assert all(not x.intersection(y) for x, y in combinations(edges, 2))
            matching_coordinates.append(index)
    milnor_number = prod(ai - 1 for ai in a)
    quotient_euler = Fraction(1 - milnor_number, m)
    assert quotient_euler.denominator == 1
    return {
        "name": name, "exponents": a, "order": m, "generator_weights": b,
        "canonical_lift_e_coefficients": c, "canonical_lift_sigma_coefficient": 2*k,
        "epsilon_chi_coefficient": k, "epsilon_chii_coefficients": [-ci for ci in c],
        "epsilon_order": m, "positive_weights": (w0,) + wi,
        "finite_kernel_size": prod(a) // m,
        "matching_coordinates": matching_coordinates,
        "euler": int(quotient_euler), "b3_rational": int(1 - quotient_euler),
    }


cases = [
    quotient_case("sextic_coordinate_mu2", (6,6,6,6), 2, (1,1,1,1)),
    quotient_case("octic_coordinate_mu4", (8,8,8,8), 4, (1,1,1,1)),
    quotient_case("decic_coordinate_mu2", (2,10,10,10), 2, (5,1,1,1)),
    quotient_case("decic_coordinate_mu5", (5,10,10,10), 5, (2,1,1,1)),
    quotient_case("new_sextic_mu3", (6,6,6,6), 3, (1,1,2,2)),
    quotient_case("free_projective_quintic_mu5", (5,5,5,5), 5, (1,2,3,4)),
]
assert cases[4]["b3_rational"] == 209
assert cases[5]["b3_rational"] == 52
assert cases[5]["matching_coordinates"] == []

# For the projective quintic action every nontrivial power has distinct
# projective eigenvalues; its only fixed points in P^4 are coordinate points.
for j in range(1, 5):
    assert len({(j*i) % 5 for i in range(5)}) == 5
assert sum(range(5)) % 5 == 0
quintic = {
    "cover_degree": 5, "H_cubed": 5//5, "c2_H": 50//5,
    "euler_X": -200//5, "euler_D": 55//5, "fundamental_group_order": 5,
    "H2_complement_torsion_order": 5,
    "primitive_H": True,
}
assert quintic["H_cubed"] == 1
assert quintic["H_cubed"] + quintic["c2_H"] == quintic["euler_D"]

# Weighted adjunction and Chern-number calculation for X_6.
weights = (2, 1, 1, 1, 1)
degree = sum(weights)
H3 = Fraction(degree, prod(weights))
c2_coefficient = sum(prod(s) for s in combinations(weights, 2))
c3_coefficient = sum(prod(s) for s in combinations(weights, 3)) - degree*c2_coefficient
c2H = c2_coefficient*H3
eX = c3_coefficient*H3
assert (H3, c2H, eX) == (3, 42, -204)
deg_KC = 2*H3
genus_C = 1 + deg_KC/2
eC = 2 - 2*genus_C
nodes = 2*H3
eD = H3+c2H
eE0 = 2*eD-eC
eE0_resolved = eE0+nodes
eEt_semistable = (eD+nodes)+eD-2*eC
eEt_adjunction = 8*H3+2*c2H
assert (genus_C, nodes, eD, eE0, eE0_resolved, eEt_semistable) == (4,6,45,96,102,108)
assert eEt_semistable == eEt_adjunction
assert (H3-nodes)+H3 == 0  # degree of the product of normal bundles

# For F_lambda=x^6+y^6+z^6+w^6+lambda*x^3*y^3, singularity
# forces z=w=0, x*y != 0; the remaining linear system in x^3,y^3
# has determinant 4-lambda^2. Thus lambda=t^{-3}=+/-2.
assert [2*2-lam*lam for lam in (-2,2)] == [0,0]
for lam in range(-10,11):
    assert (4-lam*lam == 0) == (lam in (-2,2))

sextic_pencil = {
    "H3": int(H3), "c2H": int(c2H), "euler_X": int(eX),
    "double_curve_genus": int(genus_C), "smoothing_section_zero_count": int(nodes),
    "component_euler": int(eD), "raw_central_euler": int(eE0),
    "semistable_central_euler": int(eE0_resolved),
    "smooth_boundary_euler": int(eEt_semistable),
    "nonzero_singular_parameter_condition": "t^3=+/-1/2",
}
print(json.dumps({"quotient_cases": cases, "quintic_quotient": quintic,
                  "sextic_pencil": sextic_pencil, "status": "all exact checks passed"},
                 indent=2, ensure_ascii=False))
