#!/usr/bin/env python3
"""Exact CY4 positive (a,b,c) reconstruction checks; standalone verification.

The symbolic identities establish the formulas.  The bounded integer sweep
checks their implementation, not the all-parameter gcd proof in the TeX text.
"""
from itertools import combinations
from math import gcd, isqrt
from functools import reduce
import sympy as sp

A, B, C, a, b, c, m = sp.symbols("A B C a b c m")
F = 2*A + 2*B + 4*C
H = a*A + b*B + c*C


def integral(poly):
    return sp.Poly(sp.expand(poly*F), A, B, C).coeff_monomial(A*B*C**3)


Q = sp.Matrix([[integral(H**2*x*y) for y in (A, B, C)] for x in (A, B, C)])
Q_formula = sp.Matrix([
    [0, 4*c*c, 2*c*(4*b+c)],
    [4*c*c, 0, 2*c*(4*a+c)],
    [2*c*(4*b+c), 2*c*(4*a+c), 4*(2*a*b+c*(a+b))],
])
assert (Q-Q_formula).applyfunc(sp.expand) == sp.zeros(3)
N = 12*a*b + 2*c*(a+b) + c*c
assert sp.expand(Q.det() - 32*c**4*N) == 0
assert (Q.subs({a:m*a,b:m*b,c:m*c}, simultaneous=True)-m*m*Q).applyfunc(sp.expand) == sp.zeros(3)
d = integral(H**4)
assert sp.expand(d - (48*a*b*c*c + 8*(a+b)*c**3)) == 0
assert sp.expand(Q.det() - 8*c*c*(d+4*c**4)) == 0
z = 48*a*b + 88*(a+b)*c + 48*c*c
e = -168*(a+b) - 256*c - z - d
z_recovered = (21*d - 10*c**3*(d+e) - 1552*c**4)/(c*c*(10*c+21))
assert sp.factor(z_recovered-z) == 0
s_recovered = -(e + d*(1+1/c**2) + 48*c*c+256*c)/(80*c+168)
assert sp.factor(s_recovered-(a+b)) == 0
hilbert_direct = ((m*a+1)*(m*b+1)*(m*c+3)*(m*c+2)*(m*c+1)
                  -(m*a-1)*(m*b-1)*(m*c-1)*(m*c-2)*(m*c-3))/6
assert sp.expand(hilbert_direct - (d*m**4+z*m*m)/24 - 2) == 0

pairs = list(combinations(range(3), 2))
minors = [sp.factor(Q.extract(I, J).det()) for I in pairs for J in pairs]
expected_minors = [
    -16*c**4, -8*c**3*(4*b+c), 8*c**3*(4*a+c),
    -8*c**3*(4*b+c), -4*c*c*(4*b+c)**2, -4*c*c*(8*a*b+c*c),
    8*c**3*(4*a+c), -4*c*c*(8*a*b+c*c), -4*c*c*(4*a+c)**2,
]
assert all(sp.expand(x-y) == 0 for x, y in zip(minors, expected_minors))


def nu2(n):
    r = 0
    while n % 2 == 0:
        n //= 2
        r += 1
    return r


def recover_c(delta2):
    v = nu2(delta2)
    odd_part = delta2 // 2**v
    q = isqrt(odd_part)
    assert q*q == odd_part
    if v == 2:
        r = 0
    elif v == 6:
        r = 1
    elif v >= 9 and v % 2:
        r = (v-5)//2
    elif v >= 10 and v % 2 == 0:
        r = (v-6)//2
    else:
        raise ValueError("Not a primitive positive CY4 polarization determinant")
    return 2**r*q


checked = 0
primitive_checked = 0
for aa in range(1, 31):
    for bb in range(1, 31):
        for cc in range(1, 31):
            divisibility = gcd(gcd(aa, bb), cc)
            aa0, bb0, cc0 = aa//divisibility, bb//divisibility, cc//divisibility
            qvals = [0,4*cc*cc,2*cc*(4*bb+cc),4*cc*cc,0,
                     2*cc*(4*aa+cc),2*cc*(4*bb+cc),
                     2*cc*(4*aa+cc),4*(2*aa*bb+cc*(aa+bb))]
            g1 = reduce(gcd, qvals)
            minor_values = [
                -16*cc**4, -8*cc**3*(4*bb+cc), 8*cc**3*(4*aa+cc),
                -8*cc**3*(4*bb+cc), -4*cc*cc*(4*bb+cc)**2,
                -4*cc*cc*(8*aa*bb+cc*cc), 8*cc**3*(4*aa+cc),
                -4*cc*cc*(8*aa*bb+cc*cc), -4*cc*cc*(4*aa+cc)**2,
            ]
            g2 = reduce(gcd, minor_values)
            multiplier = (4 if cc0 % 2 else 16 if cc0 % 4 else
                          32 if aa0*bb0 % 2 else 64)
            assert g2 == divisibility**4*multiplier*cc0*cc0
            determinant = 32*cc**4*(12*aa*bb+2*cc*(aa+bb)+cc*cc)
            smith = [g1, g2//g1, determinant//g2]
            assert smith[1] % smith[0] == smith[2] % smith[1] == 0
            full_invariants = ([divisibility] if divisibility > 1 else []) + smith
            assert all(y % x == 0 for x, y in zip(full_invariants, full_invariants[1:]))
            recovered_m = 1 if len(full_invariants) == 3 else full_invariants[0]
            assert recovered_m == divisibility
            primitive_smith = [v // recovered_m**2 for v in full_invariants[-3:]]
            assert all(v % recovered_m**2 == 0 for v in full_invariants[-3:])
            recovered_c = recovered_m*recover_c(primitive_smith[0]*primitive_smith[1])
            assert recovered_c == cc
            full_torsion_order = divisibility*determinant
            recovered_det = full_torsion_order//recovered_m
            recovered_d = sp.Rational(recovered_det, 8*recovered_c**2)-4*recovered_c**4
            actual_d = 48*aa*bb*cc*cc+8*(aa+bb)*cc**3
            actual_z = 48*aa*bb+88*(aa+bb)*cc+48*cc*cc
            actual_e = -168*(aa+bb)-256*cc-actual_z-actual_d
            recovered_s = -(actual_e+recovered_d*(1+sp.Rational(1,cc*cc))
                            +48*cc*cc+256*cc)/(80*cc+168)
            recovered_p = (recovered_d-8*recovered_s*cc**3)/(48*cc*cc)
            assert recovered_d == actual_d
            assert recovered_s == aa+bb
            assert recovered_p == aa*bb
            checked += 1
            primitive_checked += divisibility == 1

print({"symbolic_identities": "passed", "positive_integer_triples": checked,
       "primitive_integer_triples": primitive_checked,
       "range": "1 <= a,b,c <= 30", "reconstruction": "passed"})
