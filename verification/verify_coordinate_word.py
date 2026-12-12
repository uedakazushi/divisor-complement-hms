"""Check §6 on the two Fermat covers using the unreduced grading.

Only lattice data and possible coefficients are checked.  The nonzero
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


if __name__ == "__main__":
    check((5, 5, 5, 5, 5), 625)
    check((8, 2, 8, 8, 8), 1024)
