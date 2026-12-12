#!/usr/bin/env python3
"""Exact comparison of the two double-octic fans used in the manuscript.

Run next to the inherited JSON files, or pass their directory as the first
argument.  A second argument writes the finite comparison certificate as JSON.
Only Python's standard library is used.  The topological conclusions (ordinary
flop families and integral H^3 invariance) are proved in the accompanying text;
this program verifies the finite hypotheses, not those theorems.
"""
from collections import Counter
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import sys


def matmul(a, b):
    return [[sum(x*y for x, y in zip(row, col))
             for col in zip(*b)] for row in a]


def power(a, n):
    out = [[int(i == j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(n):
        out = matmul(out, a)
    return out


def det3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def triangles(cells, vertices):
    return {tuple(sorted(t)) for cell in cells for t in combinations(cell, 3)
            if set(t) <= vertices}


def edges(cells, vertices):
    return {tuple(sorted(t)) for cell in cells for t in combinations(cell, 2)
            if set(t) <= vertices}


def primitive_edge_character(weights, a, b):
    """Index of <weights,e_a-e_b> in its saturation in Z^5."""
    vector = [int(i == a) - int(i == b) for i in range(5)]
    index = 0
    for i, j in combinations(range(5), 2):
        index = gcd(index, abs(weights[i]*vector[j]-weights[j]*vector[i]))
    return index


def main():
    if not __debug__:
        raise RuntimeError('Run without -O: assertions are certificate checks.')
    directory = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
    old = json.loads((directory/'double_octic_global_triangulation_exact.json').read_text())
    new = json.loads((directory/'octic_weight4_fan_exact.json').read_text())
    weights = (4, 1, 1, 1, 1)
    points = list(map(tuple, new['points']))
    lookup = {p: i for i, p in enumerate(points)}
    permutation = (1, 0, 2, 3, 4)
    old_points = [tuple(p[j] for j in permutation) for p in old['points']]
    assert set(old_points) == set(points) and len(points) == 200
    relabel = {i: lookup[p] for i, p in enumerate(old_points)}
    old_cells = {tuple(sorted(relabel[i] for i in t))
                 for f in old['facets'] for t in f['tetrahedra']}
    new_cells = {tuple(sorted(t)) for f in new['facets'] for t in f['tetrahedra']}
    assert len(old_cells) == len(new_cells) == 1024
    assert len(old_cells & new_cells) == 475
    for cell in old_cells | new_cells:
        missing = [j for j in range(5) if all(points[i][j] == 0 for i in cell)]
        assert len(missing) == 1
        axes = [j for j in range(5) if j != missing[0]][:3]
        coordinates = [tuple(points[i][j]//weights[j] for j in axes) for i in cell]
        differences = [[a[j]-coordinates[0][j] for j in range(3)] for a in coordinates[1:]]
        assert abs(det3(differences)) == 1
    # Every original cone of dimension <=2 has the same induced subdivision.
    for missing in combinations(range(5), 3):
        vertices = {i for i, p in enumerate(points)
                    if all(p[j] == 0 for j in missing)}
        assert edges(old_cells, vertices) == edges(new_cells, vertices)

    certificates = []
    by_face = []
    for missing in combinations(range(5), 2):
        vertices = {i for i, p in enumerate(points)
                    if all(p[j] == 0 for j in missing)}
        before, after = triangles(old_cells, vertices), triangles(new_cells, vertices)
        assert len(before) == len(after)
        remaining, new_only = set(before-after), set(after-before)
        used_after = set()
        face_flips = []
        while remaining:
            first = min(remaining)
            remaining.remove(first)
            candidates = []
            for second in sorted(remaining):
                quad = set(first) | set(second)
                replacements = sorted(t for t in new_only if set(t) <= quad)
                if len(quad) == 4 and len(replacements) == 2:
                    candidates.append((second, quad, replacements))
            assert len(candidates) == 1
            second, quad, replacements = candidates[0]
            remaining.remove(second)
            assert not (set(replacements) & used_after)
            used_after.update(replacements)
            before_diagonal = sorted(set(first) & set(second))
            after_diagonal = sorted(set(replacements[0]) & set(replacements[1]))
            assert len(before_diagonal) == len(after_diagonal) == 2
            assert set(before_diagonal).isdisjoint(after_diagonal)
            # This exact equality certifies the conifold relation v1+v3=v2+v4.
            assert tuple(map(sum, zip(*(points[i] for i in before_diagonal)))) == \
                   tuple(map(sum, zip(*(points[i] for i in after_diagonal))))
            assert 0 not in missing  # all affected dual edges join two light vertices
            axes = [j for j in range(5) if j not in missing]
            assert axes[0] == 0
            def xy(i):
                p = points[i]
                assert p[0] % 4 == 0
                return (p[0]//4, p[axes[1]])
            for triangle in (first, second, *replacements):
                a, b, c = map(xy, triangle)
                determinant = (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
                assert abs(determinant) == 1
            # Both diagonal curves meet distinct toric fixed points: no two
            # old (or new) triangle pairs overlap.  Hence the nine flop centers
            # are disjoint, including centers over the same original orbit.
            item = dict(face_missing=list(missing), vertices=sorted(quad),
                        vertex_coordinates=[list(points[i]) for i in sorted(quad)],
                        old_diagonal=before_diagonal, new_diagonal=after_diagonal,
                        old_triangles=[list(first), list(second)],
                        new_triangles=[list(t) for t in replacements])
            face_flips.append(item)
            certificates.append(item)
        assert used_after == new_only
        assert primitive_edge_character(weights, *missing) == 1
        # A pair is floppable in its entire face, not just in the difference.
        for item in face_flips:
            old_diag, new_diag = set(item['old_diagonal']), set(item['new_diagonal'])
            assert {t for t in before if old_diag <= set(t)} == \
                   {tuple(t) for t in item['old_triangles']}
            assert {t for t in after if new_diag <= set(t)} == \
                   {tuple(t) for t in item['new_triangles']}
        by_face.append(dict(face_missing=list(missing), triangles=len(before),
                            common_triangles=len(before & after), flips=len(face_flips)))
    assert len(certificates) == 9
    assert {tuple(item['face_missing']): item['flips'] for item in by_face
            if item['flips']} == {(1,3):2, (1,4):1, (2,3):3, (2,4):1, (3,4):2}
    # The integral cocharacter translating the original light-coordinate
    # pencil to the heavy-coordinate pencil is nu=(1,-4,0,0,0).
    nu = (1, -4, 0, 0, 0)
    assert sum(w*n for w, n in zip(weights, nu)) == 0
    standard = [[1,0,0,0], [1,1,0,0], [0,2,1,0], [0,0,1,1]]
    fourfold = power(standard, 4)
    assert fourfold == [[1,0,0,0], [4,1,0,0], [12,8,1,0], [8,12,4,1]]
    pairing = [[0,-4,-1,-1], [4,0,1,0], [1,-1,0,0], [1,0,0,0]]
    transpose = list(map(list, zip(*fourfold)))
    assert matmul(matmul(transpose, pairing), fourfold) == pairing
    nilpotent = [[fourfold[i][j]-int(i == j) for j in range(4)] for i in range(4)]
    highest = power(nilpotent, 3)
    assert highest == [[0,0,0,0], [0,0,0,0], [0,0,0,0], [128,0,0,0]]
    output = dict(old_coordinate_permutation=list(permutation), ray_count=200,
                  maximal_cone_count=1024, common_maximal_cones=475,
                  cocharacter=list(nu), kummer_degree=4, face_comparison=by_face,
                  unit_parallelogram_flips=certificates, flop_count=9,
                  monodromy=fourfold, polarization=pairing, highest_index=128)
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(json.dumps(output, indent=2)+'\n')
    print('Both fans: the same 200 rays; 1024 basic maximal cones; 475 common cones.')
    print('Subdivisions on all original cones of dimension <=2 agree.')
    print('Ten original 3-cones: five unchanged; other flip counts 2, 1, 3, 1, 2.')
    print('Exactly nine disjoint unit parallelogram flips; all dual edge characters primitive.')
    print('Affected edge coefficients are light-coordinate coefficients, both identically 1.')
    print('Kummer degree 4; T_new=T_old^4 preserves Q; (T_new-I)^3=128 E_41.')
    print('VERIFIED finite hypotheses of the nine-flop integral H^3 comparison.')


if __name__ == '__main__':
    main()
