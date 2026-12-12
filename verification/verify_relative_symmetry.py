#!/usr/bin/env python3
"""Exact finite checks for symmetry and unmarked PBW algebra types.

2026-12-12. Uses the existing Cox PBW implementation, then independently
constructs every arrow path and its radical filtration. This checks no
Floer representation, no brane action, and no holomorphic polygon count.
"""
from collections import defaultdict
import sympy as sp
from verify_relative_floer_comparison import (
    E, U, V, Y, Z, ZERO, basis, monomial_star,
)


def right_multiply(poly, monomial, ca, cb):
    result = defaultdict(lambda: 0)
    for fm, fc in poly.items():
        for (om, a, b), oc in monomial_star(fm, monomial).items():
            result[om] += fc * oc * ca**a * cb**b
    return {m: c for m, c in result.items() if c}


def arrow_paths(ca, cb):
    edges = defaultdict(list)
    for i in (0, 2, 4):
        for m in (U, V):
            edges[i].append((i + 1, m))
    for i in (1, 3):
        edges[i].append((i + 1, E))
    for i in (0, 1, 2, 3):
        for m in (Y, Z):
            edges[i].append((i + 2, m))
    paths = []
    for i in range(6):
        frontier = [(i, 0, {ZERO: 1})]
        while frontier:
            j, length, polynomial = frontier.pop()
            if length:
                paths.append((i, j, length, polynomial))
            for k, m in edges[j]:
                frontier.append((k, length + 1,
                                 right_multiply(polynomial, m, ca, cb)))
    return paths


def radical_dimensions(ca, cb):
    paths = arrow_paths(ca, cb)
    dimensions, blocks = [], []
    for power in range(1, 7):
        ranks = {}
        for i in range(6):
            for j in range(i + 1, 6):
                monomials = basis(i, j)
                columns = [sp.Matrix([p.get(m, 0) for m in monomials])
                           for a, b, length, p in paths
                           if a == i and b == j and length >= power]
                ranks[i, j] = (sp.Matrix.hstack(*columns).rank()
                               if columns else 0)
        dimensions.append(sum(ranks.values()))
        blocks.append(ranks)
    return tuple(dimensions), blocks



def check_adapted_embedding():
    a, b, c, t, s, r = sp.symbols('a b c t s r')
    recovered_c = 1 + r*c - (s-a-b)*(r-1)
    residual = sp.expand((recovered_c-c).subs(s, a+b+c+t))
    assert sp.expand(residual + t*(r-1)-1) == 0
    assert sp.expand((s-a-b-recovered_c-t).subs(s,a+b+c+t)
                     -(t*(r-1)-1)) == 0

    product = a*b*c
    potential = a+b+c+1/(product-1)
    embedding = sp.Matrix([a,b,potential,product,product*a,product*b,product*c])
    # Change local coordinates from (a,b,c) to (a,b,s=W).
    implicit = sp.Matrix([[1,0,0],[0,1,0],
                          [-sp.diff(potential,a)/sp.diff(potential,c),
                           -sp.diff(potential,b)/sp.diff(potential,c),
                           1/sp.diff(potential,c)]])
    jacobian = embedding.jacobian([a,b,c])
    for normal in (a,b):
        point = embedding.subs(normal,0)
        adapted = (jacobian.subs(normal,0) * implicit.subs(normal,0)).applyfunc(sp.simplify)
        gram = (sp.conjugate(adapted).T*adapted).applyfunc(sp.simplify)
        assert all(gram[i,j] == 0 for i in range(3) for j in range(3) if i!=j)
        assert gram[2,2] == 1
        normal_index = 0 if normal==a else 1
        assert sp.simplify((sp.conjugate(point).T*adapted[:,normal_index])[0]) == 0
    print('PASS: adapted closed-embedding inverses and the two divisor metric blocks')


def check_a3_poles():
    u,v=sp.symbols('u v', nonzero=True)
    expected=[(3,4),(2,3),(1,2),(1,1)]
    for i, pole in enumerate(expected):
        x=u**(i+1)*v**i
        y=u**(3-i)*v**(4-i)
        w=u*v
        assert sp.simplify(x*y-w**4)==0
        r=1+w/y
        divided=r/w
        assert sp.simplify(divided-(u**-1*v**-1+u**(i-3)*v**(i-4)))==0
        entries=[sp.Integer(1),1/w,r,divided]
        minimum=[]
        for variable in (u,v):
            powers=[term.as_powers_dict().get(variable,0)
                    for entry in entries for term in sp.Add.make_args(sp.expand(entry))]
            minimum.append(max(0,-min(powers)))
        assert tuple(minimum)==pole
        multiplier=u**pole[0]*v**pole[1]
        normalized=sp.expand(multiplier*divided)
        baseline=sp.expand(multiplier/w)
        for entry in entries:
            assert sp.expand(multiplier*entry).is_polynomial(u,v)
        # Two norm summands cannot vanish together: the normalized a/b term
        # and r a/r b term have these coefficients, up to nonzero chart units.
        if i<3:
            assert sp.expand(normalized-baseline)==1
        else:
            assert baseline==1
    print('PASS: all four A3 pole pairs and explicit no-common-zero certificates')


def check_adapted_fan():
    rays=[sp.Matrix(x) for x in [(1,0,0),(0,1,0),(0,0,1),(-1,-1,0),(-1,-1,-1)]]
    q=sp.Matrix([[2,0,-1],[0,2,-1],[-1,-1,3]])
    assert [q[:i,:i].det() for i in (1,2,3)]==[2,4,8]
    gram=sp.Matrix(5,5,lambda i,j:(rays[i].T*q*rays[j])[0])
    assert gram==sp.Matrix([[2,0,-1,-2,-1],[0,2,-1,-2,-1],[-1,-1,3,2,-1],
                           [-2,-2,2,4,2],[-1,-1,-1,2,3]])
    cones={(0,1,2),(0,1,4),(0,2,3),(0,3,4),(1,2,3),(1,3,4)}
    permutations=[(0,1,2,3,4),(1,0,2,3,4),(0,1,4,3,2),(1,0,4,3,2)]
    for p in permutations:
        assert {(tuple(sorted(p[i] for i in cone))) for cone in cones}==cones
        assert all(gram[p[i],p[j]]==gram[i,j] for i in range(5) for j in range(5))
    r=sp.Rational
    representatives=[((0,1,2),3,(0,0,1),(1,1,1)),
                     ((0,1,2),4,(r(1,3),r(1,3),r(1,3)),(r(4,3),)*3),
                     ((0,2,3),1,(r(5,7),r(2,7),0),(r(8,7),)*3),
                     ((0,2,3),4,(r(3,10),0,r(7,10)),(r(1,5),r(21,10),r(1,5)))]
    certificates={}
    for cone,alpha,coefficients,expected in representatives:
        beta=sum((coefficient*rays[j] for j,coefficient in zip(cone,coefficients)),sp.zeros(3,1))
        differences=tuple(((beta-rays[alpha]).T*q*rays[j])[0] for j in cone)
        assert differences==expected
        assert sum(coefficients)==1 and all(c>=0 for c in coefficients)
        for p in permutations:
            new_cone=tuple(sorted(p[j] for j in cone))
            weights={p[j]:coefficient for j,coefficient in zip(cone,coefficients)}
            new_alpha=p[alpha]
            new_beta=sum((weights[j]*rays[j] for j in new_cone),sp.zeros(3,1))
            positive=tuple(((new_beta-rays[new_alpha]).T*q*rays[j])[0] for j in new_cone)
            assert all(value>0 for value in positive)
            certificates[new_cone,new_alpha]=positive
    all_cases={(cone,alpha) for cone in cones for alpha in range(5) if alpha not in cone}
    assert set(certificates)==all_cases and len(certificates)==12
    print('PASS: positive Q, four exact fan certificates, and all twelve cases by symmetry')


def main():
    ca, cb = sp.symbols('ca cb')
    # Columns e*u, e*v, y, z in the ordered basis eu,ev,y,z.
    matrix = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0],
                        [0, ca, 1, 0], [0, cb, 0, 1]])
    assert matrix.det() == 1
    # u*Hom(1,3) consists of four distinct Cox basis monomials.
    source = basis(1, 3)
    images = [right_multiply({U: 1}, m, ca, cb) for m in source]
    target = basis(0, 3)
    assert sp.Matrix.hstack(*[sp.Matrix([p.get(m, 0) for m in target])
                              for p in images]).rank() == 4
    print('PASS: u multiplication is injective; h cannot lie in e Hom(2,3)')

    # x0=eu, x1=ev-y-z, x2=y, x3=z; cycle x1->x2->x3->x1.
    cycle = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 1],
                       [0, 0, 0, -1], [0, 0, 1, -1]])
    swap = sp.eye(4)
    swap[2, 2] = swap[3, 3] = 0
    swap[2, 3] = swap[3, 2] = 1
    assert cycle**3 == swap**2 == sp.eye(4)
    assert swap * cycle * swap == cycle**2
    assert sp.trace(cycle) == 1
    quotient = cycle[2:, 2:]
    t = sp.Symbol('t')
    assert quotient.charpoly(t).as_expr() == t*t + t + 1
    assert (quotient - sp.eye(2)).det() == 3
    print('PASS: the geometric Cox S3 action has the required four traces')

    zero, zb = radical_dimensions(0, 0)
    nonzero, nb = radical_dimensions(1, 0)
    mixed, _ = radical_dimensions(2, -3)
    assert zero == (78, 62, 38, 16, 4, 0)
    assert nonzero == mixed == (78, 62, 40, 20, 7, 0)
    pairs = [(0, 3), (0, 4), (0, 5), (1, 4), (1, 5), (2, 5)]
    assert [zb[2][p] for p in pairs] == [3, 7, 16, 2, 7, 3]
    assert [nb[2][p] for p in pairs] == [4, 7, 16, 2, 7, 4]
    print('PASS: J^3 dimensions are 38 (zero) and 40 (nonzero)')
    print('PASS: all radical powers:', zero, nonzero)
    paths = arrow_paths(1, 0)
    for first in (0, 2):
        last = first + 3
        monomials = basis(first, last)
        columns = [sp.Matrix([p.get(m, 0) for m in monomials])
                   for i,j,length,p in paths
                   if (i,j)==(first,last) and length>=3]
        radical_cube = sp.Matrix.hstack(*columns)
        products = []
        for x in (U,V):
            for t_ in (Y,Z):
                p = right_multiply({x:1},t_,1,0)
                products.append(sp.Matrix([p.get(m,0) for m in monomials]))
        assert radical_cube.rank()==4
        assert radical_cube.row_join(products[0]).rank()==4
        assert sp.Matrix.hstack(radical_cube,*products[1:]).rank()==7
    print('PASS: intrinsic radical-product kernel is the rank-one line u tensor y')
    t, s, tau = sp.symbols('t s tau')
    polynomial = 3*t**4 - s*t**3 - 3*t + s + tau
    branch = (s**6 + 2*tau*s**5 + tau**2*s**4 - 54*s**3
              - 378*tau*s**2 - 576*tau**2*s + 729 - 256*tau**3)
    assert sp.expand(sp.discriminant(polynomial, t) + 27*branch) == 0
    expected = (-4096*tau**3*(4*tau-27)**2*(16*tau**3-729)**3
                *(16*tau**2+108*tau+729)**2)
    assert sp.expand(sp.discriminant(branch, s) - expected) == 0
    zero_cycles = sp.Matrix([[1,1,1,1,1,1], [-1,-1,0,0,0,0],
                             [0,0,-1,-1,0,0], [0,0,0,0,-1,-1]])
    gram = zero_cycles.T * zero_cycles
    assert gram == sp.Matrix(6,6,lambda i,j: 2 if i//2==j//2 else 1)
    assert zero_cycles.rank() == 3
    for d,n,wanted in [(2,2,2),(1,1,1),(4,1,1)]:
        candidates = [v for v in range(-n,n+1,2) if (v-d)%3==0]
        assert candidates == [wanted]
    print('PASS: degree-four fixed-cover discriminants and doubled-star H0 Gram')
    print('PASS: order-three real trace congruence determines 2,1,1')
    check_adapted_embedding()
    check_a3_poles()
    check_adapted_fan()
    print('PASS: finite algebra/covering/metric checks; actual toric Floer comparison remains open')


if __name__ == '__main__':
    main()
