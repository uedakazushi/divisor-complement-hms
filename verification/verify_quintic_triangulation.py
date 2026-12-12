#!/usr/bin/env python3
"""Verify a projective crepant toric resolution of P^4/(mu_5)^3.

This verification uses Python's exact integers only, no external dependencies.
The adjacent JSON certificate was found by a convex-hull computation; none of
that computation is trusted by this verifier.

For every original maximal cone, its junior simplex is the lattice simplex
{k_i >= 0, sum k_i = 5}. The certificate gives 125 tetrahedra of volume one,
each with a strictly supporting affine plane for the SAME global ray heights.
Their lower-hull interiors are disjoint, and their total volume equals the
simplex's volume 5^3. Thus they cover the simplex and form a regular unimodular
triangulation. Restrictions to intersecting facets agree, because regular
subdivisions restrict to faces. The target facet is also checked to refine the
Newton subdivision of sum x_i^5 + product x_i.
"""

import itertools
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run this certificate verifier without Python's -O option.")


def det(matrix):
    n = len(matrix)
    ans = 0
    for p in itertools.permutations(range(n)):
        inversions = sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        term = (-1) ** inversions
        for i in range(n):
            term *= matrix[i][p[i]]
        ans += term
    return ans


def main():
    path = Path(__file__).with_name("global_triangulation_exact.json")
    data = json.loads(path.read_text())
    points = [tuple(p) for p in data["points"]]
    expected = [p for p in itertools.product(range(6), repeat=5)
                if sum(p) == 5 and min(p) == 0]
    assert points == expected and len(points) == 125
    heights = data["height"]
    perturbations = data["perturbation"]
    assert len(perturbations) == 125
    for p, h, e in zip(points, heights, perturbations):
        primary = -100000000 * min(p[1:]) if p[0] == 0 else 0
        assert 0 <= e < 100
        assert h == primary + 10000 * sum(k * k for k in p) + e

    target_counts = [0] * 5  # central followed by four outer chambers
    global_tetrahedra = []
    for missing, facet in enumerate(data["facets"]):
        assert facet["missing_coordinate"] == missing
        local_indices = [i for i, p in enumerate(points) if p[missing] == 0]
        assert len(local_indices) == 56
        coordinate_indices = [j for j in range(5) if j != missing]
        local_coordinates = {i: tuple(points[i][j] for j in coordinate_indices)
                             for i in local_indices}
        tetrahedra = [tuple(t) for t in facet["tetrahedra"]]
        coefficients = facet["support_coefficients"]
        assert len(tetrahedra) == len(coefficients) == 125
        assert len({tuple(sorted(t)) for t in tetrahedra}) == 125
        gaps = []
        for tetrahedron, coefficient in zip(tetrahedra, coefficients):
            assert len(set(tetrahedron)) == 4
            assert set(tetrahedron) <= set(local_indices)
            matrix = [list(local_coordinates[i][:3]) + [1] for i in tetrahedron]
            assert abs(det(matrix)) == 1
            for i in local_indices:
                affine_value = coefficient[3] + sum(
                    coefficient[j] * local_coordinates[i][j] for j in range(3))
                gap = heights[i] - affine_value
                if i in tetrahedron:
                    assert gap == 0
                else:
                    assert gap > 0
                    gaps.append(gap)
            if missing == 0:
                ps = [local_coordinates[i] for i in tetrahedron]
                if all(min(p) >= 1 for p in ps):
                    target_counts[0] += 1
                else:
                    chambers = [j for j in range(4)
                                if all(p[j] == min(p) and p[j] <= 1 for p in ps)]
                    assert len(chambers) == 1
                    target_counts[chambers[0] + 1] += 1
        assert min(gaps) == facet["minimum_support_gap"]
        print(f"Facet {missing}: 125 unimodular tetrahedra; "
              f"strict support gap >= {min(gaps)}")
        global_tetrahedra.append(tetrahedra)

    assert target_counts == [1, 31, 31, 31, 31]
    # Explicitly verify the compatible triangulations on the ten common faces.
    for a, b in itertools.combinations(range(5), 2):
        common = {i for i, p in enumerate(points) if p[a] == p[b] == 0}
        def triangles(facet):
            return {tuple(sorted(t)) for s in global_tetrahedra[facet]
                    for t in itertools.combinations(s, 3) if set(t) <= common}
        assert triangles(a) == triangles(b)
        assert len(triangles(a)) == 25
    print("All ten shared faces agree (25 unit triangles each).")
    print("Target Newton chambers: 1 central + 4 * 31 outer tetrahedra.")
    print("VERIFIED: coherent global smooth crepant fan, 125 rays, 625 maximal cones.")


if __name__ == "__main__":
    main()
