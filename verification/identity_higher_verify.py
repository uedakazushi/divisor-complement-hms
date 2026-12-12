#!/usr/bin/env python3
"""Exact Z[n] exterior-form certificate for the identity cyclic model.

The polynomial n is formal: no finite sampling substitutes for the identities.
The comparison with actual Hochschild chains is proved separately in the paper.
"""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import argparse
import json


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return tuple(p)


def add(a, b):
    return trim(tuple((a[i] if i < len(a) else 0) +
                      (b[i] if i < len(b) else 0)
                      for i in range(max(len(a), len(b)))))


def mul(a, b):
    result = [0] * max(0, len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i+j] += x*y
    return trim(result)


def scale(a, c):
    return trim(tuple(c*x for x in a))


def accum(result, key, value):
    result[key] = add(result.get(key, ()), value)


def clean(f):
    return {key: value for key, value in f.items() if value}


def plus(*forms):
    result = {}
    for f in forms:
        for key, value in f.items():
            accum(result, key, value)
    return clean(result)


def times(f, c):
    return clean({key: scale(value, c) for key, value in f.items()})


def de_rham(f):
    """Factor x0^(5n) out before and after differentiating."""
    result = {}
    for (powers, mask), value in f.items():
        for i in range(5):
            if mask & (1 << i):
                continue
            coefficient = (powers[i], 5) if i == 0 else (powers[i],)
            coefficient = trim(coefficient)
            if not coefficient:
                continue
            pp = list(powers)
            pp[i] -= 1
            assert pp[i] >= 0
            sign = (-1)**((mask & ((1 << i)-1)).bit_count())
            accum(result, (tuple(pp), mask | (1 << i)),
                  scale(mul(value, coefficient), sign))
    return clean(result)


def wedge_dW(f):
    partials = {0: [((0,1,1,1,1), 1)]}
    for i in range(1,5):
        fermat = [0]*5; fermat[i] = 4
        mixed = [1]*5; mixed[i] = 0
        partials[i] = [(tuple(fermat), 5), (tuple(mixed), 1)]
    result = {}
    for (powers, mask), value in f.items():
        for i, terms in partials.items():
            if mask & (1 << i):
                continue
            sign = (-1)**((mask & ((1 << i)-1)).bit_count())
            for monomial, coefficient in terms:
                pp = tuple(a+b for a,b in zip(powers, monomial))
                accum(result, (pp, mask | (1 << i)),
                      scale(value, sign*coefficient))
    return clean(result)


def fine_degree(f):
    degrees = set()
    for powers, mask in f:
        A = tuple(a+((mask>>i)&1) for i,a in enumerate(powers))
        assert len({a % 5 for a in A}) == 1
        assert sum(A) % 5 == 0
        degrees.add(mask.bit_count()-2*sum(A)//5)
    assert len(degrees) == 1
    return degrees.pop()


def serialize(f):
    return [{'powers_after_factoring_x0_5n': list(powers),
             'exterior': [i for i in range(5) if mask & (1<<i)],
             'coefficient_in_ascending_powers_of_n': list(value)}
            for (powers,mask),value in sorted(f.items())]


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,
                        default=Path(__file__).with_name('identity_higher_exact.json'))
    args=parser.parse_args()
    A=mul((4,5),(3,5))
    square=mul((1,1),(1,1))
    cube=mul(square,(1,1))
    triple=mul(A,(2,5))
    product=mul(triple,(1,5))
    alpha={((4,3,3,3,3),30):(625,),
           ((4,0,4,4,4),29):(125,),
           ((5,0,1,5,5),27):(25,),
           ((6,0,0,5,5),30):(-25,)}
    beta={((3,2,2,2,2),30):scale((4,5),625),
          ((6,0,0,0,5),30):scale((1,1),25),
          ((5,0,0,1,5),23):scale((1,1),25)}
    gamma={((2,1,1,1,1),30):scale(A,625),
           ((6,0,0,0,0),30):scale(square,-25),
           ((5,0,0,0,1),15):scale(square,25)}
    eta={((1,0,0,0,0),30):scale(triple,625)}
    assert not wedge_dW(alpha)
    assert de_rham(alpha)==wedge_dW(beta)
    assert de_rham(beta)==wedge_dW(gamma)
    cubic={((5,0,0,0,0),31):scale(cube,-125)}
    quartic={((0,0,0,0,0),31):scale(product,-625)}
    assert plus(de_rham(gamma),times(wedge_dW(eta),-1))==cubic
    assert times(de_rham(eta),-1)==quartic
    assert not de_rham(cubic) and not de_rham(quartic)
    degrees={name:fine_degree(f) for name,f in
             [('alpha',alpha),('beta',beta),('gamma',gamma),('eta',eta)]}
    assert degrees=={'alpha':-4,'beta':-2,'gamma':0,'eta':2}
    assert fine_degree(cubic)==1 and fine_degree(quartic)==3
    # The quartic-to-cubic basis coefficient equals j c_j/c_(j-1).
    # This is a factorial cancellation identity; samples catch indexing mistakes.
    factorial=1
    periods=[Fraction(1)]
    from math import factorial as fact
    for j in range(1,21):
        periods.append(Fraction(fact(5*j),fact(j)**5))
        P=1
        for r in range(1,5): P*=5*j-r
        assert Fraction(5*P,j**3)==j*periods[j]/periods[j-1]
    report={'passed':True,'arithmetic':'exact Z[n] polynomial dictionaries',
            'uniform_for_all_n_ge_zero':True,
            'forms':{name:serialize(f) for name,f in
                     [('alpha',alpha),('beta',beta),('gamma',gamma),('eta',eta)]},
            'b_alpha_zero':True,'d_alpha_equals_b_beta':True,
            'd_beta_equals_b_gamma':True,
            'd_gamma_minus_b_eta':serialize(cubic),
            'minus_d_eta':serialize(quartic),
            'fine_degrees_at_n_zero':degrees,
            'period_coefficient_index_checks':20,
            'scope':'Exact form identities only; mixed HKR and u-adic comparison are proved in the manuscript. No identification with an integral Connes model is asserted.'}
    args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'passed':True,'uniform_in_n':True,'output':str(args.output)}))


if __name__=='__main__': main()
