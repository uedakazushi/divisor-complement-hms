#!/usr/bin/env python3
"""Exact checks for the v3 inertia-weighted monodromy normalization.

This does NOT numerically test a monodromy theorem.  It checks the nontrivial
integer-lattice inputs independently: the covering torus has degree r, the
Kummer cover has index b but leaves the fibre lattice unchanged, and the new
ordinary Clemens tori have degree ONE in that old coarse fibre lattice.

All computations use the Python standard library and exact Fraction values.
"""

from fractions import Fraction as F
from itertools import combinations


def det(matrix):
    a = [[F(x) for x in row] for row in matrix]
    result = F(1)
    for j in range(len(a)):
        k = next((i for i in range(j, len(a)) if a[i][j]), None)
        if k is None:
            return F(0)
        if k != j:
            a[k], a[j] = a[j], a[k]
            result = -result
        pivot = a[j][j]
        result *= pivot
        for q in range(j, len(a)):
            a[j][q] /= pivot
        for i in range(j + 1, len(a)):
            c = a[i][j]
            for q in range(j, len(a)):
                a[i][q] -= c * a[j][q]
    return result


def coordinates(basis, vector):
    # Basis vectors are rows; solve transpose(basis) * coeff = vector.
    n = len(basis)
    a = [[F(basis[j][i]) for j in range(n)] + [F(vector[i])]
         for i in range(n)]
    for j in range(n):
        k = next(i for i in range(j, n) if a[i][j])
        a[k], a[j] = a[j], a[k]
        p = a[j][j]
        a[j] = [v / p for v in a[j]]
        for i in range(n):
            if i != j:
                c = a[i][j]
                a[i] = [x - c * y for x, y in zip(a[i], a[j])]
    return [a[i][-1] for i in range(n)]


def unit_vectors(d):
    return [tuple(F(i == j) for j in range(d)) for i in range(d)]


def kernel_basis(weights, r):
    """Explicit basis of ker(sum) in Z^d + Z*(weights/r).

    This requires every weight to be invertible mod r, as follows from
    inertia being isolated at the origin.  The last-but-one coordinate of
    the new fractional basis vector is made 1/r by an inverse mod r.
    """
    d = len(weights)
    e = unit_vectors(d)
    standard = [tuple(e[i][j] - e[-1][j] for j in range(d))
                for i in range(d - 1)]
    if r == 1:
        return standard
    assert sum(weights) % r == 0
    multiplier = pow(weights[-2], -1, r)
    fractional = [F((multiplier * weights[i]) % r, r)
                  for i in range(d - 1)]
    assert fractional[-1] == F(1, r)
    fractional.append(-sum(fractional))
    return standard[:-1] + [tuple(fractional)]


def check_general_indices(weights, r, b):
    d = len(weights)
    e = unit_vectors(d)
    ker = kernel_basis(weights, r)
    old_basis = ker + [e[-1]]
    new_basis = ker + [tuple(b * x for x in e[-1])]
    old_covol = abs(det(old_basis))
    new_covol = abs(det(new_basis))
    assert old_covol == F(1, r)
    assert new_covol == F(b, r)
    assert new_covol / old_covol == b
    assert all(sum(v) == 0 for v in ker)

    # Check every generator of the old lattice, not only a determinant.
    for v in e + [tuple(F(x, r) for x in weights)]:
        c = coordinates(old_basis, v)
        assert all(x.denominator == 1 for x in c)
    # The new height-one generator is b*e[-1], but the SAME ker vectors
    # form the old and new fibre lattices.
    standard_ker = [tuple(e[i][j] - e[-1][j] for j in range(d))
                    for i in range(d - 1)]
    cover_matrix = [coordinates([v[:-1] for v in ker], v[:-1])
                    for v in standard_ker]
    assert all(x.denominator == 1 for row in cover_matrix for x in row)
    assert abs(det(cover_matrix)) == r

    outer = [tuple(b * x for x in v) for v in e]
    volume = abs(det(outer)) / new_covol
    assert volume == r * b ** (d - 1)
    return ker, new_covol, volume


def check_new_tori(label, weights, r, b, points, cells):
    ker, new_covol, volume = check_general_indices(weights, r, b)
    ker_projected = [v[:-1] for v in ker]
    for cell in cells:
        rays = [points[i] for i in cell]
        assert all(sum(v) == b for v in rays)
        assert abs(det(rays)) == new_covol
        # These differences, not the ray matrix, describe the actual
        # ordinary Clemens torus at the new deepest point.
        differences = [tuple(y - x for x, y in zip(rays[0], v))
                       for v in rays[1:]]
        change_of_fibre_basis = [coordinates(ker_projected, v[:-1])
                                for v in differences]
        assert all(x.denominator == 1
                   for row in change_of_fibre_basis for x in row)
        assert abs(det(change_of_fibre_basis)) == 1
    assert len(cells) == volume
    print(f"{label}: cover-torus degree={r}, Kummer index={b}, "
          f"new deepest tori={len(cells)}, each degree=1; "
          f"count / b^n = {F(len(cells), b ** (len(weights)-1))}")


def main():
    count = 0
    # Many exact examples beyond the sextic: nodal curves, isolated
    # cyclic fourfold quotients, and an even-relative-dimensional example.
    examples = [(2, (1, 1, 1, 1)), (3, (1, 1, 1)),
                (4, (1, 1, 1, 1))]
    examples += [(r, (1, r - 1)) for r in range(2, 14)]
    examples += [(r, (1, 1, r - 1, r - 1)) for r in range(2, 14)]
    for r, weights in examples:
        for b in (1, 2, 3, 5):
            check_general_indices(weights, r, b)
            count += 1
    print(f"General lattice checks: {count} exact (dimension, inertia, base-degree) cases.")

    e = unit_vectors(4)
    pairs = list(combinations(range(4), 2))
    points = [tuple(2 * x for x in v) for v in e]
    points += [tuple(x + y for x, y in zip(e[i], e[j])) for i, j in pairs]
    pair_number = {pair: 4 + i for i, pair in enumerate(pairs)}
    mid = lambda i, j: pair_number[tuple(sorted((i, j)))]
    boundary_triangles = []
    for face in combinations(range(4), 3):
        for i in face:
            j, k = [q for q in face if q != i]
            boundary_triangles.append((i, mid(i, j), mid(i, k)))
        i, j, k = face
        boundary_triangles.append((mid(i, j), mid(i, k), mid(j, k)))
    ordinary = [(i, *[mid(i, j) for j in range(4) if j != i])
                for i in range(4)]
    equator = [mid(0, 2), mid(0, 3), mid(1, 3), mid(1, 2)]
    ordinary += [(mid(0, 1), mid(2, 3), equator[i], equator[(i+1) % 4])
                 for i in range(4)]
    orbifold = [(10, *face) for face in boundary_triangles]
    check_new_tori("Sextic ordinary chart", (0, 0, 0, 0), 1, 2,
                   points, ordinary)
    check_new_tori("Sextic stacky chart", (1, 1, 1, 1), 2, 2,
                   points + [(F(1, 2),) * 4], orbifold)

    # A distinct b=1 case: scalar mu_4 has a height-one interior point,
    # unlike scalar mu_2.  Its four unit cones give weight 4 without
    # ramified base change; inertia by itself does not force b>1.
    mu4_points = e + [(F(1, 4),) * 4]
    mu4_cells = [(4, *face) for face in combinations(range(4), 3)]
    check_new_tori("Scalar mu_4 chart", (1, 1, 1, 1), 4, 1,
                   mu4_points, mu4_cells)

    print("PASS: the orbifold coefficient uses r, while every refined coarse torus has degree 1.")


if __name__ == "__main__":
    main()
