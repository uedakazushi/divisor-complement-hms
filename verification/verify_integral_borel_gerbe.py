#!/usr/bin/env python3
"""Exact Smith-form certificate for integral weighted Borel cohomology.

This checks the arithmetic of the multiplication-by-(h-ju) presentation.
It does NOT establish a Floer-Borel comparison or HMS.
"""
from __future__ import annotations
import json
from itertools import product
from math import gcd
from pathlib import Path
from random import Random
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


def elementary(s):
    mat = smith_normal_form(Matrix(s), domain=ZZ)
    return sorted(int(abs(mat[i,i])) for i in range(min(mat.rows, mat.cols)) if abs(mat[i,i]) > 1)


def predicted(b, m, D, j):
    g = gcd(m, j)
    v = gcd(D, j // g)
    assert j**3 % (g*g*v) == 0
    return {
        "H2": [g] if g>1 else [],
        "H4": sorted(x for x in [j]*(b-2) + [g,g,j*v] if x>1),
        "H6_and_above": sorted(x for x in [j]*(b-2) + [g,g,j*v,j**3//(g*g*v)] if x>1),
    }


def reduced_forms(m, D, j, t):
    M4=Matrix([[m,0,0],[-j,0,m*D],[0,-j,m*t],[0,0,-j]])
    M6=Matrix([[-j,m,0,0],[0,-j,0,m*D],[0,0,-j,m*t],[0,0,0,-j]])
    return sorted(elementary(M4)), sorted(elementary(M6))


def direct_lattice(B, h0, m, j):
    B=Matrix(B);h0=Matrix(h0);b=B.rows
    assert B.cols==b and abs(int(B.det()))==1
    D=int((h0.T*B*h0)[0]); assert D>0
    h=m*h0;p=B*h
    # degree-2: L (+ u) modulo h - j u, so its torsion is gcd(m,j)
    M2=Matrix.zeros(b+1,1)
    for i in range(b):M2[i,0]=h[i]
    M2[b,0]=-j
    M4=Matrix.zeros(b+2,b+1)
    for i in range(b):
        M4[0,i]=p[i];M4[i+1,i]=-j;M4[i+1,b]=h[i]
    M4[b+1,b]=-j
    M6=Matrix.zeros(b+2,b+2)
    M6[0,0]=-j
    for i in range(b):
        M6[0,i+1]=p[i];M6[i+1,i+1]=-j;M6[i+1,b+1]=h[i]
    M6[b+1,b+1]=-j
    return D,{"H2":elementary(M2),"H4":elementary(M4),"H6_and_above":elementary(M6)}

n_reduced=0
for m,D,t,j in product(range(1,9),range(1,13),range(0,9),range(1,17)):
    if gcd(D,t)!=1: continue
    got4,got6=reduced_forms(m,D,j,t)
    exp=predicted(2,m,D,j)
    assert got4==exp["H4"],(m,D,t,j,got4,exp["H4"])
    assert got6==exp["H6_and_above"],(m,D,t,j,got6,exp["H6_and_above"])
    n_reduced+=1

# Independently construct unimodular matrices with a primitive vector.
rng=Random(20261021)
n_unimodular=0
for b in (2,3,4,5):
    for rep in range(12):
        # A product of elementary unimodular row additions yields unimodular A.
        A=Matrix.eye(b)
        for _ in range(3*b):
            i=rng.randrange(b);q=rng.randrange(b-1)
            k=q if q<i else q+1
            c=rng.choice([-2,-1,1,2])
            for col in range(b): A[i,col]+=c*A[k,col]
        S=Matrix.diag(*([1]*(b-1)+[-1]))
        B=A.T*S*A
        # Generate primitive h0 in a controlled coordinate system with positive norm.
        h0=Matrix(A.inv())*Matrix([rng.randrange(1,5)]+[0]*(b-1))
        # Force primitive by first coordinate 1 in standard initial vector.
        h0=Matrix(A.inv())*Matrix([1]+[rng.randrange(-2,3) for _ in range(b-1)])
        D=int((h0.T*B*h0)[0])
        if D<=0:continue
        for m,j in product((1,2,3,6), (1,2,3,5,11)):
            d,got=direct_lattice(B,h0,m,j)
            assert d==D
            exp=predicted(b,m,D,j)
            assert got==exp,(b,m,D,j,got,exp)
            n_unimodular+=1

assert n_reduced>3000 and n_unimodular>100

# Main polarized examples, no fabrication of gigantic matrices.
examples=[]
for d in (270,198):
    for j in (1,2,3,5,11,25):
        examples.append({"d":d,"j":j,"b":448,"torsion":predicted(448,1,d,j)})

def short_group(factors):
    from collections import Counter
    return dict(sorted(Counter(factors).items()))

result={
 "proposition":"H*(ES1 x_{S1} S(L),Z)=H*(E,Z)[u]/(h-j u)",
 "assumptions":"H1(E,Z)=0, b2(E)>=2, h=m h0 primitive h0, D=h0^2>0",
 "n_reduced_smith_tests":n_reduced,
 "n_unimodular_direct_tests":n_unimodular,
 "examples":[{"d":x["d"],"j":x["j"],"H4_torsion_factor_counts":short_group(x["torsion"]["H4"]),"H6_torsion_factor_counts":short_group(x["torsion"]["H6_and_above"])} for x in examples],
 "limitations":"Purely algebraic/topological; no equivariant Floer comparison is claimed."
}
path=Path(__file__).with_name('integral_borel_gerbe_exact.json')
path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(f'PASS: {n_reduced} reduced Smith tests; {n_unimodular} independent unimodular lattice tests')
print('Certificates:',path)
for x in examples:
    if x["j"] in (5,11):
        print(f'd={x["d"]} j={x["j"]}: H4 torsion {short_group(x["torsion"]["H4"])}')
