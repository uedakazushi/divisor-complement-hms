#!/usr/bin/env python3
"""Verify the endpoint pairing and the four-branch bound in §17.

Use the exact fan checked by verify_endpoint_obstruction. Reduce each
intersection by the character relations on the compact exceptional locus.
The complementary case has chi(O_C(-B)) = -1.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
import sys

sys.dont_write_bytecode = True
if __package__:
    from .verify_endpoint_obstruction import det, local_fan
else:
    from verify_endpoint_obstruction import det, local_fan

if not __debug__:
    raise RuntimeError("Run without Python's -O option.")

ALL = frozenset(range(1, 6))
SUBSETS = [frozenset(items) for size in range(1, 5)
           for items in combinations(sorted(ALL), size)]


def intersection_function():
    rays, cones = local_fan()
    exceptional = {ray.index(2) + 1: i for i, ray in rays.items() if min(ray) > 0}
    assert set(exceptional) == set(range(1, 5))
    compact = set(exceptional.values())

    @lru_cache(None)
    def degree(indices):
        support = set(indices)
        assert len(indices) == 4 and support & compact
        cone = next((c for c in cones if support.issubset(c)), None)
        if cone is None:
            return 0
        if len(support) == 4:
            return 1
        repeated = next(i for i in indices if indices.count(i) > 1)
        residual = list(indices)
        residual.remove(repeated)
        assert set(residual) == support
        rows = [rays[i] for i in cone]
        denominator = det(rows)
        numerator = 0
        for new in rays.keys() - support:
            test = rows.copy()
            test[cone.index(repeated)] = rays[new]
            coeff = det(test)
            if coeff:
                numerator -= coeff * degree(tuple(sorted(residual + [new])))
        result, remainder = divmod(numerator, denominator)
        assert remainder == 0
        return result

    def terms(subset):
        # A principal total fibre allows a change to its complement.
        # The minus sign disappears after squaring.
        indices = ALL - subset if 5 in subset else subset
        return [exceptional[i] for i in indices]

    @lru_cache(None)
    def intersection(b, c):
        assert b and c and not (b & c)
        x, y = terms(b), terms(c)
        return sum(degree(tuple(sorted(term))) for term in product(x, x, y, y))

    return intersection


def main():
    intersection = intersection_function()
    groups = defaultdict(list)
    for b, c in combinations(SUBSETS, 2):
        if not b & c:
            groups[5 in (b | c), len(b), len(c)].append(intersection(b, c))

    expected = {
        (False, 1, 1): (6, {2}),
        (False, 1, 2): (12, {2, 4}),
        (False, 1, 3): (4, {0, 2, 4}),
        (False, 2, 2): (3, {4, 6, 10}),
        (True, 1, 1): (4, {-4}),
        (True, 1, 2): (18, {-6, -4}),
        (True, 1, 3): (16, {-10, -8, -6, -4}),
        (True, 1, 4): (5, {-16, -10, -8, -4}),
        (True, 2, 2): (12, {-8, -6, -4}),
        (True, 2, 3): (10, {-8, -6, -4, -2, 0, 2}),
    }
    assert {key: (len(v), set(v)) for key, v in groups.items()} == expected
    for key, values in sorted(groups.items()):
        print("5 in union, sizes:", key, "pairs:", len(values),
              "intersection numbers:", sorted(set(values)))

    def pairing(i, j):
        if i == j:
            return 2
        b, c = i - j, j - i
        if not b or not c:
            return 1
        number = intersection(b, c)
        assert number % 2 == 0
        return number // 2 - 1 - int((b | c) == ALL)

    graph = {i: set() for i in SUBSETS}
    for i, j in combinations(SUBSETS, 2):
        assert pairing(i, j) == pairing(j, i)
        if pairing(i, j) == 0:
            assert (5 in i) == (5 in j)
            assert min(len(i - j), len(j - i)) == 1
            graph[i].add(j)
            graph[j].add(i)

    def cliques(candidates):
        yield ()
        for k, i in enumerate(candidates):
            for tail in cliques([j for j in candidates[k+1:] if j in graph[i]]):
                yield (i,) + tail

    counts = Counter(map(len, cliques(SUBSETS)))
    assert len(SUBSETS) == 30 and counts[2] == 84 and max(counts) == 4
    assert counts[4] == 8
    print("Pairwise orthogonal subfamilies by size:", dict(sorted(counts.items())))
    pairs = [i for i in SUBSETS if len(i) == 2]
    for i, j in combinations(pairs, 2):
        assert (j in graph[i]) == ((5 in i) == (5 in j) and bool(i & j))
    fours = [c for c in cliques(pairs) if len(c) == 4]
    assert fours == [tuple(i for i in pairs if 5 in i)]
    print("VERIFIED: 90 disjoint differences, 435 pairs, maximum 4.")


if __name__ == "__main__":
    main()
