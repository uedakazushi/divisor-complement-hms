#!/usr/bin/env python3
"""Exact algebra checks for the v12 finite Borel cone.

Standard library only.  This checks finite integral Euler presentations,
their top kernels, stabilization ranges, and the j=1 low-degree u data.
The small unimodular lattices are algebra fixtures, not assertions that
they are the actual projective surfaces.  No Floer comparison is proved
or tested here.
"""

from fractions import Fraction
from itertools import combinations
from math import gcd, prod
import json


def determinant(matrix):
    n = len(matrix)
    if n == 0:
        return 1
    assert all(len(row) == n for row in matrix)
    work = [[Fraction(x) for x in row] for row in matrix]
    answer = Fraction(1)
    for col in range(n):
        pivot = next((r for r in range(col, n) if work[r][col]), None)
        if pivot is None:
            return 0
        if pivot != col:
            work[col], work[pivot] = work[pivot], work[col]
            answer = -answer
        scale = work[col][col]
        answer *= scale
        for r in range(col + 1, n):
            multiple = work[r][col] / scale
            for c in range(col + 1, n):
                work[r][c] -= multiple * work[col][c]
            work[r][col] = 0
    assert answer.denominator == 1
    return answer.numerator


def smith_invariants(matrix, source_rank):
    """Obtain nonzero Smith factors from gcds of all minors (small matrices)."""
    target_rank = len(matrix)
    assert all(len(row) == source_rank for row in matrix)
    factors = []
    preceding = 1
    for size in range(1, min(source_rank, target_rank) + 1):
        divisor = 0
        for rows in combinations(range(target_rank), size):
            for cols in combinations(range(source_rank), size):
                minor = [[matrix[r][c] for c in cols] for r in rows]
                divisor = gcd(divisor, abs(determinant(minor)))
                if divisor == 1:
                    break
            if divisor == 1:
                break
        if divisor == 0:
            break
        assert divisor % preceding == 0
        factors.append(divisor // preceding)
        preceding = divisor
    assert all(b % a == 0 for a, b in zip(factors, factors[1:]))
    return tuple(factors)


class SurfaceRing:
    def __init__(self, b, m, primitive_square):
        assert b in (2, 3)
        self.b = b
        self.m = m
        self.D = primitive_square
        self.Q = [[0] * b for _ in range(b)]
        self.Q[0][1] = self.Q[1][0] = 1
        self.Q[1][1] = -primitive_square
        if b == 3:
            self.Q[2][2] = 1
        self.h = [m * primitive_square, m] + [0] * (b - 2)
        self.ell = [sum(self.h[r] * self.Q[r][c] for r in range(b))
                    for c in range(b)]
        self.d = sum(x * y for x, y in zip(self.h, self.ell))
        assert abs(determinant(self.Q)) == 1
        assert self.d == m * m * primitive_square

    def basis(self, half_degree, N):
        answer = []
        if 0 <= half_degree <= N:
            answer.append((0, 0, half_degree))
        if 0 <= half_degree - 1 <= N:
            answer.extend((2, i, half_degree - 1) for i in range(self.b))
        if 0 <= half_degree - 2 <= N:
            answer.append((4, 0, half_degree - 2))
        return answer

    def euler(self, half_degree, N, j):
        source = self.basis(half_degree, N)
        target = self.basis(half_degree + 1, N)
        positions = {v: i for i, v in enumerate(target)}
        matrix = [[0] * len(source) for _ in target]
        for c, (degree, index, power) in enumerate(source):
            terms = []
            if degree == 0:
                terms.extend(((2, i, power), x) for i, x in enumerate(self.h))
            elif degree == 2:
                terms.append(((4, 0, power), self.ell[index]))
            if power < N:
                terms.append(((degree, index, power + 1), -j))
            for key, coefficient in terms:
                matrix[positions[key]][c] += coefficient
        return source, target, matrix

    def cohomology(self, degree, N, j):
        """Return free rank and nontrivial torsion invariant factors."""
        if degree % 2:
            source, target, matrix = self.euler((degree - 1) // 2, N, j)
            factors = smith_invariants(matrix, len(source))
            return len(source) - len(factors), ()
        source, target, matrix = self.euler(degree // 2 - 1, N, j)
        factors = smith_invariants(matrix, len(source))
        return len(target) - len(factors), tuple(x for x in factors if x > 1)

    def kappa(self, N, j):
        assert N >= 2
        rho = gcd(gcd(j * j, self.m * j), self.d)
        vector = {(4, 0, N - 2): self.d // rho,
                  (0, 0, N): j * j // rho}
        vector.update({(2, i, N - 1): j * x // rho
                       for i, x in enumerate(self.h)})
        assert gcd(*vector.values()) == 1
        return vector


def matvec(matrix, vector):
    return [sum(x * y for x, y in zip(row, vector)) for row in matrix]


def times_u(vector, N):
    return {(degree, index, power + 1): value
            for (degree, index, power), value in vector.items() if power < N}


def remove_zero_entries(vector):
    return {key: value for key, value in vector.items() if value}


def verify_fixture(b, m, D, j):
    ring = SurfaceRing(b, m, D)
    g = gcd(m, j)
    rho = g * g * gcd(D, j // g)
    expected_t4 = tuple(sorted(x for x in
                              [g, g] + [j] * (b - 2) +
                              [j * gcd(D, j // g)] if x > 1))
    # N=1 has a genuinely finite top Euler cokernel; it is not stable H^4.
    source, target, matrix = ring.euler(1, 1, j)
    assert len(source) == len(target) == b + 1
    assert abs(determinant(matrix)) == j ** (b - 1) * ring.d
    assert ring.cohomology(3, 1, j) == (0, ())
    rank4, torsion4 = ring.cohomology(4, 1, j)
    assert rank4 == 0 and prod(torsion4) == j ** (b - 1) * ring.d
    # N=2 contains all stable degrees 0,2,4, but must retain its odd top.
    assert ring.cohomology(0, 2, j) == (1, ())
    assert ring.cohomology(2, 2, j) == (b, (g,) if g > 1 else ())
    assert ring.cohomology(4, 2, j) == (1, expected_t4)
    assert ring.cohomology(5, 2, j) == (1, ())
    assert ring.cohomology(6, 2, j) == (0, expected_t4)
    assert ring.cohomology(7, 2, j) == (b, ())
    assert ring.cohomology(8, 2, j) == (0, (g,) if g > 1 else ())
    assert ring.cohomology(9, 2, j) == (1, ())
    for N in (2, 3):
        source, target, matrix = ring.euler(N, N, j)
        kernel = ring.kappa(N, j)
        assert matvec(matrix, [kernel.get(key, 0) for key in source]) == [0] * len(target)
        assert ring.cohomology(2 * N + 1, N, j) == (1, ())
        square = remove_zero_entries(times_u(times_u(kernel, N), N))
        assert square == {(4, 0, N): ring.d // rho}
        restriction = {key: value for key, value in ring.kappa(N + 1, j).items()
                       if key[2] <= N}
        assert remove_zero_entries(restriction) == remove_zero_entries(times_u(kernel, N))
        # Matrices governing H^k, k<=2N, really are unchanged by stabilization.
        for degree in range(0, 2 * N + 1):
            r = (degree - 1) // 2 if degree % 2 else degree // 2 - 1
            if degree % 2:
                # Odd stable kernels are zero; their target at the endpoint is present.
                assert ring.cohomology(degree, N, j) == (0, ())
                assert ring.cohomology(degree, N + 1, j) == (0, ())
            else:
                assert ring.euler(r, N, j) == ring.euler(r, N + 1, j)
    if j == 1:
        # Evaluate u=h. This is a primitive quotient functional on stable H^4.
        source, target, matrix = ring.euler(1, 2, j)
        evaluation = []
        for degree, index, power in target:
            evaluation.append(ring.d if degree == 0 else
                              ring.ell[index] if degree == 2 else 1)
        assert all(sum(evaluation[r] * matrix[r][c] for r in range(len(target))) == 0
                   for c in range(len(source)))
        assert gcd(*evaluation) == 1
        assert evaluation[target.index((0, 0, 2))] == ring.d
        assert gcd(*ring.h) == m
        assert ring.cohomology(4, 1, 1) == (0, (ring.d,) if ring.d > 1 else ())
    return {"b": b, "m": m, "D": D, "j": j, "d": ring.d,
            "N1_H4_order": prod(torsion4), "N2_H5_rank": 1}


def main():
    fixtures = [
        (2, 1, 2, 1),
        (2, 1, 270, 1),
        (2, 1, 198, 1),
        (3, 1, 270, 5),
        (3, 1, 198, 11),
        (2, 2, 3, 4),
        (3, 2, 6, 6),
    ]
    verified = [verify_fixture(*case) for case in fixtures]
    print(json.dumps({
        "status": "PASS",
        "scope": "exact finite-cone algebra only; not a Floer proof",
        "fixture_count": len(verified),
        "checks": ["N1 determinant and finite torsion", "N2 top odd kernel retained",
                   "N2 and N3 primitive kernel and u-square", "stable low-degree presentations",
                   "cohomological truncation", "j1 low-degree integral u evaluation"],
        "fixtures": verified,
    }, indent=2))


if __name__ == "__main__":
    main()
