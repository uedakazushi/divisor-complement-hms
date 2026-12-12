#!/usr/bin/env python3
"""Exact checks for the explicit Orlov-type six-object presentation.

Checks Cox degrees, the Koszul differentials and three contracting
homotopies, the integral basis change, Euler pairings from actual Ext
dimensions, and the point class.  These are algebraic checks on the B-side;
they do not identify any geometric thimble or prove Floer generation/HMS.
"""

import math

import sympy as sp


def main():
    e, y, z = sp.symbols("e y z")
    variables = (e, y, z)
    variable_degrees = ((1, -1), (1, 0), (1, 0))
    # Degrees are (H,F), with the original order L_1,...,L_6.
    line_degrees = ((0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1))
    source_degrees = [line_degrees[1]]
    middle_degrees = [line_degrees[3], line_degrees[3], line_degrees[2]]
    target_degrees = [line_degrees[5], line_degrees[4], line_degrees[4]]
    augmentation_degrees = [(3, 0)]

    d2 = sp.Matrix([z, -y, e])
    d1 = sp.Matrix([[-y, -z, 0], [e, 0, -z], [0, e, y]])
    d0 = sp.Matrix([[e, y, z]])

    def check_degrees(matrix, sources, targets):
        assert matrix.shape == (len(targets), len(sources))
        for row, target in enumerate(targets):
            for column, source in enumerate(sources):
                polynomial = sp.Poly(matrix[row, column], *variables)
                for monomial, coefficient in polynomial.terms():
                    if not coefficient:
                        continue
                    degree = tuple(
                        sum(power * variable_degrees[index][component]
                            for index, power in enumerate(monomial))
                        for component in (0, 1)
                    )
                    assert degree == tuple(a-b for a, b in zip(target, source))

    check_degrees(d2, source_degrees, middle_degrees)
    check_degrees(d1, middle_degrees, target_degrees)
    check_degrees(d0, target_degrees, augmentation_degrees)
    assert d1*d2 == sp.zeros(3, 1)
    assert d0*d1 == sp.zeros(1, 3)

    # On each of e!=0, y!=0, z!=0 the augmented complex is contractible.
    # Tuples are h1:C1->C0, h2:C2->C1, h3:C3->C2.
    contractions = {
        "e": (
            sp.Matrix([[0, 0, 1/e]]),
            sp.Matrix([[0, 1/e, 0], [0, 0, 1/e], [0, 0, 0]]),
            sp.Matrix([1/e, 0, 0]),
        ),
        "y": (
            sp.Matrix([[0, -1/y, 0]]),
            sp.Matrix([[-1/y, 0, 0], [0, 0, 0], [0, 0, 1/y]]),
            sp.Matrix([0, 1/y, 0]),
        ),
        "z": (
            sp.Matrix([[1/z, 0, 0]]),
            sp.Matrix([[0, 0, 0], [-1/z, 0, 0], [0, -1/z, 0]]),
            sp.Matrix([0, 0, 1/z]),
        ),
    }
    for name, (h1, h2, h3) in contractions.items():
        for actual, expected in (
            (h1*d2, sp.eye(1)),
            (d2*h1 + h2*d1, sp.eye(3)),
            (d1*h2 + h3*d0, sp.eye(3)),
            (d0*h3, sp.eye(1)),
        ):
            assert (actual-expected).applyfunc(sp.cancel) == sp.zeros(*expected.shape)
        print(f"Koszul degrees, differential identities and contraction on {name} != 0: verified")

    original = sp.zeros(6)
    for i, (hi, fi) in enumerate(line_degrees):
        for j, (hj, fj) in enumerate(line_degrees):
            k, delta = hj-hi, fj-fi
            if k >= 0:
                original[i, j] = sum(
                    (k-q+1) * max(q+delta+1, 0) for q in range(k+1)
                )

    identity = sp.eye(6)
    koszul_class = identity[1, :] - 2*identity[3, :] - identity[2, :] + identity[5, :] + 2*identity[4, :]
    q1_class = identity[2, :] - identity[1, :]
    q2_class = identity[4, :] - identity[3, :]
    change = sp.Matrix.vstack(
        identity[0, :], identity[2, :], identity[4, :],
        koszul_class, q1_class, q2_class,
    )
    expected_change = sp.Matrix([
        [1, 0, 0, 0, 0, 0],
        [0, 0, 1, 0, 0, 0],
        [0, 0, 0, 0, 1, 0],
        [0, 1, -1, -2, 2, 1],
        [0, -1, 1, 0, 0, 0],
        [0, 0, 0, -1, 1, 0],
    ])
    assert change == expected_change
    assert change.det() == -1

    # Actual cohomological dimensions from P3, C=P1 and the cross formula.
    hom0, hom1 = sp.zeros(6), sp.zeros(6)
    for k in range(4):
        for ell in range(4):
            difference = ell-k
            hom0[k, ell] = math.comb(difference+3, 3) if difference >= 0 else 0
        for j in (1, 2):
            difference = j-k
            hom0[k, 3+j] = max(difference+1, 0)
            hom1[k, 3+j] = max(-difference-1, 0)
    for j in (1, 2):
        for ell in (1, 2):
            difference = ell-j
            hom0[3+j, 3+ell] = max(difference+1, 0)
            hom1[3+j, 3+ell] = max(-difference-1, 0)
    assert sum(hom1) == 1 and hom1[3, 4] == 1
    assert all(hom0[i, i] == 1 for i in range(6))
    assert all(hom0[i, j] == hom1[i, j] == 0 for i in range(6) for j in range(i))
    actual_euler = hom0-hom1
    expected_euler = sp.Matrix([
        [1, 4, 10, 20, 2, 3],
        [0, 1, 4, 10, 1, 2],
        [0, 0, 1, 4, 0, 1],
        [0, 0, 0, 1, -1, 0],
        [0, 0, 0, 0, 1, 2],
        [0, 0, 0, 0, 0, 1],
    ])
    assert actual_euler == expected_euler
    assert change*original*change.T == actual_euler
    print("unimodular change det=-1; Euler matrix and unique degree-1 cross Ext: verified")

    point_new = sp.Matrix([[-1, 3, -3, 1, 0, 0]])
    point_old = sp.Matrix([[-1, 1, 2, -2, -1, 1]])
    assert point_new*change == point_old
    boundary_old = -(original+original.T)
    boundary_new = -(actual_euler+actual_euler.T)
    assert change*boundary_old*change.T == boundary_new
    assert point_new*boundary_new == sp.zeros(1, 6)
    assert math.gcd(*[int(x) for x in point_new]) == 1

    # Point Chern character: finite difference of exponentials, up to degree 3.
    h = sp.Symbol("h")
    exponential = lambda k: sum((k*h)**degree/sp.factorial(degree) for degree in range(4))
    point_ch = -exponential(0) + 3*exponential(1) - 3*exponential(2) + exponential(3)
    assert sp.expand(point_ch) == h**3
    print("point class (-1,3,-3,1,0,0), old point relation and boundary congruence: verified")


if __name__ == "__main__":
    main()
