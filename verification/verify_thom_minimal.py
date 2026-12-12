#!/usr/bin/env python3
"""Exact checks for the integral minimal Thom model; standard library only."""
import json
from math import gcd
from pathlib import Path
from collections import defaultdict

# Sparse polynomials over Z in (d,j,u), and matrices with those entries.
def mon(c=1,dd=0,jj=0,uu=0):
    return {(dd,jj,uu):c} if c else {}

def padd(*polys):
    out=defaultdict(int)
    for poly in polys:
        for exp,c in poly.items(): out[exp]+=c
    return {e:c for e,c in out.items() if c}

def pmul(a,b):
    out=defaultdict(int)
    for e,c in a.items():
        for f,k in b.items():
            out[tuple(x+y for x,y in zip(e,f))]+=c*k
    return {e:c for e,c in out.items() if c}

def mmul(a,b):
    out={}
    for (r,k),p in a.items():
        for (kk,c),q in b.items():
            if k==kk: out[r,c]=padd(out.get((r,c),{}),pmul(p,q))
    return {k:v for k,v in out.items() if v}

def matrices(b):
    # A=(1,a,k1,...,k_(b-1),omega), followed by theta A.
    n=b+2
    orig={(1,n):mon(dd=1),(2,n):mon(),(n-1,n+1):mon()}
    for v in range(n): orig[v,n+v]=padd(orig.get((v,n+v),{}),mon(-1,jj=1,uu=1))
    change={(v,v):mon() for v in range(2*n)}
    extras={(0,2):mon(-1,jj=1,uu=1),(1,2):mon(dd=1),
            (1,n-1):mon(-1,jj=1,uu=1),(n,n+2):mon(jj=1,uu=1),
            (n+1,2*n-1):mon(jj=1,uu=1)}
    change.update(extras)
    inverse={(v,v):mon() for v in range(2*n)}
    inverse.update({pos:{e:-c for e,c in p.items()} for pos,p in extras.items()})
    normal={(2,n):mon(),(n-1,n+1):mon(),(1,n+2):mon(dd=1,jj=1,uu=1),
            (0,n+2):mon(-1,jj=2,uu=2),(1,2*n-1):mon(-1,jj=2,uu=2)}
    for v in range(3,n-1): normal[v,n+v]=mon(-1,jj=1,uu=1)
    return orig,change,inverse,normal

checks=[]
for b in [3,5,53,198]:
    orig,change,inverse,normal=matrices(b)
    assert mmul(orig,change)==mmul(change,normal)
    assert mmul(orig,orig)=={}
    identity={(v,v):mon() for v in range(2*(b+2))}
    assert mmul(change,inverse)==mmul(inverse,change)==identity
    checks.append({'b':b,'d':'symbolic','j':'symbolic','exact_chain_identity':True,
                   'polynomial_inverse_verified':True})

integral=[]
for dd in [1,2,4,5,8,10,198,270]:
    for jj in [1,2,3,5,10,54]:
        gg=gcd(dd,jj)
        entries=[-jj**2,0,jj*dd,-jj**2]
        first=gcd(*entries)
        determinant=entries[0]*entries[3]-entries[1]*entries[2]
        diag=[first,abs(determinant)//first]
        assert diag==[jj*gg,jj**3//gg]
        assert jj*dd//gcd(jj*dd,jj**2)==dd//gg
        assert -(dd//gg)*jj**2+(jj//gg)*jj*dd==0
        assert (jj//gg)*jj**2==jj**3//gg
        integral.append({'d':dd,'j':jj,'g':gg,'d2_order':dd//gg,
                         'd3_coefficient_on_surviving_generator':-jj**3//gg,
                         'stable_smith':diag})

modular=[]
for pp in [2,3,5,7]:
    for dd in [2,5,10,21,270]:
        for jj in [1,2,3,5,7]:
            # Monomial entries: polynomial Smith factors from determinantal divisors.
            entries=[(jj*dd,1),(-jj**2,2),(-jj**2,2)]
            degrees=[e for c,e in entries if c%pp]
            if degrees:
                assert (-jj**4)%pp
                first=min(degrees)
                nonzero=[first,4-first]
            else:
                assert not (-jj**4)%pp
                nonzero=[]
            expected=[] if jj%pp==0 else ([2,2] if dd%pp==0 else [1,3])
            assert nonzero==expected, (pp,dd,jj,nonzero,expected)
            modular.append({'p':pp,'d':dd,'j':jj,'smith_u_exponents':nonzero})

result={'status':'PASS','description':'Polynomial integral basis change and inverse, homogeneous Smith groups, integral d2/d3 and prime-characteristic polynomial Smith factors.',
        'chain_checks':checks,'integral_cases':integral,'modular_cases':modular,
        'scope':'Local topological Thom complex only; no full MF or global Floer mixed comparison asserted.'}
out=Path(__file__).with_name('thom_minimal_exact.json')
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(f'PASS: {len(checks)} exact chain identities, {len(integral)} integral cases, {len(modular)} finite-field polynomial Smith cases; {out.name}')
