#!/usr/bin/env python3
"""Exact finite checks for the four-degree integral mixed models (v18).

Only standard-library integer arithmetic is used. Universal statements follow
from the symbolic formulas in the accompanying note, not finite sampling.
"""
from __future__ import annotations

import itertools
import json
import math
from pathlib import Path


def matzero(n=10):
    return [[0] * n for _ in range(n)]


def product(a, b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def add(a,b):
    return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]


def scale(n,a):
    return [[n*x for x in ar] for ar in a]


def polynomial_product(a,b):
    result=[matzero() for _ in range(len(a)+len(b)-1)]
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            result[i+j]=add(result[i+j],product(x,y))
    return result


def polynomial_equal(a,b):
    n=max(len(a),len(b))
    return all((a[i] if i<len(a) else matzero())==
               (b[i] if i<len(b) else matzero()) for i in range(n))


def rank_mod(a,p):
    a=[list(map(lambda x:x%p,r)) for r in a]
    nr=len(a)
    nc=len(a[0]) if nr else 0
    row=0
    for c in range(nc):
        pivot=next((r for r in range(row,nr) if a[r][c]),None)
        if pivot is None: continue
        a[row],a[pivot]=a[pivot],a[row]
        v=pow(a[row][c],-1,p)
        a[row]=[(v*x)%p for x in a[row]]
        for r in range(nr):
            if r!=row and a[r][c]:
                v=a[r][c]
                a[r]=[(x-v*y)%p for x,y in zip(a[r],a[row])]
        row+=1
        if row==nr: break
    return row


NAMES=['x','q','k','z','yb','tb','yc','tc','ye','te']
DEG=[0,2,3,5,1,2,3,4,1,2]
ID={n:i for i,n in enumerate(NAMES)}


def strict(a,b,c,e):
    d=matzero()
    B=matzero()
    h=matzero()
    for y,t in [('yb','tb'),('yc','tc'),('ye','te')]:
        d[ID[t]][ID[y]]=1
        h[ID[y]][ID[t]]=1
    for source,target,value in [
        ('k','q',a),('k','tb',1),('z','tc',1),
        ('yb','x',-b),('yc','q',-c),('yc','te',1),('ye','x',e)
    ]:
        B[ID[target]][ID[source]]=value
    return d,B,h


def jet_ranks(d,B,N,p):
    basis=[(i,r) for r in range(N) for i in range(len(d))]
    degrees={n:[] for n in range(2*N+6)}
    for elt in basis:
        i,r=elt
        degrees[DEG[i]+2*r].append(elt)
    out={}
    for n,src in degrees.items():
        tar=degrees.get(n+1,[])
        m=[[0]*len(src) for _ in tar]
        tid={x:i for i,x in enumerate(tar)}
        for col,(i,r) in enumerate(src):
            for j in range(len(d)):
                if (j,r) in tid: m[tid[j,r]][col]+=d[j][i]
                if r+1<N and (j,r+1) in tid:
                    m[tid[j,r+1]][col]+=B[j][i]
        out[n]=(len(src),rank_mod(m,p))
    return {n:dim-rank-out.get(n-1,(0,0))[1] for n,(dim,rank) in out.items()}


def minimal_jet_ranks(a,b,c,e,N,p):
    deg=[0,2,3,5]
    basis=[(i,r) for r in range(N) for i in range(4)]
    by_degree={n:[] for n in range(2*N+6)}
    for i,r in basis: by_degree[deg[i]+2*r].append((i,r))
    maps=[(2,1,1,a),(2,0,2,b),(3,1,2,c),(3,0,3,e)]
    out={}
    for n,src in by_degree.items():
        tar=by_degree.get(n+1,[])
        tid={x:i for i,x in enumerate(tar)}
        m=[[0]*len(src) for _ in tar]
        for col,(i,r) in enumerate(src):
            for ii,j,shift,v in maps:
                if ii==i and (j,r+shift) in tid:
                    m[tid[j,r+shift]][col]+=v
        out[n]=(len(src),rank_mod(m,p))
    return {n:dim-rank-out.get(n-1,(0,0))[1] for n,(dim,rank) in out.items()}


def check():
    zero=matzero()
    identity=matzero()
    for i in range(10): identity[i][i]=1
    ip=matzero()
    for i in range(4): ip[i][i]=1
    checked=0
    for a,b,c,e in itertools.product(range(1,7),range(-3,4),range(-3,4),range(-2,3)):
        delta=a*e-b*c
        for s,t in itertools.product(range(-2,3),repeat=2):
            bp=b-a*t; cp=c+a*s; ep=e+s*b-t*c-a*s*t
            assert a*ep-bp*cp==delta
            assert bp%a==b%a and cp%a==c%a
            # Applying the inverse change uses (-s,-t) in new coordinates.
            assert bp+a*t==b and cp-a*s==c
            assert ep-s*bp+t*cp-a*s*t==e
            checked+=1
        # Unique normalized b,c and e.
        b0=b%a; c0=c%a
        t=(b-b0)//a; s=(c0-c)//a
        e0=e+s*b-t*c-a*s*t
        assert e0*a==delta+b0*c0
    strict_checks=0
    for a,b,c,e in itertools.product(range(1,5),range(-2,3),range(-2,3),range(-1,2)):
        d,B,h=strict(a,b,c,e)
        assert product(d,d)==zero
        assert product(B,B)==zero
        assert add(product(d,B),product(B,d))==zero
        assert add(product(d,h),product(h,d))==add(identity,scale(-1,ip))
        assert product(h,h)==zero
        # Check the actual polynomial cancellation, independently of transfer.
        p1=matzero(); p2=matzero()
        for source,target,value in [
            ('k','yb',-1),('z','yc',-1),('tb','x',-b),
            ('tc','q',-c),('tc','te',1),('te','x',e)
        ]: p1[ID[target]][ID[source]]=value
        p2[ID['ye']][ID['z']]=1
        P=[identity,p1,p2]
        new1=matzero(); new2=matzero(); new3=matzero()
        new1[ID['q']][ID['k']]=a
        new2[ID['x']][ID['k']]=b
        new2[ID['q']][ID['z']]=c
        new3[ID['x']][ID['z']]=e
        assert polynomial_equal(polynomial_product([d,B],P),
                                polynomial_product(P,[d,new1,new2,new3]))
        U=[zero,p1,p2]
        U2=polynomial_product(U,U)
        assert all(x==zero for x in polynomial_product(U2,U))
        Pinv=[matzero() for _ in U2]
        for r in range(len(Pinv)):
            Pinv[r]=add(identity if r==0 else zero,
                        add(scale(-1,U[r] if r<len(U) else zero),U2[r]))
        assert polynomial_equal(polynomial_product(P,Pinv),[identity])
        hb=product(h,B)
        w=B
        for r in range(1,5):
            transfer=scale((-1)**(r-1),product(ip,product(w,ip)))
            expected=matzero()
            if r==1: expected[ID['q']][ID['k']]=a
            if r==2:
                expected[ID['x']][ID['k']]=b
                expected[ID['q']][ID['z']]=c
            if r==3: expected[ID['x']][ID['z']]=e
            assert transfer==expected
            w=product(w,hb)
        strict_checks+=1
    counterexamples=[]
    jet_checks=0
    for p in [2,3,5,7,11,13]:
        A=(p*p,p,p,0); B=(p*p,0,p,-1)
        records=[]
        for params in [A,B]:
            a,b,c,e=params
            delta=a*e-b*c; g=math.gcd(a,c)
            s=math.gcd(a,b,c,e)
            records.append({
                'params':params,'invariants':[b%a,c%a,delta],
                'd1':a,'d2_coefficient':c,'d2_image_order':a//g,
                'd3_domain_multiplier':a//g,'d3_coefficient':delta//g,
                'stable_smith':[s,abs(delta)//s],
                'degree4_torsion':math.gcd(a,b)
            })
            for q in [2,3,5,7]:
                d,bb,_=strict(*params)
                assert jet_ranks(d,bb,4,q)==minimal_jet_ranks(*params,4,q)
                jet_checks+=1
        ss_fields=['d1','d2_coefficient','d2_image_order','d3_domain_multiplier','d3_coefficient']
        assert all(records[0][k]==records[1][k] for k in ss_fields)
        assert records[0]['stable_smith']==[p,p]
        assert records[1]['stable_smith']==[1,p*p]
        counterexamples.append({'prime':p,'models':records})
    result={
        'gauge_integer_identities_checked':checked,
        'strict_models_checked':strict_checks,
        'polynomial_unimodular_cancellations_checked':strict_checks,
        'strict_vs_minimal_u4_mod_prime_checks':jet_checks,
        'counterexamples':counterexamples,
        'scope':'Finite exact verification; universal proof is algebraic in accompanying text. No full MF Connes identification.'
    }
    path=Path(__file__).with_name('thom_exact.json')
    path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='counterexamples'},ensure_ascii=False,indent=2))
    print('PASS:',path)


if __name__=='__main__': check()
