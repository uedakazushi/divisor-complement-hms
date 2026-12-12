"""Check §6 on the four Fermat covers using the unreduced grading.

We check lattice data, possible coefficients and induced forests.  The nonzero
coefficient is a separate input from GHHPS.  No disc moduli are counted.
"""
from itertools import product
from math import prod

SUBSETS = tuple(product(range(2), repeat=5))
EMPTY = (0,) * 5
E0 = (1, 0, 0, 0, 0)
# (Fermat exponents, order of the pants deck group, order of the mirror group)
FERMAT_DATA = (
    ((5, 5, 5, 5, 5), 625, 125),
    ((6, 3, 6, 6, 6), 648, 108),
    ((8, 2, 8, 8, 8), 1024, 128),
    ((10, 2, 5, 10, 10), 1000, 100),
)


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
    if h in (8, 10):
        expected.add((2, 0, 2, 2, 2))
    assert simplex == expected
    # Only the five vertices enter Xi_0. No two non-unit ambient
    # weights share a factor, so singularities are confined to fixed points.
    assert {v for v in simplex if v.count(0) >= 2} == expected - {
        (1,)*5, (2, 0, 2, 2, 2)}
    assert all(sum(wi % p == 0 for wi in w) <= 1 for p in range(2, h+1))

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


def check_mirror_paths(d, group_order):
    """Check the five paths O -> O(h) before imposing F_t=0 (§4).

    Characters are evaluated on every element of ker(product), in units
    of 1/h. This is a different group from the pants deck group.
    """
    h = d[0]
    w = tuple(h//di for di in d)
    group = [(0, *g) for g in product(*(range(0, h, wi) for wi in w[1:]))
             if sum(g) % h == 0]
    assert len(group) == group_order
    chars = list(zip(*group))
    trivial = (0,)*len(group)
    assert chars[0] == trivial and all(c != trivial for c in chars[1:])
    paths = [(i,)*di for i, di in enumerate(d) if i] + [tuple(range(5))]
    for path in paths + [(0,)*h]:
        degree, twist = 0, trivial
        for i in path:
            degree += w[i]
            twist = tuple((a+b) % h for a, b in zip(twist, chars[i]))
        assert (degree, twist) == (h, trivial)
    # At [1:0:0:0:0], even after replacing any one arrow, every path
    # in F_0 has an unchanged vanishing factor. The t-derivative x_0^h
    # evaluates to one, so the linearized relation cannot be restored.
    point = E0
    for path in paths:
        for j in range(len(path)):
            assert prod(point[i] for i in path[:j]+path[j+1:]) == 0
    assert point[0]**h == 1
    print(f"h={h}, |G|={len(group)}, five paths + smoothing term: "
          "trivial final character, first-order obstruction at coordinate point")



def check_deformations(d):
    """LU22 (2.17), (3.12), (3.13) for all elements of ker chi (§8).

    Coordinates of a group element are exponents in units of 1/h.
    A missing x_i contributes -1 via the normal determinant. The
    extra dual x_0 in (3.13) contributes -1 as well.
    """
    from fractions import Fraction
    from itertools import permutations
    h = d[0]
    w = tuple(h//x for x in d)
    matches, total = [], 0
    for g in product(*(range(0, h, wi) for wi in w[1:])):
        total += 1
        moved = tuple(int(z != 0) for z in ((-sum(g)) % h, *g))
        c = sum(moved)
        for extra in range(2):
            if (extra and moved[0]) or (2-c-extra) % 2:
                continue
            u = (2-c-extra)//2
            # Enumerate every monomial of the required weighted degree.
            target = u*h + sum(m*v for m, v in zip(moved, w)) + extra
            if target < 0:
                continue
            ranges = [range(1 if m else a-1)
                      for m, a in zip(moved[1:], d[1:])]
            for b in product(*ranges):
                r = target - sum(v*i for v, i in zip(w[1:], b))
                if r < 0 or (moved[0] and r):
                    continue
                # Restrict characters to each generator of product(mu_a).
                if all((bi-mi-r+moved[0]+extra) % a == 0
                       for bi, mi, a in zip(b, moved[1:], d[1:])):
                    matches.append((c, extra, u, r, b))
    assert total == prod(d[1:])
    k = 2 if d[1] == 2 else 1
    assert sorted(matches) == [
        (0, 0, 1, k, tuple(k % a for a in d[1:])),
        (0, 0, 1, h, (0, 0, 0, 0)),
    ]
    # Determinant of the logarithmic Hessian divided by P^4.
    a = d[1:]
    det = 0
    for p in permutations(range(4)):
        sign = (-1)**sum(p[i] > p[j] for i in range(4) for j in range(i+1,4))
        det += sign * prod(1-a[i] if p[i] == i else 1 for i in range(4))
    assert det == prod(a) * (1-sum(Fraction(1,x) for x in a)) == prod(a)//h
    if h == 10:
        assert (-4)**5 == -1024
    print(f"h={h}: {total} sectors, HH^2 only r={k},{h}, det={det}")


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


def check_auxiliary_system():
    """PS Def. 1.1 for the rank-one relative classes, without testing Bertini."""
    def check_counts(classes):
        return all(classes.count(x) >= 4 for x in set(classes))

    tested = 0
    for d, _, _ in FERMAT_DATA:
        h = d[0]
        for m in (h, 2*h, 3*h):
            assert not check_counts([1, m, m, m])
            assert check_counts([m]*4)
            assert check_counts([m]*4 + [m+h]*4)
            for a in range(-8, 9):
                # Polarity uses the primitive integral lattice even for m > 1.
                assert (a >= 0) == all(v*a >= 0 for v in [m, m+h])
                if a >= 0:
                    marks = [m*a]*4
                    assert sum(marks) == 4*m*a
                    assert {n//m for n in marks} == {a}
                tested += 1
    assert check_counts([1]*4)
    print(f"auxiliary systems: {tested} rank-one tests, 12 mixed systems excluded")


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
    for powers, deck, group in FERMAT_DATA:
        check(powers, deck)
        check_cycle(powers)
        check_deformations(powers)
        check_mirror_paths(powers, group)
    check_tree_refinement()
    check_auxiliary_system()
