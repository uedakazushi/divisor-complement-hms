#!/usr/bin/env python3
"""Exact checks for the boundary orbits, cup recognition, and tangent images.

The proof of the Hochschild kernel formula and the smooth K3 calculation
is in research/sections/relative-section-deformations.tex.  This script
checks the finite polynomial calculations used there; it does not compute
all of HH^2 of a singular boundary or prove an HMS statement.
"""

import sympy as sp


def main():
    u, v, e, y, z, tau = sp.symbols("u v e y z tau")
    variables = (u, v, e, y, z)
    basis = [
        e**q * u**i * v ** (q + 1 - i) * y**j * z ** (3 - q - j)
        for q in range(4)
        for i in range(q + 2)
        for j in range(4 - q)
    ]
    assert len(basis) == len(set(basis)) == 30
    assert sum(not m.has(e) for m in basis) == 8
    # Test both representatives on all six base/fiber Cox charts.
    from itertools import combinations
    target = (u, y, z, e*v-y-z)
    other = (e, u, y, v*z-u*(e*u+y))
    for factors in (target, other):
        assert set(sp.Poly(sp.prod(factors), *variables).monoms()) <= {
            sp.Poly(m, *variables).monoms()[0] for m in basis
        }
        for base in (u, v):
            for fiber in (e, y, z):
                free = [w for w in variables if w not in (base, fiber)]
                eq = [g.subs({base: 1, fiber: 1}) for g in factors]
                for k in range(1, 5):
                    for subset in combinations(eq, k):
                        jac = sp.Matrix(subset).jacobian(free)
                        minors = [jac[:, cols].det() for cols in combinations(range(3), k)]
                        assert list(sp.groebner([*subset, *minors], *free)) == [1]
    assert target[-1].subs({u: 1, z: 1, e: z}, simultaneous=True) == other[-1].subs({u: 1, e: 1})
    a, b, c, d, f = sp.symbols("a b c d f")
    general = e*(a*u**2+b*u*v+c*v**2)+y*(d*u+f*v)+z*v
    shifted = general.subs(z, z-e*(b*u+c*v)-f*y)
    assert sp.expand(shifted - (z*v + a*e*u**2 + d*y*u)) == 0
    print("Two anticanonical forms, 180 chart tests, open equation and shear: verified")
    # The third orbit has the same open equation but fails transversality.
    quadric = y*z - e**2*u*(u+v)
    assert set(sp.Poly(e*u*v*quadric, *variables).monoms()) <= {
        sp.Poly(m, *variables).monoms()[0] for m in basis
    }
    assert quadric.subs({e: 1, u: 1}) == y*z-1-v
    jac = sp.Matrix([u, quadric.subs({e: 1, v: 1})]).jacobian([u, y, z])
    assert jac.subs({u: 0, y: 0, z: 0}) == sp.Matrix([[1, 0, 0], [-1, 0, 0]])
    assert [(i, j) for i, j in combinations(range(3), 2)
            if abs(sp.Matrix([[i, 1], [j, 1]]).det()) == 1] == [(0, 1), (1, 2)]

    # Liouville periods, the integral cyclic representation, and the other chart.
    radius, r = sp.symbols("radius r", positive=True)
    period = radius**2 + (r*sp.diff(1/(r**2-1), r)/2).subs(r, radius**3)
    assert sp.rem(sp.fraction(sp.together(period))[0], radius**6-radius**2-1, radius) == 0
    cyc = sp.Matrix([[0,0,1],[1,0,0],[0,1,0]])
    lattice = sp.Matrix([[-1,-1],[1,0],[0,1]])
    action = sp.Matrix([[-1,-1],[1,0]])
    assert cyc*lattice == lattice*action
    assert action.charpoly().all_coeffs() == [1,1,1]
    assert lattice.row_join(sp.ones(3,1)).det() == 3

    # Euler antisymmetrization determines the line bundle in the twist.
    P, Q, h, k, i = sp.symbols("P Q h k i", integer=True)
    def chi(p, q):
        return (p+1)*(p+2)*(p+3*q+3)/6
    assert sp.expand(sp.summation((P-i+1)*(Q+i+1), (i, 0, P))-chi(P,Q)) == 0
    diff = sp.expand(chi(P,Q)-chi(P-h,Q-k)-chi(-P,-Q)+chi(-P-h,-Q-k))
    assert sp.expand(diff-((-h*h-2*h*k+4*h+3*k)*P+h*(3-h)*Q)) == 0
    assert set(sp.solve([diff.coeff(P),diff.coeff(Q)], (h,k))) == {(0,0),(3,1)}
    print("Third orbit, period, cyclic lattice and twist Euler identities: verified")
    # Ordinary coordinate hyperplanes in P^4, without orbifold sectors.
    x = sp.symbols("x0:5")
    product = sp.prod(x)
    from itertools import combinations_with_replacement
    quintics = {sp.prod(m) for m in combinations_with_replacement(x, 5)}
    changes = {b*sp.diff(product, a) for a in x for b in x}
    assert changes < quintics
    assert (len(quintics), len(changes), len(quintics - changes)) == (126, 21, 105)
    assert all(b**5 not in changes for b in x)
    print("Raw quintic embedded tangent quotient: 126 - 21 = 105")
    # Each pair is a coefficient and a differentiated variable.
    derivations = [
        (e, e),
        (u, u), (v, u), (u, v), (v, v),
        (y, y), (z, y), (e*u, y), (e*v, y),
        (y, z), (z, z), (e*u, z), (e*v, z),
    ]

    def vector(polynomial):
        polynomial = sp.Poly(sp.expand(polynomial), *variables)
        result = sp.Matrix([polynomial.coeff_monomial(m) for m in basis])
        reconstructed = sum(c*m for c, m in zip(result, basis))
        assert sp.expand(reconstructed - polynomial.as_expr()) == 0
        return result

    def tangent_matrix(section):
        return sp.Matrix.hstack(*[
            vector(coefficient * sp.diff(section, variable))
            for coefficient, variable in derivations
        ])

    sigma0 = e*u*v*y*z
    sigma1 = u*y**2*z + u*y*z**2
    pencil = sigma0 - tau*sigma1
    dot = -sigma1
    matrices = {
        "toric_tau_0": tangent_matrix(sigma0),
        "specified_tau_1": tangent_matrix(sigma0 - sigma1),
    }
    expected_ranks = {"toric_tau_0": 9, "specified_tau_1": 11}
    for name, matrix in matrices.items():
        rank = matrix.rank()
        assert rank == expected_ranks[name]
        # A nonzero exact minor certifies the stated lower bound.
        columns = matrix.rref()[1]
        rows = matrix[:, columns].T.rref()[1]
        determinant = matrix.extract(rows, columns).det()
        assert abs(determinant) == 1
        print(
            f"{name}: Cox orbit rank={rank}; "
            f"section-to-HH2 rank={30-rank}; exact minor={determinant}"
        )

    # Explicit annihilating derivations certify the corresponding upper bounds.
    toric_kernel = sp.Matrix.hstack(*[
        sp.eye(13)[:, index] - sp.eye(13)[:, 0]
        for index in (1, 4, 5, 10)
    ])
    assert toric_kernel.rank() == 4
    assert matrices["toric_tau_0"] * toric_kernel == sp.zeros(30, 4)
    punctured_kernel = sp.Matrix.hstack(
        sp.Matrix([-1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0]),
        sp.Matrix([1, -3, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0]),
    )
    assert punctured_kernel.rank() == 2
    assert tangent_matrix(pencil) * punctured_kernel == sp.zeros(30, 2)
    assert sp.expand(tau*dot - (pencil - e*sp.diff(pencil, e))) == 0
    assert sp.expand(pencil.subs(e, tau*e) - tau*(sigma0 - sigma1)) == 0
    assert sp.Matrix.hstack(matrices["toric_tau_0"], vector(dot)).rank() == 10
    assert sp.Matrix.hstack(matrices["specified_tau_1"], vector(dot)).rank() == 11

    # Euler actions on the whole anticanonical section space.
    for monomial in basis:
        euler_h = sum(x*sp.diff(monomial, x) for x in (e, y, z))
        euler_f = (
            u*sp.diff(monomial, u) + v*sp.diff(monomial, v)
            - e*sp.diff(monomial, e)
        )
        assert sp.expand(euler_h - 3*monomial) == 0
        assert sp.expand(euler_f - monomial) == 0

    gram = sp.Matrix([[4, 3], [3, 0]])
    assert gram.det() == -9
    h0_tv = 1 + 2 + 2 + 4 + 4 - 2
    assert h0_tv == 11
    assert 30 - 1 - h0_tv == 20 - 2 == 18
    print(
        "pencil orbit identity, special nonzero tangent, Euler actions, "
        "and smooth K3 dimensions: verified"
    )


if __name__ == "__main__":
    main()
