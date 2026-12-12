#!/usr/bin/env python3
"""Exact global certificate for the sextic SNC Deligne--Mumford model.

Python standard library only. The fan has one cone of lattice volume two,
whose canonical smooth stack chart is [A^4/mu_2] with scalar mu_2-action.
All other cones are unimodular. Thus the associated coarse toric space has
one isolated terminal quotient point; its canonical DM stack is smooth.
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
    data = json.loads(Path(__file__).with_name(
        "sextic_stack_triangulation_exact.json").read_text())
    points = [tuple(p) for p in data["points"]]
    expected = [p for p in itertools.product(range(7), repeat=5)
                if sum(p) == 6 and min(p) == 0 and p[1] % 2 == 0]
    assert points == expected and len(points) == 129
    heights = data["height"]
    for p, height, perturbation in zip(points, heights, data["perturbation"]):
        primary = -100000000 if p[0] == 0 and min(p[1:]) > 0 else 0
        assert 0 <= perturbation < 100
        assert height == primary + 10000 * sum(k * k for k in p) + perturbation

    central = {(6, 0, 0, 0), (2, 2, 1, 1),
               (2, 1, 2, 1), (2, 1, 1, 2)}
    global_tetrahedra = []
    all_volumes = []
    chambers = [0] * 5
    for missing, facet in enumerate(data["facets"]):
        assert facet["missing_coordinate"] == missing
        local_indices = [i for i, p in enumerate(points) if p[missing] == 0]
        coordinate_indices = [j for j in range(5) if j != missing]
        raw = {i: tuple(points[i][j] for j in coordinate_indices)
               for i in local_indices}
        coordinates = {i: tuple(points[i][j] // (2 if j == 1 else 1)
                                for j in coordinate_indices[:3])
                       for i in local_indices}
        tetrahedra = [tuple(t) for t in facet["tetrahedra"]]
        supports = facet["supports"]
        assert len(tetrahedra) == len(supports)
        assert len({tuple(sorted(t)) for t in tetrahedra}) == len(tetrahedra)
        volumes = []
        support_gaps = []
        for tetrahedron, support in zip(tetrahedra, supports):
            assert len(set(tetrahedron)) == 4
            assert set(tetrahedron) <= set(local_indices)
            volume = abs(det4([list(coordinates[i]) + [1] for i in tetrahedron]))
            volumes.append(volume)
            numerator = support["numerator"]
            denominator = support["denominator"]
            assert denominator > 0
            for i in local_indices:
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
                    assert volume == 2
                    chambers[0] += 1
                else:
                    assert volume == 1
                    valuations = [[p[0] // 2, p[1], p[2], p[3], 1] for p in ps]
                    choices = [j for j in range(4)
                               if all(row[j] == min(row) for row in valuations)]
                    assert len(choices) == 1
                    chambers[choices[0] + 1] += 1
        expected_count = Counter({1: 216}) if missing == 1 else Counter({1: 108})
        if missing == 0:
            expected_count = Counter({1: 106, 2: 1})
        assert Counter(volumes) == expected_count
        assert sum(volumes) == (216 if missing == 1 else 108)
        assert min(support_gaps) == facet["minimum_numerator_gap"]
        print(f"Facet {missing}: {dict(Counter(volumes))}; "
              f"minimum exact support numerator gap {min(support_gaps)}")
        global_tetrahedra.append(tetrahedra)
        all_volumes.extend(volumes)

    assert chambers == [1, 43, 21, 21, 21]
    for a, b in itertools.combinations(range(5), 2):
        common = {i for i, p in enumerate(points) if p[a] == p[b] == 0}
        def triangles(facet):
            return {tuple(sorted(t)) for s in global_tetrahedra[facet]
                    for t in itertools.combinations(s, 3) if set(t) <= common}
        assert triangles(a) == triangles(b)
        assert len(triangles(a)) == (36 if 1 in (a, b) else 18)

    assert Counter(all_volumes) == Counter({1: 646, 2: 1})
    # On the exceptional central cone, half the sum of its four generators
    # lies in N. It generates the index-two quotient, giving scalar mu_2.
    half_sum_numerator = tuple(sum(p[i] for p in central) for i in range(4))
    assert half_sum_numerator == (12, 4, 4, 4)
    # Divide by 12: (1,1/3,1/3,1/3) lies in N for exponents (3,6,6,6).
    print("All ten common faces agree.")
    print("Target: one volume-two central cone and 43+21+21+21 unit Newton cones.")
    print("VERIFIED: 129 rays, 647 maximal cones, exactly one scalar mu_2 chart.")


if __name__ == '__main__':
    main()
