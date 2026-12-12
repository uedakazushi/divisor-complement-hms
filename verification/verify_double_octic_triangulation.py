#!/usr/bin/env python3
"""Exact certificate for a crepant resolution of the double-octic mirror ambient.

Only Python integer arithmetic is used. See verify_quintic_triangulation.py
for why strict supporting planes, unit determinants, and the total normalized
volume certify a coherent unimodular triangulation.
"""

import itertools
import json
from pathlib import Path

from verify_quintic_triangulation import det

if not __debug__:
    raise RuntimeError("Run this certificate verifier without Python's -O option.")


def main():
    path = Path(__file__).with_name("double_octic_global_triangulation_exact.json")
    data = json.loads(path.read_text())
    points = [tuple(p) for p in data["points"]]
    expected = [p for p in itertools.product(range(9), repeat=5)
                if sum(p) == 8 and min(p) == 0 and p[1] % 4 == 0]
    assert points == expected and len(points) == 200
    heights = data["height"]
    perturbations = data["perturbation"]
    assert len(perturbations) == 200
    for p, h, e in zip(points, heights, perturbations):
        primary = -100000000 if p[0] == 0 and min(p[1:]) > 0 else 0
        assert 0 <= e < 100
        assert h == primary + 10000 * sum(k * k for k in p) + e

    central = {(8, 0, 0, 0), (4, 2, 1, 1),
               (4, 1, 2, 1), (4, 1, 1, 2)}
    target_counts = [0] * 5
    global_tetrahedra = []
    for missing, facet in enumerate(data["facets"]):
        assert facet["missing_coordinate"] == missing
        local_indices = [i for i, p in enumerate(points) if p[missing] == 0]
        coordinate_indices = [j for j in range(5) if j != missing]
        raw_coordinates = {i: tuple(points[i][j] for j in coordinate_indices)
                           for i in local_indices}
        local_coordinates = {
            i: tuple(points[i][j] // (4 if j == 1 else 1)
                     for j in coordinate_indices[:3]) for i in local_indices}
        tetrahedra = [tuple(t) for t in facet["tetrahedra"]]
        coefficients = facet["support_coefficients"]
        count = 512 if missing == 1 else 128
        assert len(local_indices) == (165 if missing == 1 else 61)
        assert len(tetrahedra) == len(coefficients) == count
        assert len({tuple(sorted(t)) for t in tetrahedra}) == count
        gaps = []
        for tetrahedron, coefficient in zip(tetrahedra, coefficients):
            assert len(set(tetrahedron)) == 4
            assert set(tetrahedron) <= set(local_indices)
            matrix = [list(local_coordinates[i]) + [1] for i in tetrahedron]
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
                ps = [raw_coordinates[i] for i in tetrahedron]
                if set(ps) == central:
                    target_counts[0] += 1
                else:
                    values = [[p[0] // 4, p[1], p[2], p[3], 1] for p in ps]
                    chambers = [j for j in range(4)
                                if all(row[j] == min(row) for row in values)]
                    assert len(chambers) == 1
                    target_counts[chambers[0] + 1] += 1
        assert min(gaps) == facet["minimum_support_gap"]
        print(f"Facet {missing}: {count} unimodular tetrahedra; "
              f"strict support gap >= {min(gaps)}")
        global_tetrahedra.append(tetrahedra)

    assert target_counts == [1, 73, 18, 18, 18]
    for a, b in itertools.combinations(range(5), 2):
        common = {i for i, p in enumerate(points) if p[a] == p[b] == 0}
        def triangles(facet):
            return {tuple(sorted(t)) for s in global_tetrahedra[facet]
                    for t in itertools.combinations(s, 3) if set(t) <= common}
        assert triangles(a) == triangles(b)
        assert len(triangles(a)) == (64 if 1 in (a, b) else 16)
    print("All ten shared faces agree.")
    print("Target chambers: 1 explicit central + 73 + 18 + 18 + 18 Newton tetrahedra.")
    print("VERIFIED: coherent global smooth crepant fan, 200 rays, 1024 maximal cones.")


if __name__ == "__main__":
    main()
