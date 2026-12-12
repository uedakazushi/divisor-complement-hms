"""Check §6 on the two Fermat covers using the unreduced grading.

We check lattice data, possible coefficients and induced forests.  The nonzero
coefficient is a separate input from GHHPS.  No disc moduli are counted.
"""
from itertools import product
from math import prod

SUBSETS = tuple(product(range(2), repeat=5))
EMPTY = (0,) * 5
E0 = (1, 0, 0, 0, 0)


def in_lattice(v, d):
    # The common residue of the all-ones generator is unique modulo h=d0.
    return all((x - v[0]) % di == 0 for x, di in zip(v, d))


def coefficient(d, k, counts, output, order):
    """Solve the vector grading, then check the scalar part modulo (-8,1)."""
    ell = counts[0] - output[0] - d[0] * order
    residual = tuple(x - y - ell for x, y in zip(counts, output))
    if any(r < 0 or r % di for r, di in zip(residual, d)):
        return None
    a = tuple(r // di for r, di in zip(residual, d))
    assert a[0] == order
    scalar_in = 2 - k - sum(counts)
    scalar_out = sum((2 - 2*di)*ai for di, ai in zip(d, a)) - sum(output)
    if scalar_in - scalar_out != -8 * ell:
        return None
    return a


def check(d, deck_size):
    h = d[0]
    w = tuple(h // di for di in d)
    assert sum(w) == h and prod(d) == h * deck_size
    assert [v for v in SUBSETS if in_lattice(v, d)] == [EMPTY, (1,)*5]
    assert [k for k in range(1, h + 1)
            if in_lattice((k, 0, 0, 0, 0), d)] == [h]
    simplex = {v for v in product(*(range(di+1) for di in d))
               if sum(x*y for x, y in zip(v, w)) == h and in_lattice(v, d)}
    expected = {tuple(di if i == j else 0 for i in range(5))
                for j, di in enumerate(d)}
    expected.add((1,)*5)
    if h == 8:
        expected.add((2, 0, 2, 2, 2))
    assert simplex == expected

    # Inner factors of [mu_*,b] can have any arity from zero to h.
    # Include q^1 and a higher-order check of the w-translation law.
    for order in range(3):
        pure = []
        for k in range(h + 1):
            for output in SUBSETS:
                a = coefficient(d, k, (k, 0, 0, 0, 0), output, order)
                if a is not None:
                    pure.append((k, output, a))
        target = tuple(x+(order-1)*y for x, y in zip(E0, w))
        assert pure == ([] if order == 0 else [(h, EMPTY, target)])
    # b may have arity zero and any output, with no fine grading constraint.
    outer = 0
    for s in range(h + 1):
        for result in SUBSETS:
            counts = (s + result[0], *result[1:])
            assert coefficient(d, s+1, counts, EMPTY, 0) is None
            outer += 1
    # Control: at positive order the unchanged single letter does contribute.
    assert coefficient(d, h, (h, 0, 0, 0, 0), EMPTY, 1) == E0
    print(f"h={h}, deck={deck_size}, simplex={len(simplex)}, "
          f"q^1 pure=(arity {h}, unit, r0), inner/outer q^0 exclusions "
          f"{len(SUBSETS)*(h+1)}/{outer}")


def check_cycle(d):
    """Find the actual lift labels, then use the original (two-part) grading."""
    h = d[0]
    volume = (1,) * 5
    reverse = (0, 1, 1, 1, 1)
    labels = {}
    for v in SUBSETS:
        for i in range(h):
            if in_lattice((v[0] - i, *v[1:]), d):
                assert v not in labels
                labels[v] = i
    assert labels == {EMPTY: 0, E0: 1, reverse: h-1, volume: 0}
    found = []
    tested = 0
    # Unit-free words depend on counts.  Test all count vectors up to length 2h.
    # The text gives an independent inequality without an arity cutoff.
    for f, b, t in product(range(2*h + 1), repeat=3):
        k = f + b + t
        if k > 2*h:
            continue
        for output in labels:
            tested += 1
            candidate = coefficient(d, k, (f+t,) + (b+t,)*4, output, 0)
            if candidate is not None:
                found.append((f, b, t, output, candidate))
    assert found == [(1, 1, 0, volume, EMPTY)]
    print(f"h={h}, cycle: {tested} tests, only forward/backward to volume")


def prufer_tree(code, n):
    """Undirected labelled tree of order n corresponding to a Prüfer word."""
    remaining = set(range(n))
    edges = []
    for i, parent in enumerate(code):
        leaf = min(remaining.difference(code[i:]))
        edges.append((leaf, parent))
        remaining.remove(leaf)
    if n > 1:
        edges.append(tuple(sorted(remaining)))
    return tuple(sorted(tuple(sorted(e)) for e in edges))


def check_tree_refinement():
    """One extra cut at a time, since the half-dimension formula is additive."""
    trials = trees = 0
    for n in range(1, 7):
        codes = product(range(n), repeat=max(n-2, 0))
        all_trees = {prufer_tree(code, n) for code in codes}
        assert len(all_trees) == n**max(n-2, 0)
        trees += len(all_trees)
        for edges in all_trees:
            adjacent = [set() for _ in range(n)]
            for i, j in edges:
                adjacent[i].add(j)
                adjacent[j].add(i)
            for bits in product(range(2), repeat=n):
                trials += 1
                loss = sum(bits) - sum(bits[i]*bits[j] for i, j in edges)
                selected = {i for i in range(n) if bits[i]}
                components = 0
                while selected:
                    components += 1
                    frontier = [selected.pop()]
                    while frontier:
                        new = adjacent[frontier.pop()] & selected
                        frontier.extend(new)
                        selected.difference_update(new)
                assert loss == components
                assert loss >= int(any(bits))
    print(f"tree incidence: {trees} labelled trees, {trials} induced forests")


if __name__ == "__main__":
    check((5, 5, 5, 5, 5), 625)
    check((8, 2, 8, 8, 8), 1024)
    check_cycle((5, 5, 5, 5, 5))
    check_cycle((8, 2, 8, 8, 8))
    check_tree_refinement()
