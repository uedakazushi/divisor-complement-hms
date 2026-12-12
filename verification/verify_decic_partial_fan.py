#!/usr/bin/env python3
"""Exact global certificate for the decic partial crepant toric model.

Python standard library only. The unique nonsmooth coarse chart is
[A^4 / mu_3(1,1,2,2)]; every other cone is unimodular.
"""

import itertools
import json
from collections import Counter
from pathlib import Path


def det3(a):
    return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
            - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
            + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))


def det4(a):
    return sum((-1) ** j * a[0][j]
               * det3([[a[i][k] for k in range(4) if k != j]
                       for i in range(1, 4)]) for j in range(4))


def main():
    data = json.loads(Path(__file__).with_name("decic_partial_fan_exact.json").read_text())
    weights = (1, 5, 2, 1, 1)
    assert data["weights"] == list(weights) and data["degree"] == 10
    points = [tuple(p) for p in data["points"]]
    expected = [p for p in itertools.product(range(11), repeat=5)
                if sum(p) == 10 and min(p) == 0
                and all(p[j] % weights[j] == 0 for j in range(5))]
    assert points == expected and len(points) == 195
    heights = data["height"]
    for p, h, perturbation in zip(points, heights, data["perturbation"]):
        primary = -100000000 if p[0] == 0 and min(p[1:]) > 0 else 0
        assert 0 <= perturbation < 100
        assert h == primary + 10000 * sum(k * k for k in p) + perturbation

    central = {(10, 0, 0, 0), (0, 10, 0, 0),
               (5, 2, 2, 1), (5, 2, 1, 2)}
    all_tetrahedra = []
    all_volumes = []
    chambers = [0] * 5
    for missing, facet in enumerate(data["facets"]):
        assert facet["missing_coordinate"] == missing
        indices = [i for i, p in enumerate(points) if p[missing] == 0]
        axes = [j for j in range(5) if j != missing]
        raw = {i: tuple(points[i][j] for j in axes) for i in indices}
        coordinates = {i: tuple(points[i][j] // weights[j] for j in axes[:3])
                       for i in indices}
        tetrahedra = [tuple(t) for t in facet["tetrahedra"]]
        supports = facet["supports"]
        assert len(tetrahedra) == len(supports)
        assert len(set(tetrahedra)) == len(tetrahedra)
        volumes = []
        support_gaps = []
        for tetrahedron, support in zip(tetrahedra, supports):
            assert len(set(tetrahedron)) == 4 and set(tetrahedron) <= set(indices)
            volume = abs(det4([list(coordinates[i]) + [1] for i in tetrahedron]))
            volumes.append(volume)
            numerator = support["numerator"]
            denominator = support["denominator"]
            assert denominator > 0 and len(numerator) == 4
            for i in indices:
                gap = heights[i] * denominator - numerator[3] - sum(
                    numerator[j] * coordinates[i][j] for j in range(3))
                if i in tetrahedron:
                    assert gap == 0
                else:
                    assert gap > 0
                    support_gaps.append(gap)
            if missing == 0:
                ps = [raw[i] for i in tetrahedron]
                if set(ps) == central:
                    assert volume == 3
                    chambers[0] += 1
                else:
                    assert volume == 1
                    valuations = [[p[0] // 5, p[1] // 2, p[2], p[3], 1] for p in ps]
                    choices = [j for j in range(4)
                               if all(row[j] == min(row) for row in valuations)]
                    assert len(choices) == 1
                    chambers[choices[0] + 1] += 1
        expected_count = Counter({1: 100 * weights[missing]})
        if missing == 0:
            expected_count = Counter({1: 97, 3: 1})
        assert Counter(volumes) == expected_count
        # Strict lower supports give disjoint interiors; equality of volumes
        # with the original facet proves that the tetrahedra exhaust it.
        assert sum(volumes) == 100 * weights[missing]
        assert min(support_gaps) == facet["minimum_numerator_gap"]
        print(f"Facet {missing}: {dict(Counter(volumes))}; "
              f"minimum exact support numerator gap {min(support_gaps)}")
        all_tetrahedra.append(tetrahedra)
        all_volumes.extend(volumes)

    assert chambers == [1, 55, 22, 10, 10]
    for a, b in itertools.combinations(range(5), 2):
        common = {i for i, p in enumerate(points) if p[a] == p[b] == 0}
        def triangles(facet):
            return {tuple(sorted(t)) for s in all_tetrahedra[facet]
                    for t in itertools.combinations(s, 3) if set(t) <= common}
        assert triangles(a) == triangles(b)
        assert len(triangles(a)) == 10 * weights[a] * weights[b]
    assert Counter(all_volumes) == Counter({1: 997, 3: 1})
    # In the central ray basis, the new lattice generator has coordinates
    # (1,1,2,2)/3. Its image is (1,3/5,1/5,1/5) in the original local N.
    ordered = [(10, 0, 0, 0), (0, 10, 0, 0),
               (5, 2, 2, 1), (5, 2, 1, 2)]
    numerator = tuple(sum(c * p[j] for c, p in zip((1, 1, 2, 2), ordered))
                      for j in range(4))
    assert numerator == (30, 18, 6, 6)
    # Every nonzero multiple mod 3 has age two and no zero coordinate;
    # hence the coarse point is isolated, terminal and Gorenstein.
    for multiple in (1, 2):
        residues = [(multiple * c) % 3 for c in (1, 1, 2, 2)]
        assert min(residues) > 0 and sum(residues) == 6
    print("All ten common faces agree.")
    print("Target: one volume-three central cone and 55+22+10+10 unit Newton cones.")
    print("VERIFIED: 195 rays, 998 maximal cones, exactly one mu_3(1,1,2,2) chart.")


if __name__ == "__main__":
    main()
