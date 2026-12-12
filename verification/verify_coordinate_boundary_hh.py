#!/usr/bin/env python3
"""Exact equivariant Koszul sector computation for all eight coordinate divisors.
Rational ranks and complete finite-group enumeration. The critical locus is the
x0-axis, so the Koszul cohomology is concentrated in degrees 0 and -1.
This finite calculation is independent of HMS and of log spectral sequence degeneration.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations,product
from math import prod
import json
from pathlib import Path

MODELS=[('quintic_1',5,(1,1,1,1,1),5,50,-200),
('sextic_1',6,(1,2,1,1,1),3,42,-204),
('octic_1',8,(1,4,1,1,1),2,44,-296),
('decic_1',10,(1,5,2,1,1),1,34,-288),
('sextic_2',6,(2,1,1,1,1),3,42,-204),
('octic_4',8,(4,1,1,1,1),2,44,-296),
('decic_2',10,(2,5,1,1,1),1,34,-288),
('decic_5',10,(5,2,1,1,1),1,34,-288)]

def rankq(mat):
    a=[[Fraction(x) for x in row] for row in mat]
    if not a:return 0
    p=0
    for c in range(len(a[0])):
        r=next((r for r in range(p,len(a)) if a[r][c]),None)
        if r is None:continue
        a[p],a[r]=a[r],a[p]
        f=a[p][c];a[p]=[x/f for x in a[p]]
        for r in range(p+1,len(a)):
            f=a[r][c]
            if f:a[r]=[x-f*y for x,y in zip(a[r],a[p])]
        p+=1
        if p==len(a):break
    return p

class Calculator:
 def __init__(self,degree,weights):
    self.d=degree;self.w=tuple(weights);self.m=weights[0]
    self.a=tuple(degree//w for w in weights)
    self.ann={tuple((l*self.a[0])%a for a in self.a[1:]) for l in range(self.m)}
 def trivial(self,exp):
    return tuple((exp[i]-exp[0])%self.a[i] for i in range(1,5)) in self.ann
 def monomials(self,degree,variables=tuple(range(5)),bounds=None):
    if degree<0:return []
    out=[]
    def rec(at,left,powers):
      if at==len(variables):
        if left==0:out.append(tuple(powers))
        return
      i=variables[at];limit=left//self.w[i]
      if bounds is not None and i in bounds:limit=min(limit,bounds[i])
      for x in range(limit+1):
        powers[i]=x;rec(at+1,left-x*self.w[i],powers)
      powers[i]=0
    rec(0,degree,[0]*5)
    return out
 def identity(self,power):
    bases=[]
    for k in range(6):
      basis=[]
      for wedge in combinations(range(5),k):
        dg=self.d*power-sum(self.d-self.w[i] for i in wedge)
        for mon in self.monomials(dg):
          exp=tuple(mon[i]-(i in wedge) for i in range(5))
          if self.trivial(exp):basis.append((wedge,mon))
      bases.append(basis)
    diffs=[]
    for k in range(1,6):
      target={x:i for i,x in enumerate(bases[k-1])}
      mat=[[0]*len(bases[k]) for _ in bases[k-1]]
      for j,(wedge,mon) in enumerate(bases[k]):
        for at,i in enumerate(wedge):
          rem=wedge[:at]+wedge[at+1:]
          terms=[(tuple(int(i!=h) for h in range(5)),1)]
          if i:terms.append((tuple(self.a[i]-1 if h==i else 0 for h in range(5)),self.a[i]))
          for exponent,c in terms:
            key=(rem,tuple(x+y for x,y in zip(mon,exponent)))
            assert key in target
            mat[target[key]][j]+=(-1)**at*c
      diffs.append(mat)
    for k in range(4):
      assert all(sum(diffs[k][i][j]*diffs[k+1][j][l] for j in range(len(bases[k+1])))==0
                 for i in range(len(bases[k])) for l in range(len(bases[k+2])))
    rr=[rankq(mat) for mat in diffs]
    hh=[len(bases[k])-(rr[k-1] if k else 0)-(rr[k] if k<5 else 0) for k in range(6)]
    return dict(power=power,dimensions=list(map(len,bases)),ranks=rr,homology=hh)
 def sectors(self,degrees=(2,3)):
    tally=Counter();types=Counter();group=narrow=0;exceptions=[]
    for kval in product(*(range(a) for a in self.a[1:])):
      if sum(w*k for w,k in zip(self.w[1:],kval))%self.m:continue
      group+=1
      if not any(kval):continue
      fixed=([0] if sum(w*k for w,k in zip(self.w[1:],kval))%self.d==0 else [])+[i+1 for i,k in enumerate(kval) if k==0]
      moving=[i for i in range(5) if i not in fixed]
      cod=len(moving);cc=Counter()
      for t in degrees:
        for km in (0,1):
          if km and 0 not in fixed:continue
          tu=t-cod-km
          if tu%2:continue
          u=tu//2
          degree=self.d*u+sum(self.w[i] for i in moving)+self.w[0]*km
          bounds={i:self.a[i]-2 for i in fixed if i}
          for mon in self.monomials(degree,tuple(fixed),bounds):
            char=tuple(mon[i]-(i in moving)-(i==0)*km for i in range(5))
            if self.trivial(char):cc[t]+=1
      if all(kval):narrow+=1
      if (cc[2],cc[3])!=((0,1) if all(kval) else (0,0)):
        exceptions.append(dict(k=kval,contrib=dict(cc)))
      tally.update(cc)
      types[(len(fixed),0 in fixed,cc[2],cc[3])]+=1
    return dict(group_order=group,narrow=narrow,hh=dict(tally),exceptions=exceptions,
                types=[dict(fixed_dim=k[0],u_fixed=k[1],hh2=k[2],hh3=k[3],count=v) for k,v in sorted(types.items())])

def main():
  if not __debug__:raise RuntimeError('Run without -O.')
  result={}
  for name,d,w,cube,c2,e in MODELS:
    calc=Calculator(d,w)
    i1=calc.identity(1);i2=calc.identity(2);sec=calc.sectors()
    hh2=i1['homology'][0]+sec['hh'].get(2,0)
    hh3=i2['homology'][1]+sec['hh'].get(3,0)
    m=w[0];chiD=m**3*cube+m*c2;expected=(1,1-e+chiD)
    result[name]=dict(degree=d,weights=w,identity_chi=i1,identity_2chi=i2,sectors=sec,HH2=hh2,HH3=hh3,expected=expected,chiD=chiD,chiX=e)
    print(name,'HH',hh2,hh3,'expected',expected,'identity',i1['homology'],i2['homology'],'narrow',sec['narrow'],'exceptions',sec['exceptions'],flush=True)
    assert (hh2,hh3)==expected
  print(json.dumps(result,indent=2))
  print('ALL EIGHT LOW-DEGREE SECTOR COMPUTATIONS PASSED')
if __name__=='__main__':main()
