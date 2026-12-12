"""Check the invariant monomial composition matrices in the two Fermat pencils.

All exponents are integers. The character comparison evaluates every element
of the finite group. The only indeterminate t is the B-side coordinate.
"""
from itertools import combinations, product
from math import prod

from sympy import Matrix, symbols, zeros


def monomials(weights, degree):
    if not weights:
        if degree == 0:
            yield ()
        return
    first = weights[0]
    for exponent in range(degree // first + 1):
        for rest in monomials(weights[1:], degree - exponent * first):
            yield (exponent, *rest)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def check(h, powers, group_order, milnor, dimensions):
    weights = (1, *(h // a for a in powers))
    assert sum(weights) == h and prod(a - 1 for a in powers) == milnor
    group = [(0, *g) for g in product(*(range(0, h, w) for w in weights[1:]))
             if sum(g) % h == 0]
    assert len(group) == group_order

    def invariant(exponents):
        return all(sum(x * y for x, y in zip(exponents, g)) % h == 0 for g in group)

    pure = [tuple(a if i == j else 0 for j in range(5))
            for i, a in enumerate((h, *powers))]
    mixed = (1,) * 5
    terms = [*pure[1:], mixed]
    invariant_h = [a for a in monomials(weights, h) if invariant(a)]
    expected = {*pure, mixed}
    if h == 8:
        expected.add((2, 0, 2, 2, 2))
    assert set(invariant_h) == expected
    columns = []
    blocks = []
    for i, w in enumerate(weights[1:], 1):
        negative = tuple(-int(i == j) for j in range(5))
        source = [a for a in monomials(weights, w) if invariant(add(a, negative))]
        target = [b for b in monomials(weights, h - w)
                  if invariant(tuple(b[j] - negative[j] for j in range(5)))]
        blocks.append((len(source), len(target)))
        columns.extend(add(a, b) for a in source for b in target)
    assert set(columns) == set(invariant_h) - {pure[0]}

    # Eliminate x_1^a_1 by the hypersurface equation.
    basis = [a for a in invariant_h if a != pure[1]]
    t = symbols("t")

    def vector(a):
        if a == pure[1]:
            return Matrix([-t if b == pure[0] else -int(b in terms) for b in basis])
        return Matrix([int(b == a) for b in basis])

    matrix = Matrix.hstack(*(vector(a) for a in columns))
    assert matrix.shape == dimensions
    rows, cols = dimensions
    minors = [matrix[:, J].det() for J in combinations(range(cols), rows)]
    assert set(minors) <= {0, t, -t} and any(m != 0 for m in minors)
    special = matrix.subs(t, 0)
    assert special.rank() == rows - 1
    relation = zeros(cols, 1)
    for a in terms:
        relation[columns.index(a)] += 1
    assert special * relation == zeros(rows, 1)
    assert matrix * relation == -t * vector(pure[0])
    functional = vector(pure[0]).T
    assert functional * special == zeros(1, cols)
    assert (functional * matrix.diff(t) * relation)[0] == -1
    print(f"h={h}, |G|={len(group)}, mu={milnor}, blocks={blocks}, shape={matrix.shape}, "
          f"nonzero minors={sum(m != 0 for m in minors)}/{len(minors)}, "
          f"rank at t=0={rows-1}, Fitt_0=(t), first derivative=-1")


if __name__ == "__main__":
    check(5, (5, 5, 5, 5), 125, 256, (5, 8))
    check(8, (2, 8, 8, 8), 128, 343, (6, 13))
