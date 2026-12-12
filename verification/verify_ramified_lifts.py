#!/usr/bin/env python3
"""Exact integral finite checks for v14; uses only the Python standard library."""
from itertools import product
from pathlib import Path
import json

class P:
    def __init__(self,n,terms=None):
        self.n=n; self.a={m:int(c) for m,c in (terms or {}).items() if c}
    @staticmethod
    def const(n,c):return P(n,{(0,)*n:c})
    @staticmethod
    def var(n,j):
        m=[0]*n;m[j]=1;return P(n,{tuple(m):1})
    def coerce(self,b):return b if isinstance(b,P) else P.const(self.n,b)
    def __add__(self,b):
        b=self.coerce(b);assert self.n==b.n
        a=self.a.copy()
        for m,c in b.a.items():a[m]=a.get(m,0)+c
        return P(self.n,a)
    __radd__=__add__
    def __neg__(self):return P(self.n,{m:-c for m,c in self.a.items()})
    def __sub__(self,b):return self+-self.coerce(b)
    def __rsub__(self,b):return self.coerce(b)+-self
    def __mul__(self,b):
        b=self.coerce(b);assert self.n==b.n;a={}
        for m,c in self.a.items():
            for v,d in b.a.items():
                w=tuple(mi+vi for mi,vi in zip(m,v));a[w]=a.get(w,0)+c*d
        return P(self.n,a)
    __rmul__=__mul__
    def __pow__(self,n):
        assert n>=0;p=P.const(self.n,1)
        for _ in range(n):p=p*self
        return p
    def __eq__(self,b):return self.a==self.coerce(b).a

def prod(vs):
    ans=1
    for v in vs:ans=ans*v
    return ans

v=[P.var(9,j) for j in range(9)]
x0=v[0];x=v[1:5];s=v[5:9]
W=sum(xi**5 for xi in x)+x0*prod(x)
F=[xi**4-si*xi**3+si**2*xi**2-si**3*xi+si**4 for xi,si in zip(x,s)]
Q=F.copy()
Q[0]+=x0*x[1]*x[2]*x[3]
Q[1]-=x0*s[0]*x[2]*x[3]
Q[2]+=x0*s[0]*s[1]*x[3]
Q[3]-=x0*s[0]*s[1]*s[2]
assert sum((xi+si)*Qi for xi,si,Qi in zip(x,s,Q))==W+sum(si**5 for si in s)-x0*prod(s)
orig=[x[0]**4+x0*x[1]*x[2]*x[3],x[1]**4,x[2]**4,x[3]**4]
for Qi,wi in zip(Q,orig):
    at0=P(9,{m:c for m,c in Qi.a.items() if sum(m[5:])==0})
    assert at0==wi

T=list(product(range(5),repeat=3));tis=[(1,0,0),(0,1,0),(0,0,1),(4,4,4)]
def act(v,a):return tuple((vi-ai)%5 for vi,ai in zip(v,a))
for a in tis:
    for v in T:
        w=v
        for _ in range(5):w=act(w,a)
        assert w==v
for v in T:
    w=v
    for a in tis:w=act(w,a)
    assert w==v
for a in tis:
    for b in tis:
        assert all(act(act(v,a),b)==act(act(v,b),a) for v in T)

N=17
def series_add(a,b):return [x+y for x,y in zip(a,b)]
def series_mul(a,b):return [sum(a[j]*b[k-j] for j in range(k+1)) for k in range(N)]
def series_pow(a,n):
    v=[1]+[0]*(N-1)
    for _ in range(n):v=series_mul(v,a)
    return v
h=[1]+[0]*(N-1)
for _ in range(N):
    h5=series_pow(h,5)
    h=[1]+[h5[0]+3]+h5[1:N-1]
h5=series_pow(h,5)
assert h==[1]+[h5[0]+3]+h5[1:N-1]
# q^4*(q*(3+h^5)-h)=-q^4 modulo q^N
for k in range(N-4):
    value=(0 if k==0 else h5[k-1]+(3 if k==1 else 0))-h[k]
    assert value==(-1 if k==0 else 0)

D,z,q=[P.var(3,j) for j in range(3)]
zero=P.const(3,0);one=P.const(3,1)
I=[[one,zero],[zero,one]]
Dp=[[D,zero],[zero,-D]];b=[[zero,one],[z,zero]];c=[[zero,zero],[one,zero]]
def madd(a,b):return [[a[i][j]+b[i][j] for j in range(2)] for i in range(2)]
def mmul(a,b):return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def scale(f,a):return [[f*a[i][j] for j in range(2)] for i in range(2)]
Z=scale(0,I)
assert madd(mmul(Dp,b),mmul(b,Dp))==Z
assert mmul(b,b)==scale(z,I)
assert madd(mmul(Dp,c),mmul(c,Dp))==Z
assert madd(mmul(b,c),mmul(c,b))==I
Dq=madd(Dp,scale(q,b))
assert mmul(Dq,Dq)==scale(D**2+q**2*z,I)
assert madd(mmul(Dq,c),mmul(c,Dq))==scale(q,I)

report={
    'arithmetic':'exact integers, Python standard library only',
    'polynomial_square_identity':True,
    'special_fibre_delta_exact':True,
    'torsion_group_order':len(T),
    'all_shift_orders_five':True,
    'all_shift_pairs_commute':True,
    'product_four_shifts_identity':True,
    'mixed_parameter_map':'sum u_i^5 - product u_i',
    'diagonal_curve':'4 q^5 - q^4',
    'integral_normalizing_equation':'h = 1 + q (3 + h^5)',
    'normalizing_coefficients_h':h,
    'normalized_parameter_checked_mod_qN':N,
    'normalized_parameter':'-q^4',
    'unshifted_lift_rank_T':16*len(T),
    'unshifted_lift_rank_all_characters':16*625,
    'doubling_square_identity':True,
    'doubling_q_identity_boundary':True,
    'doubling_generic_fibre_contractible':True,
    'proof_scope':'Finite identities only; not HMS, generation, full Hochschild/Connes calculation, or general Morita-model optimality.'
}
out=Path(__file__).with_name('ramified_lifts_exact.json')
out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
