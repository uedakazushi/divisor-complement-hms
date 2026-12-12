#!/usr/bin/env python3
"""Exact linear algebra for the CY4 finite-characteristic distinction.

Symbolic identities prove the asserted matrix and generating-function formulas.
Modular row reduction is an independent finite corroboration, not a proof of
Floer degeneration, closed-open comparison, or integral Lefschetz theorems.
"""
import json
from pathlib import Path
import sympy as s

a, b, z, tau, bd, k = s.symbols('a b z tau bd k')
Q = s.Matrix([[0,4,8*b+2], [4,0,8*a+2],
              [8*b+2,8*a+2,8*a*b+4*a+4*b]])
N = 12*a*b+2*a+2*b+1
G = s.Matrix([[b,a,0], [1,0,a], [0,1,b], [0,0,1]])
assert G.extract([1,2,3], [0,1,2]).det() == 1
assert s.expand(Q.det()-32*N) == 0
assert Q.extract([0,1], [0,1]).det() == -16
assert all(all(v % 2 == 0 for v in s.Poly(x,a,b).coeffs()) for x in Q)
# The unit minor proves rank two for every odd characteristic; det decides
# whether it is three. In characteristic two every entry is zero.

pu = 1+2*z**2+(1813+bd)*z**4
psq = 1+2*z**2+bd*z**3+bd*z**4+2*z**5+z**7
psp = psq+tau*(z**3+z**4)
assert s.factor(z**2*(psp-psq)/(1-z**2)-tau*z**5/(1-z)) == 0
series_q = s.series(pu+z**2/(1-z**2)*psq,z,0,31).removeO().expand()
series_p = s.series(pu+z**2/(1-z**2)*psp,z,0,31).removeO().expand()
for j in range(31):
    assert s.expand(series_p.coeff(z,j)-series_q.coeff(z,j)) == (tau if j>=5 else 0)

def rank_mod(matrix, p):
    rows = [[int(x)%p for x in row] for row in matrix.tolist()]
    pivot = 0
    for col in range(len(rows[0])):
        candidates = [i for i in range(pivot,len(rows)) if rows[i][col]]
        if not candidates:
            continue
        pos=candidates[0]
        rows[pivot],rows[pos]=rows[pos],rows[pivot]
        inv=pow(rows[pivot][col],-1,p)
        rows[pivot]=[(x*inv)%p for x in rows[pivot]]
        for i in range(len(rows)):
            if i != pivot:
                factor=rows[i][col]
                rows[i]=[(x-factor*y)%p for x,y in zip(rows[i],rows[pivot])]
        pivot+=1
        if pivot==len(rows):
            break
    return pivot

primes=list(s.primerange(2,110))
rank_checks=0
for av in range(1,13):
    for bv in range(1,13):
        matrix=Q.subs({a:av,b:bv})
        nv=int(N.subs({a:av,b:bv}))
        for p in primes:
            expected=0 if p==2 else 2 if nv%p==0 else 3
            assert rank_mod(matrix,p)==expected
            rank_checks+=1

nl=98*k-11
nm=222*k-135
assert s.expand(N.subs({a:1,b:7*k-1})-nl)==0
assert s.expand(N.subs({a:3*k-2,b:6})-nm)==0
assert s.expand(nm-3*(74*k-45))==0
for kv in range(2,303):
    assert int(nm.subs(k,kv))%3==0
    assert (int(nl.subs(k,kv))%3==0)==(kv%3==1)

def valuation(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

delayed=[]
for e in range(1,9):
    modulus=3**e
    kv=((45+3**(e-1))*pow(74,-1,modulus))%modulus
    if kv<2:
        kv+=modulus
    nl_value=98*kv-11
    nm_value=222*kv-135
    assert valuation(nm_value,3)==e
    assert valuation(nl_value,3)==0
    assert kv%3 != 1
    delayed.append({'e':e,'k':kv,'N_L':nl_value,'N_M':nm_value})

examples=[]
for p in [2,3,5,7,37,103]:
    tau_l=3 if p==2 else int(185%p==0)
    tau_m=3 if p==2 else int(309%p==0)
    examples.append({'p':p,'HH5_L2':5256+tau_l,'HH5_M2':5256+tau_m})

report={
    'status':'PASS',
    'symbolic_checks':['primitive Gysin image: unit minor',
                       'boundary Euler matrix: determinant 32N and minor -16',
                       'characteristic two: zero matrix',
                       'all-degree characteristic jump: tau*z^5/(1-z)',
                       'characteristic three collision residues'],
    'finite_modular_rank_checks':rank_checks,
    'modular_rank_range':{'a':[1,12],'b':[1,12],'primes':primes},
    'minimal_example':examples,
    'delayed_3_bockstein_arithmetic_examples':delayed,
    'scope':'Exact algebra and arithmetic only; not a Floer or categorical proof.'
}
Path('cy4_finite_characteristic_exact.json').write_text(
    json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
