#!/usr/bin/env python3
"""Check the three endpoint intersection numbers for the quintic.

Use the x_0 != 0 fan of global_triangulation_exact.json. The compact
divisors E_1,...,E_4 are the interior rays; E_5 is the strict transform.
Only products with compact support are reduced by toric linear relations.
All calculations use integers and the Python standard library.
"""

from functools import lru_cache
from itertools import combinations, permutations, product
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without Python's -O option.")


def det(rows):
    """Determinant of a 4 by 4 integer matrix."""
    total = 0
    for p in permutations(range(4)):
        term = (-1) ** sum(p[i] > p[j] for i, j in combinations(range(4), 2))
        for i, j in enumerate(p):
            term *= rows[i][j]
        total += term
    return total


def local_fan():
    data = json.loads(Path(__file__).with_name("global_triangulation_exact.json").read_text())
    facet = data["facets"][0]
    assert facet["missing_coordinate"] == 0
    rays = {i: tuple(p[1:]) for i, p in enumerate(data["points"]) if p[0] == 0}
    assert len(rays) == 56
    assert set(rays.values()) == {p for p in product(range(6), repeat=4) if sum(p) == 5}
    cones = [tuple(t) for t in facet["tetrahedra"]]
    planes = facet["support_coefficients"]
    assert len(cones) == len(planes) == len(set(map(frozenset, cones))) == 125
    for cone, plane in zip(cones, planes):
        # Normalized volume one in sum(k_i)=5 and strict lower support.
        assert abs(det([rays[i] for i in cone])) == 5
        for i, ray in rays.items():
            gap = data["height"][i] - plane[3] - sum(plane[j] * ray[j] for j in range(3))
            assert (gap == 0) if i in cone else (gap > 0)
    return rays, cones


def check_shuffle(m):
    """Suspended x is odd. The marked z and y are even (Lemma 14.17)."""
    from collections import Counter
    chains = Counter()
    coefficient = 0
    count = 0
    for positions in combinations(range(3*m), m):
        word = 'z' + ''.join('y' if k in positions else 'x' for k in range(3*m))
        count += 1
        # Both products across the marked position vanish. Multiply neighbours.
        for i in range(1, len(word)-1):
            if word[i] == word[i+1]:
                continue
            sign = (-1)**(word[:i].count('x') + (word[i] == 'y'))
            chains[word[:i]+'z'+word[i+2:]] += sign
        # Only the rotations starting with all x's survive y times the
        # product of the delta's. The remaining letters have odd old degree.
        for i in range(len(word)):
            rotated = word[i:]+word[:i]
            if not rotated.startswith('x'*(2*m)):
                continue
            assert 'x' not in rotated[2*m:] and rotated[2*m:].count('z') == 1
            rotation = word[:i].count('x') * word[i:].count('x')
            cup = sum(range(m+1))
            suspension = sum(len(word)-j-1 for j, t in enumerate(rotated) if t != 'x')
            coefficient += (-1)**(rotation+cup+suspension)
    assert not any(chains.values()) and coefficient == m+1
    print(f"m={m}, shuffle terms={count}, boundary=0, trace coefficient={coefficient}")


def check_sphere_tree():
    # Labels record the walls crossed in each of ten caps.
    vertices = [frozenset()] + [frozenset((i, j) for j in range(k))
                               for k in (1, 2) for i in range(10)]
    exponent = {}
    for x, y, z in product(vertices, repeat=3):
        backtracks = len((x ^ y) & (y ^ z))
        assert 2*backtracks == len(x ^ y) + len(y ^ z) - len(x ^ z)
        if x == z:
            assert backtracks == len(x ^ y)
        if len(x) == len(y) == len(z) == 1 and len({x, y, z}) == 3:
            assert backtracks == 1
        exponent[x, y, z] = backtracks
    for a, b, c, d in product(vertices, repeat=4):
        assert exponent[a,b,c] + exponent[a,c,d] == exponent[b,c,d] + exponent[a,b,d]
    print("21 vertices, 9261 products, 194481 associativity tests")


def main():
    for m in (2, 4, 6):
        check_shuffle(m)
    check_sphere_tree()
    rays, cones = local_fan()
    by_vector = {ray: i for i, ray in rays.items()}
    interior = {j: by_vector[tuple(1 + (i == j) for i in range(1, 5))]
                for j in range(1, 5)}
    compact = set(interior.values())
    assert compact == {i for i, ray in rays.items() if min(ray) > 0}

    @lru_cache(None)
    def degree(indices):
        support = set(indices)
        assert len(indices) == 4 and support & compact
        cone = next((t for t in cones if support.issubset(t)), None)
        if cone is None:
            return 0
        if len(support) == 4:
            return 1

        # Remove one occurrence of a repeated ray. Its copy stays in
        # the remaining product, which therefore still has compact support.
        repeated = next(i for i in indices if indices.count(i) > 1)
        rest = list(indices)
        rest.remove(repeated)
        assert set(rest) == support
        rows = [rays[i] for i in cone]
        denominator = det(rows)
        result = 0
        for new, ray in rays.items():
            if new in support:
                continue
            # The coordinate dual to the repeated ray, by Cramer's rule.
            replaced = rows.copy()
            replaced[cone.index(repeated)] = ray
            coefficient, remainder = divmod(det(replaced), denominator)
            assert remainder == 0
            if coefficient:
                result -= coefficient * degree(tuple(sorted(rest + [new])))
        return result

    def exceptional_terms(subset):
        # A full fibre is principal. If E_5 occurs, replace this sum by
        # the negative complementary sum. The sign disappears on squaring.
        indices = set(range(1, 6)) - subset if 5 in subset else subset
        return tuple(interior[j] for j in sorted(indices))

    def intersection(left, right):
        assert left and right and left.isdisjoint(right)
        a = exceptional_terms(left)
        b = exceptional_terms(right)
        return sum(degree(tuple(sorted(term))) for term in product(a, a, b, b))

    triangle = ({1, 2}, {3, 4}, {2, 5})
    for (i, j), expected in zip(combinations(range(3), 2), (10, -4, -4)):
        left, right = triangle[i], triangle[j]
        value = intersection(left - right, right - left)
        assert value == expected
        chi = 2 - value // 2
        bound = 2 + 2 * abs(chi - 1)
        assert bound == (10 if value == 10 else 8)
        print(f"{sorted(left)} vs {sorted(right)}: B^2 C^2 = {value}, "
              f"chi = {chi}, endpoint Ext dimension >= {bound}")
    print("VERIFIED: all three endpoint bounds exceed the middle dimension 2.")


if __name__ == "__main__":
    main()
