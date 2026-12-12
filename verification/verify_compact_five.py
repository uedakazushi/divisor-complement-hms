#!/usr/bin/env python3
"""Exact finite checks accompanying the full proofs in the corresponding theorem in papers/integral-mirror.tex."""
from itertools import combinations
import json
from pathlib import Path
# Small exact polynomial arithmetic, with no runtime dependencies.
class P(dict):
    def __add__(self, other):
        if isinstance(other,int): other=P({(0,0,0):other})
        z=P(self)
        for m,c in other.items(): z[m]=z.get(m,0)+c
        return P({m:c for m,c in z.items() if c})
    __radd__=__add__
    def __neg__(self): return P({m:-c for m,c in self.items()})
    def __sub__(self,other): return self+(-other)
    def __mul__(self,other):
        if isinstance(other,int): other=P({(0,0,0):other})
        z=P()
        for a,c in self.items():
            for b,d in other.items():
                m=tuple(u+v for u,v in zip(a,b))
                z[m]=z.get(m,0)+c*d
        return P({m:c for m,c in z.items() if c})
    __rmul__=__mul__
    def __pow__(self,n):
        z=P({(0,0,0):1})
        for _ in range(n): z=z*self
        return z
z=P(); one=P({(0,0,0):1})
x=P({(1,0,0):1}); t=P({(0,1,0):1}); s=P({(0,0,1):1})
def madd(A,B): return [[A[i][j]+B[i][j] for j in range(2)] for i in range(2)]
def mmul(A,B): return [[sum((A[i][k]*B[k][j] for k in range(2)),z) for j in range(2)] for i in range(2)]
def mscale(c,A): return [[c*A[i][j] for j in range(2)] for i in range(2)]
def msub(A,B): return madd(A,mscale(-1,B))
I=[[one,z],[z,one]]; zero=[[z,z],[z,z]]
theta=[[z,z],[one,z]]; iota=[[z,one],[z,z]]
delta=madd(mscale(x,iota),mscale(t*x**4,theta))
eta=msub(iota,mscale(t*x**3,theta))
b=madd(madd(mscale(s,eta),mscale(t*s**2*x**2,theta)),madd(mscale(-t*s**3*x,theta),mscale(t*s**4,theta)))
assert msub(mmul(delta,delta),mscale(t*x**5,I))==zero
assert madd(mmul(delta,eta),mmul(eta,delta))==zero
assert madd(mmul(eta,eta),mscale(t*x**3,I))==zero
assert msub(madd(madd(mmul(delta,b),mmul(b,delta)),mmul(b,b)),mscale(t*s**5,I))==zero

# Each ei has free part 2g, alpha=5g. T has basis t1,t2,t3, t4=-sum.
tors=[(0,0,0),(1,0,0),(0,1,0),(0,0,1),(-1,-1,-1)]
subsets=[z for k in range(6) for z in combinations(range(5),k)]
def neutral(z):
    return all(sum(tors[i][k] for i in z)%5==0 for k in range(3))
assert [list(z) for z in subsets if neutral(z)]==[[],[0],[1,2,3,4],[0,1,2,3,4]]
hom={}
for j in range(5):
    for k in range(5):
        found=[]
        for z in subsets:
            num=3*len(z)+2*(k-j)
            if neutral(z) and num%5==0:
                found.append((num//5,list(z)))
        hom[(j,k)]=found
        if j==k:
            assert found==[(0,[]),(3,list(range(5)))]
        elif k==(j+1)%5:
            assert found==[(1 if j<4 else -1,[0])]
        elif j==(k+1)%5:
            assert found==[(2 if k<4 else 4,[1,2,3,4])]
        else:
            assert found==[]
assert sum(len(v) for v in hom.values())==20
# Pure-a mu2,...,mu4 have no degree-compatible output.
for j in range(5):
    for length in (2,3,4):
        wraps=(j+length)//5
        degree=2-2*wraps
        assert degree not in [n for n,z in hom[(j,(j+length)%5)]]
# Every positive higher gauge term h2,...,h5 has no compatible output.
for j in range(5):
    assert 1 not in [n for n,z in hom[(j,j)]]
    for length in (2,3,4,5):
        wraps=(j+length)//5
        degree=1-2*wraps
        assert degree not in [n for n,z in hom[(j,(j+length)%5)]]

report={
 'one_variable_factorization':True,
 'fifth_defining_system': 'd b + b^2 = t s^5 Id over Z[t,x,s]',
 'primitive_fifth_coefficient':1,
 'torsion_neutral_subsets':[list(z) for z in subsets if neutral(z)],
 'total_hom_rank':20,
 'hom_table':[{'source':j,'target':k,'generators':[{'degree':n,'eta_subset':z} for n,z in v]}
              for (j,k),v in hom.items() if v],
 'lower_pure_operations_degree_forbidden':True,
 'higher_gauge_terms_degree_forbidden':True,
 'scope':'Finite checks of identities and degree constraints, not a substitute for transfer, HH or geometric proofs.'
}
out=Path(__file__).with_name('compact_five_exact.json')
out.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(report,ensure_ascii=False))
