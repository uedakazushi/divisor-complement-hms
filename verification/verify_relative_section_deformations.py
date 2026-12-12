#!/usr/bin/env python3
"""Exact Cox computations for section-to-Hochschild tangent images.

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
