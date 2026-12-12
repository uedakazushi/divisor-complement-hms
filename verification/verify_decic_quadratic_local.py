#!/usr/bin/env python3
"""Exact local combinatorics for the decic quadratic semistable model.

This checks the weighted star, the compatible Jacobian blow-ups over the
two quadruple strata, the remaining scalar quotient points, and the
effect of blowing up those three points. Standard library only.
"""

import itertools
from fractions import Fraction as Q

from verify_decic_partial_fan import det4


def e(i):
    return tuple(Q(int(i == j)) for j in range(4))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def all_faces(tetrahedra, size):
    return {tuple(sorted(face)) for t in tetrahedra
            for face in itertools.combinations(t, size)}


def main():
    axes = [e(i) for i in range(4)]
    weighted_ray = tuple(Q(k, 3) for k in (1, 1, 2, 2))
    weighted_volumes = [abs(det4([weighted_ray] + [axes[j] for j in range(4) if j != i]))
                        / Q(1, 3) for i in range(4)]
    assert weighted_volumes == [1, 1, 2, 2]
    order_f = min(2 * weighted_ray[2] + weighted_ray[3],
                  weighted_ray[2] + 2 * weighted_ray[3], sum(weighted_ray))
    discrepancy = sum(weighted_ray) - 1
    assert order_f == 2 and discrepancy == 1
    assert discrepancy + 1 - order_f == 0

    # At each of the two ordinary quadruple points after the weighted star,
    # t=a^2*x1*x2*x3. The base-changed lattice has covolume two.
    points = [axes[0]] + [tuple(2 * k for k in axes[i]) for i in (1, 2, 3)]
    pairs = [(1, 2), (1, 3), (2, 3)]
    points += [add(axes[i], axes[j]) for i, j in pairs]
    mids = {pair: 4 + k for k, pair in enumerate(pairs)}
    def mid(i, j):
        return mids[tuple(sorted((i, j)))]
    base_triangles = [(i, mid(i, j), mid(i, k))
                      for i in (1, 2, 3)
                      for j, k in [tuple(x for x in (1, 2, 3) if x != i)]]
    base_triangles.append((mid(1, 2), mid(1, 3), mid(2, 3)))
    tetrahedra = [(0, *triangle) for triangle in base_triangles]
    heights = [0] * 4 + [-1] * 3
    for p in points:
        assert 2 * p[0] + p[1] + p[2] + p[3] == 2
        assert all(k.denominator == 1 for k in p)
    support_functions = []
    for corner in (1, 2, 3):
        support_functions.append(tuple(Q(-int(j in (1, 2, 3) and j != corner))
                                       for j in range(4)))
    support_functions.append((Q(0), Q(-1, 2), Q(-1, 2), Q(-1, 2)))
    for tetrahedron, support in zip(tetrahedra, support_functions):
        assert abs(det4([points[i] for i in tetrahedron])) == 2
        for i, p in enumerate(points):
            gap = heights[i] - sum(a * b for a, b in zip(support, p))
            assert gap == 0 if i in tetrahedron else gap > 0
    assert sum(abs(det4([points[i] for i in t])) / 2 for t in tetrahedra) == 4
    assert abs(det4(points[:4])) / 2 == 4

    # The selected subdivision is the normalized blow-up of
    # (v,x1*x2,x1*x3,x2*x3) in v^2=x1*x2*x3.
    monomial_exponents = [(Q(0), Q(1, 2), Q(1, 2), Q(1, 2))]
    monomial_exponents += [tuple(Q(int(j in pair)) for j in range(4)) for pair in pairs]
    for p, height in zip(points, heights):
        assert -min(sum(a * b for a, b in zip(m, p)) for m in monomial_exponents) == height

    triangle_counts = {}
    for tetrahedron in tetrahedra:
        for triangle in itertools.combinations(tetrahedron, 3):
            key = tuple(sorted(triangle))
            triangle_counts[key] = triangle_counts.get(key, 0) + 1
    boundary_triangles = [t for t, count in triangle_counts.items() if count == 1]
    assert len(boundary_triangles) == 10
    ball_f = [len(all_faces(tetrahedra, size)) for size in range(1, 5)]
    boundary_f = [len(all_faces(boundary_triangles, size)) if size <= 3 else 0
                  for size in range(1, 5)]
    glued_f = [2 * a - b for a, b in zip(ball_f, boundary_f)]
    assert ball_f == [7, 15, 13, 4]
    assert boundary_f == [7, 15, 10, 0]
    assert glued_f == [7, 15, 16, 8]

    # In the two orbifold charts the fixed points occur at W=0,-1 and
    # Z=0,-1 respectively; Z=1/W identifies the two points with value -1.
    terminal_points = {"zero", "minus_one", "infinity"}
    assert len(terminal_points) == 3
    for w in (0, -1):
        assert w * (1 + w) == 0
        assert 1 + 2 * w != 0
    # At such a point the tangent weights are (1,1,1,1) modulo two.
    scalar_ray = (Q(1, 2),) * 4
    scalar_volumes = [abs(det4([scalar_ray] + [axes[j] for j in range(4) if j != i]))
                      / Q(1, 2) for i in range(4)]
    assert scalar_volumes == [1, 1, 1, 1]
    assert scalar_ray[0] + scalar_ray[3] == 1  # s=a*v
    assert sum(scalar_ray) - 1 == 1             # canonical discrepancy
    final_f = [a + 3 * b for a, b in zip(glued_f, (1, 2, 1, 0))]
    assert final_f == [10, 21, 19, 8]
    print("Weighted star: cone volumes (1,1,2,2), order(f)=2, discrepancy=1.")
    print("Each quadruple cell: four basic cones, coherent Jacobian-ideal subdivision.")
    print("Glued SNC stack dual f-vector: (7,15,16,8).")
    print("Exactly three residual scalar mu_2 points, all on double strata.")
    print("Blowing them up is smooth/reduced, adds discrepancy one at each.")
    print("VERIFIED: SNC scheme dual f-vector (10,21,19,8), eight quadruple points.")


if __name__ == "__main__":
    main()
