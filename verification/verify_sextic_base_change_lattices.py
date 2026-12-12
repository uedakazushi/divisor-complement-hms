#!/usr/bin/env python3
"""Independent exact audit of the sextic quadratic toroidal base change.

Uses full four-dimensional rational ray matrices, rather than the affine
three-dimensional coordinates in the construction's own verifier.  This
checks the lattice covolume normalization, primitivity, coherent supports,
coverage by normalized volume, and the boundary/gluing counts.
"""

from fractions import Fraction as F
from itertools import combinations, permutations, product


def det(rows):
    n = len(rows)
    result = F(0)
    for perm in permutations(range(n)):
        inversions = sum(perm[i] > perm[j] for i in range(n) for j in range(i+1,n))
        term = F((-1)**inversions)
        for i, j in enumerate(perm):
            term *= rows[i][j]
        result += term
    return result


def solve(rows, rhs):
    denominator = det(rows)
    assert denominator
    answer = []
    for column in range(len(rows)):
        replaced = [list(row) for row in rows]
        for i in range(len(rows)):
            replaced[i][column] = rhs[i]
        answer.append(det(replaced) / denominator)
    return answer


def dot(a, b):
    return sum((x*y for x,y in zip(a,b)), F(0))


def boundary(tetrahedra):
    incidences = {}
    for t in tetrahedra:
        for face in combinations(t, 3):
            face = tuple(sorted(face))
            incidences[face] = incidences.get(face, 0) + 1
    assert set(incidences.values()) <= {1, 2}
    return {face for face, multiplicity in incidences.items() if multiplicity == 1}


def main():
    unit = [tuple(F(i == j) for j in range(4)) for i in range(4)]
    half = (F(1,2),)*4
    twice = [tuple(2*x for x in row) for row in unit]
    pairs = list(combinations(range(4), 2))
    points = twice + [tuple(x+y for x,y in zip(unit[i],unit[j])) for i,j in pairs]
    number = {pair:4+i for i,pair in enumerate(pairs)}
    mid = lambda i,j:number[tuple(sorted((i,j)))]

    # Bases of ker(sum) plus a height-one lattice vector.
    ordinary_basis = [(F(1),F(0),F(0),F(-1)),
                      (F(0),F(1),F(0),F(-1)),
                      (F(0),F(0),F(1),F(-1)), twice[3]]
    orbifold_basis = [ordinary_basis[0], ordinary_basis[1],
                     (F(1,2),F(1,2),F(1,2),F(-3,2)), twice[3]]
    old_orbifold_basis = unit[:3] + [half]
    assert abs(det(ordinary_basis)) == 2
    assert abs(det(orbifold_basis)) == 1
    assert abs(det(old_orbifold_basis)) == F(1,2)
    assert abs(det(orbifold_basis))/abs(det(old_orbifold_basis)) == 2

    # Exact enumeration in twice the coordinates, without a search cutoff.
    compositions = [u for u in product(range(5), repeat=4) if sum(u) == 4]
    ordinary_slice = {tuple(F(x,2) for x in u) for u in compositions
                      if all(x % 2 == 0 for x in u)}
    orbifold_slice = {tuple(F(x,2) for x in u) for u in compositions
                     if len({x % 2 for x in u}) == 1}
    assert ordinary_slice == set(points)
    assert orbifold_slice == set(points + [half])
    for i in range(4):
        assert {p for p in ordinary_slice if p[i] == 0} == {
            p for p in orbifold_slice if p[i] == 0}

    faces = []
    for indices in combinations(range(4), 3):
        for i in indices:
            j,k = [j for j in indices if j != i]
            faces.append(tuple(sorted((i,mid(i,j),mid(i,k)))))
        i,j,k = indices
        faces.append(tuple(sorted((mid(i,j),mid(i,k),mid(j,k)))))
    assert len(set(faces)) == 16

    ordinary = [tuple([i] + [mid(i,j) for j in range(4) if j != i]) for i in range(4)]
    equator = [mid(0,2),mid(0,3),mid(1,3),mid(1,2)]
    ordinary += [(mid(0,1),mid(2,3),equator[i],equator[(i+1)%4]) for i in range(4)]
    orbifold = [(10,*face) for face in faces]

    heights = [0]*4 + [-10]*6
    heights[mid(0,1)] = -11
    data = [("ordinary",points,heights,ordinary,ordinary_basis,F(2),8),
            ("orbifold",points+[half],heights+[-1000],orbifold,orbifold_basis,F(1),16)]
    for label,rays,values,cells,lattice_basis,covolume,target_volume in data:
        minimum_gap = None
        for ray in rays:
            assert sum(ray)/2 == 1  # integral height one implies primitive
        for cell in cells:
            rows = [rays[i] for i in cell]
            assert abs(det(rows)) == covolume  # full toric Z-basis, not just a simplex
            support = solve(rows, [F(values[i]) for i in cell])
            assert all(dot(support,b).denominator == 1 for b in lattice_basis)
            for i,ray in enumerate(rays):
                gap = F(values[i])-dot(support,ray)
                if i in cell:
                    assert gap == 0
                else:
                    assert gap > 0
                    minimum_gap = gap if minimum_gap is None else min(minimum_gap,gap)
        outer_volume = abs(det(twice))/covolume
        assert outer_volume == target_volume == len(cells)
        # Strict coherent supports give disjoint cone interiors; equality of
        # normalized volumes now establishes coverage of the original cone.
        assert boundary(cells) == set(faces)
        print(f"{label}: covolume={covolume}, full ray determinants={covolume}, "
              f"unit cones={len(cells)}, outer volume={outer_volume}, support gap>={minimum_gap}")

    glued = ordinary + orbifold
    vector = [len({tuple(sorted(face)) for t in glued for face in combinations(t,k)})
              for k in range(1,5)]
    assert vector == [11,35,48,24]
    assert boundary(glued) == set()
    print("Boundary lattices and all 16 boundary triangles agree.")
    print(f"Glued f-vector={tuple(vector)}; every triangle has two adjacent tetrahedra.")
    print("PASS: normalization lattices, integral supports, full-dimensional regularity, and coverage.")


if __name__ == "__main__":
    main()
