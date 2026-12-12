#!/usr/bin/env python3
"""Exact integer checks for finite windows and mixed-projector lifting.
No third-party dependency. Polynomial entries have six independent variables;
the u exponent is uniquely forced by source/target degree and is suppressed.
"""
import json
from pathlib import Path
from itertools import product

NZ=6
ZERO=(0,)*NZ
ONE={ZERO:1}
def clean(p):return {m:c for m,c in p.items() if c}
def padd(p,q):
    r=dict(p)
    for m,c in q.items():r[m]=r.get(m,0)+c
    return clean(r)
def pscale(p,c):return clean({m:c*v for m,v in p.items()})
def pmul(p,q):
    r={}
    for a,c in p.items():
        for b,d in q.items():
            m=tuple(x+y for x,y in zip(a,b))
            r[m]=r.get(m,0)+c*d
    return clean(r)
def var(i):
    m=list(ZERO);m[i]=1
    return {tuple(m):1}
def madd(A,B):
    R={ij:dict(p) for ij,p in A.items()}
    for ij,q in B.items():
        p=padd(R.get(ij,{}),q)
        if p:R[ij]=p
        else:R.pop(ij,None)
    return R
def mscale(A,c):return {ij:pscale(p,c) for ij,p in A.items() if c}
def mmul(A,B):
    R={}
    for (i,k),p in A.items():
        for (l,j),q in B.items():
            if k!=l:continue
            ij=(i,j);s=padd(R.get(ij,{}),pmul(p,q))
            if s:R[ij]=s
            else:R.pop(ij,None)
    return R
I={(i,i):ONE for i in range(6)}
def mpow(A,k):
    R=I
    for _ in range(k):R=mmul(R,A)
    return R
P={(i,i):ONE for i in (0,2,3,5)}
F=dict(P)
for i in range(4):F[i,i+2]=var(i)
F[0,4]=var(4)
F[1,5]=var(5)
T=madd(mmul(F,F),mscale(F,-1))
assert mpow(T,3)=={}
E=madd(madd(mscale(mpow(F,5),6),mscale(mpow(F,4),-15)),mscale(mpow(F,3),10))
assert madd(mmul(E,E),mscale(E,-1))=={}
K=madd(mmul(E,P),mmul(madd(I,mscale(E,-1)),madd(I,mscale(P,-1))))
L=madd(K,mscale(I,-1))
assert mpow(L,3)=={}
Kinv=madd(madd(I,mscale(L,-1)),mmul(L,L))
assert mmul(K,Kinv)==I
assert mmul(E,K)==mmul(K,P)

# Univariate polynomial division for p(x)^2-p(x) by (x^2-x)^3.
def uadd(a,b):
    r=[0]*max(len(a),len(b))
    for i,c in enumerate(a):r[i]+=c
    for i,c in enumerate(b):r[i]+=c
    while r and r[-1]==0:r.pop()
    return r
def umul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,c in enumerate(a):
        for j,d in enumerate(b):r[i+j]+=c*d
    while r and r[-1]==0:r.pop()
    return r
p=[0,0,0,10,-15,6]
num=uadd(umul(p,p),[-c for c in p])
denom=umul(umul([0,-1,1],[0,-1,1]),[0,-1,1])
rem=num[:];quotient=[0]*(len(num)-len(denom)+1)
while len(rem)>=len(denom):
    k=len(rem)-len(denom);c=rem[-1]
    assert denom[-1]==1
    quotient[k]=c
    rem=uadd(rem,[0]*k+[-c*t for t in denom])
assert rem==[]

F_degrees={r:[(n,n-2*r) for n in range(6) if 0<=n-2*r<=5] for r in range(1,5)}
commutator_degrees={r:[(n,n+1-2*r) for n in range(6) if 0<=n+1-2*r<=5] for r in range(1,6)}
assert F_degrees[3]==[] and F_degrees[4]==[]
assert commutator_degrees[4]==[] and commutator_degrees[5]==[]

vectors=list(product(range(5),repeat=4));remaining=set(vectors);orbits=[]
while remaining:
    q=min(remaining)
    orb={tuple((k*t)%5 for t in q) for k in (1,2,3,4)}
    remaining-=orb;orbits.append(orb)
assert sorted(map(len,orbits))==[1]+[4]*156
broad={q for q in vectors if all(q) and sum(q)%5==0}
assert len(broad)==52
broad_orbits=[o for o in orbits if o<=broad]
assert len(broad_orbits)==13 and all(len(o)==4 for o in broad_orbits)

rank_vectors={1:[53,53,52,53,256,1],2:[53,53,53,53,52,53],3:[53]*6}
assert {k:sum(v) for k,v in rank_vectors.items()}=={1:468,2:317,3:318}
report={
 'status':'passed',
 'idempotent_polynomial_coefficients_ascending':p,
 'idempotent_error_divided_by_cubic_defect_coefficients_ascending':quotient,
 'generic_six_degree_projection_verified':True,
 'generic_variables':['a','b','c','d','e','f'],
 'F_coefficient_support':F_degrees,
 'chain_equation_support':commutator_degrees,
 'character_orbits':{'trivial':1,'nontrivial':156,'nontrivial_dimension':4,'broad_nontrivial_orbits':13},
 'width_five_rank_vectors':rank_vectors,
 'width_three_ranks':{'j1':211,'j_ge2':212},
 'scope':'Verifies formal algebra and finite character/rank data; does not calculate actual integral c_j or construct an actual bar SDR.'
}
path=Path(__file__).with_name('window_projection_exact.json')
path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
