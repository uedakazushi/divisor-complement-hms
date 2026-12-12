#!/usr/bin/env python3
"""Exact all-parameter checks for the CY4 polarization collision.

The Hilbert polynomial is computed twice, once from the ambient hypersurface
sequence and once from Chern classes. This verifies polynomial identities,
not just a finite list of values. It does not prove Floer comparison theorems.
"""
import json
from pathlib import Path
import sympy as s
from sympy.matrices.normalforms import smith_normal_form
from itertools import combinations

A, B, C, a, b, c, k, m, z = s.symbols('A B C a b c k m z')

def reduce_chow(expr):
    return s.Add(*(v*A**i*B**j*C**h
                   for (i, j, h), v in s.Poly(s.expand(expr), A, B, C).terms()
                   if i < 2 and j < 2 and h < 4))

F = 2*A + 2*B + 4*C
total_chern = reduce_chow((1+A)**2 * (1+B)**2 * (1+C)**4
                          * sum((-F)**i for i in range(6)))
chern = {d: s.Add(*(v*A**i*B**j*C**h
                    for (i, j, h), v in s.Poly(total_chern, A, B, C).terms()
                    if i+j+h == d)) for d in range(5)}

def integrate_x(expr):
    return s.Poly(reduce_chow(expr*F), A, B, C).coeff_monomial(A*B*C**3)

H = a*A+b*B+c*C
volume = s.expand(integrate_x(H**4))
c2h2 = s.expand(integrate_x(chern[2]*H**2))
c3h = s.expand(integrate_x(chern[3]*H))
euler_x = integrate_x(chern[4])
euler_d = s.expand(c3h-c2h2-volume)
assert chern[1] == 0
assert euler_x == 1824
assert s.expand(euler_d.subs(c, 1) - (422-6*(4*a+11)*(4*b+11))) == 0

def binom3(x):
    return x*(x-1)*(x-2)/6

ambient_hilbert = s.expand((m*a+1)*(m*b+1)*binom3(m*c+3)
                           -(m*a-1)*(m*b-1)*binom3(m*c-1))
rr_hilbert = s.expand(volume*m**4/24+c2h2*m**2/24+2)
assert s.expand(ambient_hilbert-rr_hilbert) == 0

pair_l = {a:1, b:7*k-1, c:1}
pair_m = {a:3*k-2, b:6, c:1}
expected_l = (392*k-48, 952*k, -1176*k-256)
expected_m = (888*k-544, 1128*k-176, -504*k-928)
for sub, expected in [(pair_l, expected_l), (pair_m, expected_m)]:
    for poly, claimed in zip((volume, c2h2, c3h), expected):
        assert s.expand(poly.subs(sub)-claimed) == 0
    assert s.expand(euler_d.subs(sub)-(-2520*k-208)) == 0

hp_l = s.expand(ambient_hilbert.subs(pair_l))
hp_m = s.expand(ambient_hilbert.subs(pair_m))
assert s.expand(hp_m-hp_l-(62*m**4+22*m**2)*(k-1)/3) == 0
assert s.expand(hp_l.subs(m,1)-56*k) == 0
assert s.expand(hp_m.subs(m,1)-(84*k-28)) == 0

# Independent numerical topological checks from Lefschetz and Euler additivity.
bd = 2520*k+216
betti_x = [1, 0, 3, 0, 1816, 0, 3, 0, 1]
betti_d = [1, 0, 3, bd, 3, 0, 1]
assert sum((-1)**i*x for i,x in enumerate(betti_x)) == euler_x
assert s.expand(sum((-1)**i*x for i,x in enumerate(betti_d)) + 2520*k+208) == 0
pu = 1+2*z**2+(1813+bd)*z**4
ps = 1+2*z**2+bd*z**3+bd*z**4+2*z**5+z**7
assert s.expand(pu.subs(z,-1)-(euler_x+2520*k+208)) == 0
series = s.series(pu+z**2/(1-z**2)*ps,z,0,21).removeO().expand()
sj = [series.coeff(z,i) for i in range(21)]
assert sj[:4] == betti_x[:4]
assert s.expand(sj[5]-bd) == 0
assert s.expand(sj[4]-sj[5]+sj[3]-1816) == 0
assert all(s.expand(sj[i]-(bd+3)) == 0 for i in range(8,21))

# Integral Euler map on the boundary: compute its pairing in the ambient ring.
basis = (A, B, C)
euler_matrix = s.Matrix(3, 3, lambda i,j: integrate_x(H.subs(c,1)**2*basis[i]*basis[j]))
claimed_matrix = s.Matrix([[0,4,8*b+2],[4,0,8*a+2],[8*b+2,8*a+2,8*a*b+4*a+4*b]])
assert euler_matrix == claimed_matrix
N = 12*a*b+2*a+2*b+1
assert s.expand(euler_matrix.det()-32*N) == 0
assert s.expand(32*N-8*(volume.subs(c,1)+4)) == 0
assert s.expand(c2h2.subs(c,1)-(11*volume.subs(c,1)-10*euler_d.subs(c,1)-1552)/31) == 0
# All 2x2 minors are divisible by 4 as integer polynomials. The minors -16
# and -(8b+2)^2 give gcd 4 for every integer b. Entries 4 and 8b+2 give gcd 2.
minors = [euler_matrix.extract(I,J).det() for I in combinations(range(3),2)
          for J in combinations(range(3),2)]
assert all(all(v.q == 1 for v in s.Poly(q/4,a,b).coeffs()) for q in minors)
assert any(s.expand(q+16)==0 for q in minors)
assert any(s.expand(q+(8*b+2)**2)==0 for q in minors)
assert s.expand(N.subs(pair_l)-(98*k-11)) == 0
assert s.expand(N.subs(pair_m)-(222*k-135)) == 0
# Independent small numerical Smith computations corroborate the general gcd proof.
smith_examples=[]
for av,bv in [(1,13),(4,6),(1,1),(2,3),(3,4)]:
    q=euler_matrix.subs({a:av,b:bv})
    form=smith_normal_form(q,domain=s.ZZ)
    diagonal=[abs(int(form[i,i])) for i in range(3)]
    assert diagonal == [2,2,8*(12*av*bv+2*av+2*bv+1)]
    smith_examples.append({'a':av,'b':bv,'smith':diagonal})
# The low-degree cup quotient has basis AB: coefficients of HA,HB,HC and AB
# in the ambient degree-four basis give rank 4, hence AB is not killed.
degree_four=(A*B,A*C,B*C,C**2)
columns=[s.Matrix([s.Poly(s.expand(p),A,B,C).coeff_monomial(t) for t in degree_four])
         for p in [reduce_chow(H.subs(c,1)*x) for x in basis]+[A*B]]
assert s.Matrix.hstack(*columns).det() in (1,-1)
assert s.expand((hp_m-hp_l).subs(m,1)-28*(k-1)) == 0

report = {
    'status':'PASS',
    'parameters':'all integers k>=2; all m as a polynomial identity',
    'ambient':'(2,2,4) hypersurface in P1 x P1 x P3',
    'euler_x':int(euler_x),
    'polarizations':['(1,7k-1,1)','(3k-2,6,1)'],
    'boundary_euler':str(-2520*k-208),
    'hilbert_difference':str(s.factor(hp_m-hp_l)),
    'cohomology_checks':'Lefschetz Betti, Gysin series, reconstruction through degree 5',
    'integral_euler_matrix':str(euler_matrix),
    'integral_sh6_smith':'[2, 2, 8*(12*a*b+2*a+2*b+1)] for all a,b>=1',
    'smith_examples':smith_examples,
    'additional_checks':'Low-degree cup quotient and Hodge-number difference',
    'scope':'Exact intersection/Hilbert polynomial checks; no Floer or HMS proof by computation.'
}
Path('cy4_collision_exact.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
