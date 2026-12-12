#!/usr/bin/env python3
"""Exact compatible 8/16 tetrahedron subdivisions for quadratic base change.

The four coordinates label the four global components of the sextic SNC
stack fiber. Heights are shared by the two deepest cells. Consequently the
subdivisions glue over all their common strata.
"""

import itertools

from verify_sextic_stack_triangulation import det4


def basis(i):
    return tuple(int(j == i) for j in range(4))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def supporting_plane(coordinates, heights, tetrahedron):
    a = [list(coordinates[i]) + [1] for i in tetrahedron]
    b = [heights[i] for i in tetrahedron]
    determinant = det4(a)
    assert abs(determinant) == 1
    numerator = []
    for column in range(4):
        matrix = [row[:] for row in a]
        for row in range(4):
            matrix[row][column] = b[row]
        numerator.append(det4(matrix) * determinant)
    gaps = []
    for i, x in enumerate(coordinates):
        gap = heights[i] - numerator[3] - sum(numerator[j] * x[j] for j in range(3))
        if i in tetrahedron:
            assert gap == 0
        else:
            assert gap > 0
            gaps.append(gap)
    return min(gaps)


def main():
    vertices = [tuple(2 * k for k in basis(i)) for i in range(4)]
    pairs = list(itertools.combinations(range(4), 2))
    midpoints = [add(basis(i), basis(j)) for i, j in pairs]
    boundary = vertices + midpoints
    midpoint_index = {pair: 4 + index for index, pair in enumerate(pairs)}

    def mid(i, j):
        return midpoint_index[tuple(sorted((i, j)))]

    # Four corner tetrahedra and four tetrahedra around the selected diagonal.
    ordinary_tetrahedra = [tuple([i] + [mid(i, j) for j in range(4) if j != i])
                            for i in range(4)]
    diagonal = (mid(0, 1), mid(2, 3))
    equator = [mid(0, 2), mid(0, 3), mid(1, 3), mid(1, 2)]
    ordinary_tetrahedra.extend(tuple([*diagonal, equator[i], equator[(i + 1) % 4]])
                                for i in range(4))

    # The chosen boundary subdivision: three corner triangles plus one middle
    # triangle on each original facet. It is selected by the heights below.
    boundary_triangles = []
    for missing in range(4):
        indices = [i for i in range(4) if i != missing]
        for i in indices:
            others = [j for j in indices if j != i]
            boundary_triangles.append((i, mid(i, others[0]), mid(i, others[1])))
        i, j, k = indices
        boundary_triangles.append((mid(i, j), mid(i, k), mid(j, k)))
    assert len(boundary_triangles) == 16

    boundary_heights = [0] * 4 + [-10] * 6
    boundary_heights[mid(0, 1)] = -11
    ordinary_coordinates = [p[:3] for p in boundary]
    ordinary_gaps = [supporting_plane(ordinary_coordinates, boundary_heights, t)
                     for t in ordinary_tetrahedra]

    # For N'= {n in Z^4+(1/2)(1,1,1,1)Z : sum n_i even}, an affine
    # lattice basis on sum n_i=2 gives coordinates (n1-n3,n2-n3,2*n3).
    stack_coordinates = [(p[0] - p[2], p[1] - p[2], 2 * p[2]) for p in boundary]
    stack_coordinates.append((0, 0, 1))  # p=(1/2,1/2,1/2,1/2)
    stack_heights = boundary_heights + [-1000]
    stack_tetrahedra = [tuple([10, *triangle]) for triangle in boundary_triangles]
    stack_gaps = [supporting_plane(stack_coordinates, stack_heights, t)
                  for t in stack_tetrahedra]

    def actual_boundary(tetrahedra):
        faces = {}
        for tetrahedron in tetrahedra:
            for triangle in itertools.combinations(tetrahedron, 3):
                key = tuple(sorted(triangle))
                faces[key] = faces.get(key, 0) + 1
        return {triangle for triangle, count in faces.items() if count == 1}

    chosen_boundary = {tuple(sorted(t)) for t in boundary_triangles}
    assert actual_boundary(ordinary_tetrahedra) == chosen_boundary
    assert actual_boundary(stack_tetrahedra) == chosen_boundary
    assert len(ordinary_tetrahedra) == 8
    assert len(stack_tetrahedra) == 16

    # Gluing these balls along their common boundary gives the new dual S^3.
    glued = ordinary_tetrahedra + stack_tetrahedra
    f_vector = []
    for size in range(1, 5):
        simplices = {tuple(sorted(face)) for t in glued
                     for face in itertools.combinations(t, size)}
        f_vector.append(len(simplices))
    assert f_vector == [11, 35, 48, 24]
    print(f"Ordinary cell: 8 unit tetrahedra; support gap >= {min(ordinary_gaps)}")
    print(f"Index-two cell: 16 unit tetrahedra; support gap >= {min(stack_gaps)}")
    print("All 16 boundary triangles agree, with identical component-label heights.")
    print("VERIFIED: coherent compatible toroidal subdivision; dual f-vector (11,35,48,24).")


if __name__ == '__main__':
    main()
