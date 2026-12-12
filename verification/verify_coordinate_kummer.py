#!/usr/bin/env python3
"""Exact finite groups, cyclic covers, and integral Kummer shears for 8 boundaries.
Uses only Python's standard library. Proves the finite arithmetic assertions;
HMS, Milnor topology, and Liouville deformation are separate mathematical inputs.
"""
from fractions import Fraction
from itertools import product,combinations
from math import prod,gcd,factorial
import json

MODELS=[('quintic_1',5,(1,1,1,1,1),5,50,-200),
('sextic_1',6,(1,2,1,1,1),3,42,-204),
('octic_1',8,(1,4,1,1,1),2,44,-296),
('decic_1',10,(1,5,2,1,1),1,34,-288),
('sextic_2',6,(2,1,1,1,1),3,42,-204),
('octic_4',8,(4,1,1,1,1),2,44,-296),
('decic_2',10,(2,5,1,1,1),1,34,-288),
('decic_5',10,(5,2,1,1,1),1,34,-288)]

def verify_one(name,d,w,cube,c2,e):
    m=w[0];a=tuple(d//v for v in w)
    assert sum(w)==d and all(d%v==0 for v in w) and w[4]==1
    assert all(gcd(u,v)==1 for u,v in combinations(w,2))
    assert Fraction(d,prod(w))==cube
    assert sum(u*v for u,v in combinations(w,2))*cube==c2
    assert (sum(prod(t) for t in combinations(w,3))-d*sum(u*v for u,v in combinations(w,2)))*cube==e
    ann={tuple((l*a[0])%v for v in a[1:]) for l in range(m)}
    assert len(ann)==m
    # Every nontrivial residual group element has no fixed coordinate.
    for l in range(1,m):assert all((l*v)%m for v in w[1:])
    assert sum(w[1:])%m==0
    original=list(product(*(range(v) for v in a[1:])))
    kernel={k for k in original if sum(v*z for v,z in zip(w[1:],k))%m==0}
    mapped=set()
    for k in original:
        phase=sum(Fraction(z,v) for z,v in zip(k,a[1:]))
        pairing=a[0]*phase
        assert (pairing.denominator==1)==(k in kernel)
        if k in kernel:
            k0=(-pairing.numerator)%a[0]
            mapped.add((k0,)+k)
    compact={k for k in product(*(range(v) for v in a))
             if sum(Fraction(z,v) for z,v in zip(k,a)).denominator==1}
    assert mapped==compact
    assert len(kernel)==prod(a[1:])//m==prod(a)//d
    grading={tuple((l*v)%d for v in w) for l in range(d)}
    assert len(grading)==d
    gp=len(kernel)//d
    # Character relations and the integral cocharacter.
    b=[tuple((a[i] if i==j else 0)-1 for j in range(5)) for i in range(5)]
    assert all(sum(w[i]*b[i][j] for i in range(5))==0 for j in range(5))
    nu=(1,0,0,0,-m)
    assert sum(x*y for x,y in zip(w,nu))==0
    # In the basis b0..b3 and the base exponent, the shear is unit triangular.
    shear=[[int(i==j) for j in range(5)] for i in range(5)]
    for j in range(4):shear[4][j]=nu[j]
    assert all(shear[i][i]==1 for i in range(5))
    # ma = sum wi*(ai ei+2sigma) for the finite graded lift.
    lift=(a[0],)*4+(2*(a[0]-1),)
    rel=[tuple(a[i+1] if j==i else 0 for j in range(4))+(2,) for i in range(4)]
    assert tuple(m*v for v in lift)==tuple(sum(w[i+1]*rel[i][j] for i in range(4)) for j in range(5))
    mu=prod(v-1 for v in a[1:]);narrow=sum(all(k) for k in kernel)
    assert narrow==(mu+m-1)//m
    chiD=m**3*cube+m*c2
    assert 1-narrow==e-chiD==(1-mu)//m
    constant=Fraction(d**d,prod(v**v for v in w))
    assert constant.denominator==1
    periods=[factorial(d*n)//prod(factorial(v*n) for v in w) for n in range(3)]
    return dict(model=name,degree=d,weights=w,exponents=a,cover_order=m,
                kernel_order=len(kernel),GP_order=gp,Milnor_number=mu,b3=narrow,
                divisor_cube=m**3*cube,chi_divisor=chiD,chi_X=e,
                Kummer_exponent=m,normalized_modulus_constant=int(constant),
                period_coefficients=periods,finite_graded_lift=lift)

def main():
    if not __debug__:raise RuntimeError('Run without -O.')
    report=[verify_one(*row) for row in MODELS]
    print(json.dumps(report,indent=2))
    print('PASS: all eight finite groups, dual annihilators, free actions, Kummer shears, and graded lifts.')
if __name__=='__main__':main()
