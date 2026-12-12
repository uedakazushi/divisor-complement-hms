#!/usr/bin/env python3
"""Exact algebra checks; not a calculation of the actual c_j or transfer rows."""
from fractions import Fraction
from pathlib import Path
from random import Random
import json

rng=Random(20261022)

def det_bareiss(a):
    a=[list(row) for row in a]; n=len(a); prev=1; sign=1
    for k in range(n-1):
        if not a[k][k]:
            q=next((q for q in range(k+1,n) if a[q][k]),None)
            if q is None:return 0
            a[k],a[q]=a[q],a[k];sign=-sign
        pivot=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                x=pivot*a[i][j]-a[i][k]*a[k][j]
                assert x%prev==0
                a[i][j]=x//prev
            a[i][k]=0
        prev=pivot
    return sign*a[-1][-1]

def gf_rank(a,p):
    a=[[x%p for x in row] for row in a]; r=0
    for c in range(len(a[0])):
        k=next((k for k in range(r,len(a)) if a[k][c]),None)
        if k is None:continue
        a[r],a[k]=a[k],a[r]; v=pow(a[r][c],-1,p)
        a[r]=[(v*x)%p for x in a[r]]
        for k in range(len(a)):
            if k!=r:
                v=a[k][c]
                a[k]=[(x-v*y)%p for x,y in zip(a[k],a[r])]
        r+=1
    return r

def vp(n,p):
    v=0
    while n and n%p==0:n//=p;v+=1
    return v

def smith_diagonal(rows):
    a=[list(r) for r in rows]; nr=len(a); nc=len(a[0])
    for k in range(min(nr,nc)):
        nonzero=[(abs(a[i][j]),i,j) for i in range(k,nr) for j in range(k,nc) if a[i][j]]
        if not nonzero:break
        _,i,j=min(nonzero)
        a[k],a[i]=a[i],a[k]
        for row in a:row[k],row[j]=row[j],row[k]
        while True:
            reduced=False
            for i in range(k+1,nr):
                if a[i][k]:
                    q=a[i][k]//a[k][k]
                    a[i]=[x-q*y for x,y in zip(a[i],a[k])]
                    if a[i][k]:a[k],a[i]=a[i],a[k]
                    reduced=True;break
            if reduced:continue
            for j in range(k+1,nc):
                if a[k][j]:
                    q=a[k][j]//a[k][k]
                    for i in range(nr):a[i][j]-=q*a[i][k]
                    if a[k][j]:
                        for row in a:row[k],row[j]=row[j],row[k]
                    reduced=True;break
            if reduced:continue
            bad=next(((i,j) for i in range(k+1,nr) for j in range(k+1,nc) if a[i][j]%a[k][k]),None)
            if bad is None:break
            a[k]=[x+y for x,y in zip(a[k],a[bad[0]])]
        if a[k][k]<0:a[k]=[-x for x in a[k]]
    d=[a[i][i] for i in range(min(nr,nc))]
    assert all(a[i][j]==0 for i in range(nr) for j in range(nc) if i!=j)
    assert all(d[i+1]%d[i]==0 for i in range(len(d)-1) if d[i])
    return d

def diagonal_rows(diag):
    return [[v if i==j else 0 for j in range(len(diag))] for i,v in enumerate(diag)]

counts={'schur_and_independent_determinants':0,'marked_gauge_changes':0,
        'frontier_smith_matrices':0,'frontier_saturation_matrices':0}
for rank in (1,2,4,8,52):
    for j in range(1,26):
        allowed=range(5) if j%5==0 else range(1,5)
        for c in allowed:
            diag=[1]*(rank-1)+[5]
            a=[rng.randrange(-4,5) for _ in range(rank)]
            a[-1]=(j**3*pow(c,-1,5))%5+5*rng.randrange(-2,3) if c else 5*rng.randrange(-2,3)
            q=[rng.randrange(-3,4) for _ in range(rank)]
            b=[j*diag[i]*q[i]+(j*c if i==rank-1 else 0) for i in range(rank)]
            e=sum(x*y for x,y in zip(a,q))+(c*a[-1]-j**3)//5
            assert (c*a[-1]-j**3)%5==0
            schur=Fraction(e)-sum(Fraction(a[i]*b[i],j*diag[i]) for i in range(rank))
            assert schur==Fraction(-j**3,5)
            mat=[[j*diag[i] if i==k else 0 for k in range(rank)]+[b[i]] for i in range(rank)]
            mat.append(a+[e])
            assert det_bareiss(mat)==-j**(rank+3)
            counts['schur_and_independent_determinants']+=1
            theta=[rng.randrange(-2,3) for _ in range(rank)]
            x=[rng.randrange(-2,3) for _ in range(rank)]
            aa=[a[i]-j*theta[i]*diag[i] for i in range(rank)]
            bb=[b[i]+j*diag[i]*x[i] for i in range(rank)]
            ee=e+sum(a[i]*x[i]-theta[i]*b[i]-j*theta[i]*diag[i]*x[i] for i in range(rank))
            assert (aa[-1]-a[-1])%5==0
            assert Fraction(ee)-sum(Fraction(aa[i]*bb[i],j*diag[i]) for i in range(rank))==schur
            counts['marked_gauge_changes']+=1

rank=52
diag=[5]*51+[25]
zero=[0]*rank
unit=lambda k,scale=1:[scale if i==k else 0 for i in range(rank)]
rows=[(zero,zero),(unit(51,5),zero),(unit(51),zero),
      (unit(0),zero),(unit(0),unit(1)),(unit(0),unit(51))]
rows += [([rng.randrange(-25,26) for _ in range(rank)],
          [rng.randrange(-25,26) for _ in range(rank)]) for _ in range(30)]
types=set()
for a,r in rows:
    mat=diagonal_rows(diag)+[a,r]
    snf=smith_diagonal(mat)
    vals=[vp(abs(snf[i]),5) for i in range(rank)]
    assert max(vals)<=2 and vals.count(2)<=1
    t=sum(v>0 for v in vals)
    assert t==52-gf_rank([a,r],5) and 50<=t<=52
    types.add((vals.count(1),vals.count(2)))
    counts['frontier_smith_matrices']+=1

assert types=={(51,1),(52,0),(51,0),(50,1),(49,1),(50,0)}
for j in range(1,5):
    for c in range(1,5):
        a=[rng.randrange(-5,6) for _ in range(52)]
        a[-1]=(j**3*pow(c,-1,5))%5
        mat=diagonal_rows([j]*51+[5*j])+[a]
        snf=smith_diagonal(mat)
        assert all(snf[i]%5 for i in range(52))
        if j==1:assert all(abs(snf[i])==1 for i in range(52))
        counts['frontier_saturation_matrices']+=1

out={'status':'passed','dependencies':'Python standard library only','counts':counts,
     'first_five_primary_types_in_abstract_rectangles':sorted(types),
     'scope':'Algebraic identities and Smith bounds only; no actual c_j or actual a_5,r row has been evaluated.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False))
