#!/usr/bin/env python3
"""Self-contained exact v4 checks for the sextic double-polarization mirror.

These checks verify finite groups, integer lattices, torus equations, Chern
numbers, and monodromy arithmetic.  They do NOT establish equivariant HMS,
proper central-fibre equivalence, or a common ambient Fourier--Mukai kernel.
"""
from fractions import Fraction as F
from itertools import product, combinations
from math import factorial, gcd
from functools import reduce


def determinant(rows):
    a = [[F(x) for x in row] for row in rows]
    answer = F(1)
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return F(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            answer = -answer
        p = a[j][j]
        answer *= p
        for k in range(j, len(a)):
            a[j][k] /= p
        for i in range(j + 1, len(a)):
            p = a[i][j]
            for k in range(j, len(a)):
                a[i][k] -= p * a[j][k]
    return answer


def matmul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def transpose(a):
    return [list(row) for row in zip(*a)]


def power(a, n):
    result = [[int(i == j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(n):
        result = matmul(result, a)
    return result


def group_checks():
    group = list(product(range(6), repeat=4))
    involution = (3, 3, 3, 3)
    annihilator = {k for k in group
                   if sum(a*b for a, b in zip(k, involution)) % 6 == 0}
    assert len(group) == 1296
    assert annihilator == {k for k in group if sum(k) % 2 == 0}
    assert len(annihilator) == 648
    assert all((j,)*4 in annihilator for j in range(6))
    dual_back = {k for k in group
                 if all(sum(a*b for a, b in zip(k, h)) % 6 == 0
                        for h in annihilator)}
    assert dual_back == {(0, 0, 0, 0), involution}

    # SL of the full Fermat polynomial u^3 + sum(x_i^6):
    sl = {(r0, *k) for r0 in range(3) for k in group
          if (2*r0 + sum(k)) % 6 == 0}
    sl_from_dual = {((-sum(k)//2) % 3, *k) for k in annihilator}
    assert sl == sl_from_dual and len(sl) == 648

    # Normalize the weight-one coordinate x4, exactly dividing by J of order 6.
    def normalize_sl(g):
        j = g[-1]
        return ((g[0]-j) % 3, *((x-j) % 6 for x in g[1:]))

    gp = {normalize_sl(g) for g in sl}
    old_group = {(r0, k1, k2, k3, 0)
                 for r0 in range(3) for k1, k2, k3 in product(range(6), repeat=3)
                 if (2*r0 + k1+k2+k3) % 6 == 0}
    assert gp == old_group and len(gp) == 108
    gamma_components = {tuple((x-k[-1]) % 6 for x in k) for k in group}
    gamma_plus_components = {tuple((x-k[-1]) % 6 for x in k)
                            for k in annihilator}
    assert len(gamma_components) == 216
    assert len(gamma_plus_components) == 108
    print("Finite groups: |K|=1296, |K+|=648, |GP|=108; dual-back=scalar mu_2.")


def lattice_and_equation_checks():
    degree = (3, 6, 6, 6, 6)
    b = [tuple((degree[i] if i == j else 0)-1 for j in range(5))
         for i in range(5)]
    weights = (2, 1, 1, 1, 1)
    assert all(sum(weights[j]*v[j] for j in range(5)) == 0 for v in b)
    assert all(sum(weights[i]*b[i][j] for i in range(5)) == 0 for j in range(5))
    # Coordinates in the ambient character basis e_i-w_i*e_4 are v[:4].
    assert abs(determinant([v[:4] for v in b[:4]])) == 108
    assert abs(determinant([v[:4] for v in b[1:]])) == 216
    # In the basis b0,b1,b2,b3, b4 has these exact integer coordinates.
    b_abstract = [(1, 0, 0, 0), (0, 1, 0, 0),
                  (0, 0, 1, 0), (0, 0, 0, 1), (-2, -1, -1, -1)]
    assert abs(determinant(b_abstract[1:])) == 2
    nu = (1, 0, 0, 0, -2)
    assert sum(w*n for w, n in zip(weights, nu)) == 0

    # An upstairs lift would use cube roots; on the quotient it is INTEGRAL.
    upstairs_nu = (F(1), F(1, 3), F(1, 3), F(1, 3), F(0))
    assert tuple(sum(x*y for x, y in zip(v, upstairs_nu)) for v in b) == nu

    zero = (0, 0, 0, 0, 0)
    old = {zero: 1}
    new = {zero: 1}
    for i, v in enumerate(b_abstract):
        old[v + (2 if i == 4 else 0,)] = 1
        new[v + (1 if i == 0 else 0,)] = 1
    # In this basis nu(m)=m[0].  The shear has determinant 1 over Z.
    shear = [[int(i == j) for j in range(5)] for i in range(5)]
    shear[4][0] = 1
    assert determinant(shear) == 1
    transformed = {v[:4] + (v[4]+v[0],): c for v, c in old.items()}
    assert transformed == new
    inverse = {v[:4] + (v[4]-v[0],): c for v, c in new.items()}
    assert inverse == old
    # The relation among the five Fermat monomials gives q=s^2.
    new_pure = [v + (1 if i == 0 else 0,) for i, v in enumerate(b_abstract)]
    relation = tuple(sum(w*v[j] for w, v in zip(weights, new_pure))
                     for j in range(5))
    assert relation == (0, 0, 0, 0, 2)
    print("Lattices: ambient indices 108 and 216; dual enlargement index 2.")
    print("Torus equation: root-free unimodular shear takes old(t=s^2) to new(s).")


def topology_and_chern_checks():
    weights = (2, 1, 1, 1, 1)
    h = 6
    h3 = F(h, reduce(lambda a, b: a*b, weights, 1))
    e2 = sum(reduce(lambda a, b: a*b, c, 1) for c in combinations(weights, 2))
    e3 = sum(reduce(lambda a, b: a*b, c, 1) for c in combinations(weights, 3))
    c2h = e2*h3
    euler_x = (e3-h*e2)*h3
    d3, c2d = 8*h3, 2*c2h
    euler_d = d3+c2d
    assert (h3, c2h, euler_x, d3, c2d, euler_d) == (3, 42, -204, 24, 84, 108)
    milnor = 5**4
    euler_f = 1-milnor
    assert euler_f % 2 == 0
    assert euler_f//2 == euler_x-euler_d == -312
    signs = [(-1)**sum(k) for k in product(range(5), repeat=4)]
    plus, minus = signs.count(1), signs.count(-1)
    assert (plus, minus, sum(signs)) == (313, 312, 1)
    constant = F(h**h, reduce(lambda a, b: a*b,
                             (w**w for w in weights), 1))
    assert constant == 11664 == 108**2
    coeff = [factorial(6*n)//(factorial(2*n)*factorial(n)**4) for n in range(4)]
    assert coeff[:3] == [1, 360, 1247400]
    print("A-side: D2^3=24, c2.D2=84, Euler(D2)=108, Euler(U2)=-312.")
    print("Milnor involution: H^3 eigenspace dimensions +313 / -312.")
    print(f"Modulus: z=11664*s^2; period coefficients at s^(2n): {coeff}.")


def monodromy_checks():
    old = [[1, 0, 0, 0], [1, 1, 0, 0], [0, 3, 1, 0], [0, 0, 1, 1]]
    q = [[0, -4, -1, -1], [4, 0, 1, 0], [1, -1, 0, 0], [1, 0, 0, 0]]
    new = power(old, 2)
    assert new == [[1, 0, 0, 0], [2, 1, 0, 0], [3, 6, 1, 0], [0, 3, 2, 1]]
    assert determinant(q) == 1
    assert matmul(matmul(transpose(new), q), new) == q
    a = [[new[i][j]-int(i == j) for j in range(4)] for i in range(4)]
    cube = power(a, 3)
    assert cube == [[0, 0, 0, 0], [0, 0, 0, 0],
                    [0, 0, 0, 0], [24, 0, 0, 0]]
    assert not any(x for row in power(a, 4) for x in row)
    assert reduce(gcd, (abs(x) for row in cube for x in row), 0) == 24
    assert tuple(a[i+1][i] for i in range(3)) == (2, 6, 2)
    # The graded divisibility must not be confused with gcd of all of T-I.
    assert reduce(gcd, (abs(x) for row in a for x in row), 0) == 1
    print("Integer monodromy: T_new=T_old^2, kappa=24, graded divisibilities=(2,6,2).")


def main():
    group_checks()
    lattice_and_equation_checks()
    topology_and_chern_checks()
    monodromy_checks()
    print("PASS.  No equivariant HMS or central-fibre equivalence is inferred by this script.")


if __name__ == "__main__":
    main()
