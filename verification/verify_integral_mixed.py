#!/usr/bin/env python3
"""Exact, dependency-free verification of the v15 partial mixed-complex results.

This does NOT identify the computed norm lattice with the HH of the full MF
category.  It checks the explicit partial mixed complex and the 256-dimensional
integer Coxeter/augmentation tensor lattice.
"""
from __future__ import annotations
import json
from math import gcd
from pathlib import Path


def zeros(r, c):
    return [[0] * c for _ in range(r)]


def identity(n):
    a = zeros(n, n)
    for i in range(n):
        a[i][i] = 1
    return a


def add(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def mul(a, b):
    out = zeros(len(a), len(b[0]))
    for i, row in enumerate(a):
        for k, v in enumerate(row):
            if v:
                for j, w in enumerate(b[k]):
                    if w:
                        out[i][j] += v * w
    return out


def matvec(a, v):
    return [sum(x*y for x, y in zip(row, v)) for row in a]


def kron(a, b):
    return [[a[i][j] * b[k][l]
             for j in range(len(a[0])) for l in range(len(b[0]))]
            for i in range(len(a)) for k in range(len(b))]


def tensor4(a):
    return kron(kron(kron(a, a), a), a)


def zero_matrix(a):
    return all(x == 0 for row in a for x in row)


def rank_mod(a, p):
    m = [[v % p for v in row] for row in a]
    r = 0
    for c in range(len(m[0])):
        pivot = next((i for i in range(r, len(m)) if m[i][c]), None)
        if pivot is None:
            continue
        m[r], m[pivot] = m[pivot], m[r]
        inv = pow(m[r][c], -1, p)
        m[r] = [(x*inv) % p for x in m[r]]
        for i in range(r+1, len(m)):
            fac = m[i][c]
            if fac:
                m[i] = [(x-fac*y) % p for x, y in zip(m[i], m[r])]
        r += 1
        if r == len(m):
            break
    return r


def unit_smith_then_rank_one(a):
    """Unimodular unit pivots, then an exactly checked rank <= 1 remainder.

    Each pivot consists only of a row/column interchange, a row sign, and
    integer elementary row/column operations. If the residual rank is one,
    its sole Smith invariant is the gcd of all residual entries. This avoids
    a rational nullspace or a modular-only torsion claim.
    """
    m = [row[:] for row in a]
    nr, nc = len(m), len(m[0])
    k = 0
    while k < min(nr, nc):
        pivot = None
        for i in range(k, nr):
            for j in range(k, nc):
                if abs(m[i][j]) == 1:
                    pivot = (i, j)
                    break
            if pivot:
                break
        if pivot is None:
            break
        i, j = pivot
        m[k], m[i] = m[i], m[k]
        if j != k:
            for row in m:
                row[k], row[j] = row[j], row[k]
        if m[k][k] == -1:
            m[k] = [-x for x in m[k]]
        prow = m[k]
        for i in range(k+1, nr):
            fac = m[i][k]
            if fac:
                for j in range(k+1, nc):
                    m[i][j] -= fac * prow[j]
                m[i][k] = 0
        # Column elimination changes only row k because the pivot column
        # has already been cleared and all earlier diagonal blocks split.
        for j in range(k+1, nc):
            m[k][j] = 0
        k += 1
    residual = [row[k:] for row in m[k:]]
    nonzero = next(((i,j,v) for i,row in enumerate(residual)
                    for j,v in enumerate(row) if v), None)
    if nonzero is None:
        return {"units": k, "nonunit_invariants": [],
                "zero_invariants": min(nr,nc)-k,
                "residual_rank_exact": 0}
    pi, pj, pivot = nonzero
    for i,row in enumerate(residual):
        for j,v in enumerate(row):
            assert pivot*v == residual[i][pj]*residual[pi][j], \
                "Residual matrix has rank > 1; extend the Smith routine."
    divisor = 0
    for row in residual:
        for v in row:
            divisor = gcd(divisor, v)
    divisor = abs(divisor)
    assert divisor > 1
    return {"units": k, "nonunit_invariants": [divisor],
            "zero_invariants": min(nr,nc)-k-1,
            "residual_rank_exact": 1}


def check_five_object_component():
    n=5
    d1=zeros(5,15)
    d2=zeros(15,10)
    B0=zeros(15,5)
    B1=zeros(10,15)
    for i in range(n):
        nxt=(i+1)%n
        x,y,z=i,5+i,10+i
        u,v=i,5+i
        d1[i][x]=1; d1[nxt][x]=-1
        d1[i][y]=-1; d1[nxt][y]=1
        d2[x][u]=1; d2[y][u]=1; d2[z][u]=-1
        d2[x][v]=1; d2[y][v]=1; d2[10+nxt][v]=-1
        B0[z][i]=1
        B1[u][x]=1; B1[v][x]=-1
        B1[u][y]=-1; B1[v][y]=1
    assert zero_matrix(mul(d1,d2))
    assert zero_matrix(mul(B1,B0))
    assert zero_matrix(add(mul(d2,B1),mul(B0,d1)))
    assert zero_matrix(mul(d1,B0))
    assert zero_matrix(mul(B1,d2))
    L=[1]*5+[0]*10
    Omega=[1]*5+[-1]*5
    Z=[0]*15; Z[10]=1
    assert matvec(d1,L)==[0]*5
    assert matvec(d1,Z)==[0]*5
    assert matvec(d2,Omega)==[0]*15
    assert matvec(B1,L)==Omega
    assert matvec(B1,Z)==[0]*10
    assert matvec(B0,[1,0,0,0,0])==Z
    sd1=unit_smith_then_rank_one(d1)
    sd2=unit_smith_then_rank_one(d2)
    assert sd1["units"]==4 and not sd1["nonunit_invariants"]
    assert sd2["units"]==9 and not sd2["nonunit_invariants"]
    return {"chain_ranks": [5,15,10], "Hochschild_degrees": [-3,-2,-1],
            "d1_smith":sd1,"d2_smith":sd2,
            "homology_ranks": [1,2,1],
            "B_on_homology": {"minus3_to_minus2":[1,0],
                               "minus2_to_minus1":[0,1]},
            "mixed_identities_exact":True,
            "coker_B_minus2_to_minus1":"0",
            "scope":"weight (1,1) of formal proper five-object category only"}



def check_pure_a_components():
    tau=zeros(5,5)
    for i in range(5):
        tau[(i+1)%5][i]=1
    p=identity(5)
    powers=[]
    for _ in range(5):
        powers.append(p)
        p=mul(p,tau)
    assert p==identity(5)
    N=zeros(5,5)
    for p in powers:
        N=add(N,p)
    d=[[int(i==j)-tau[i][j] for j in range(5)] for i in range(5)]
    assert N==[[1]*5 for _ in range(5)]
    assert zero_matrix(mul(d,N))
    assert zero_matrix(mul(N,d))
    smith=unit_smith_then_rank_one(d)
    assert smith['units']==4 and smith['zero_invariants']==1
    # Symbolic integer identities: b*N=N*b=0; N(e_0)=sum(e_i).
    # These prove b*(rN)=(rN)*b=0 and induced B=r for every integer r.
    assert matvec(N,[1,0,0,0,0])==[1]*5
    checks={}
    for r in (1,2,3,5,7):
        rotation_sum=zeros(5,5)
        for j in range(5*r):
            rotation_sum=add(rotation_sum,powers[j%5])
        B=[[r*v for v in row] for row in N]
        assert rotation_sum==B
        assert zero_matrix(mul(d,B)) and zero_matrix(mul(B,d))
        assert matvec(B,[1,0,0,0,0])==[r]*5
        checks[str(r)]={'degrees':[2*r-1,2*r],
                        'induced_B_multiplier':r,
                        'coker':f'Z/{r}' if r>1 else '0'}
    return {'ranks':[5,5], 'b':'1-tau', 'B':'r*(1+tau+tau^2+tau^3+tau^4)',
            'symbolic_mixed_identity_checked':True,
            'identity_on_coinvariant_to_invariant_for_norm':True,
            'for_all_positive_r':'coker B on this direct summand is Z/r',
            'finite_rotation_checks':checks,
            'scope':'proper five-object category; not full MF category'}


def check_tensor_norm():
    # Multiplication by g on Z[g]/(1+g+...+g^4), integrally isomorphic to I.
    C=[[0,0,0,-1],[1,0,0,-1],[0,1,0,-1],[0,0,1,-1]]
    powers=[identity(4)]
    for _ in range(5):
        powers.append(mul(powers[-1],C))
    assert powers[5]==identity(4)
    assert zero_matrix(add(add(add(add(powers[0],powers[1]),powers[2]),powers[3]),powers[4]))
    Tp=[tensor4(p) for p in powers[:5]]
    T=Tp[1]
    N=zeros(256,256)
    for p in Tp:
        N=add(N,p)
    D=[[T[i][j]-(i==j) for j in range(256)] for i in range(256)]
    assert zero_matrix(mul(D,N))
    assert zero_matrix(mul(N,D))
    snD=unit_smith_then_rank_one(D)
    snN=unit_smith_then_rank_one(N)
    assert snD=={"units":204,"nonunit_invariants":[],"zero_invariants":52,
                 "residual_rank_exact":0}
    assert snN=={"units":51,"nonunit_invariants":[5],"zero_invariants":204,
                 "residual_rank_exact":1}
    mod5={"T_minus_identity":rank_mod(D,5),"norm":rank_mod(N,5)}
    assert mod5=={"T_minus_identity":204,"norm":51}
    return {"lattice_rank":256,"order":5,"T_minus_identity_smith":snD,
            "norm_smith":snN,"ranks_mod5":mod5,
            "invariants_rank":52,"coinvariants_rank":52,
            "coinvariants_torsion":[],"induced_norm_coker":"Z/5",
            "scope":"augmentation tensor lattice; no full-MF Connes comparison asserted"}


def check_weight_inequality():
    # Finite checks accompany the symbolic proof; they are not its replacement.
    tested=0
    for m in range(20):
        for f in range(20):
            if m+f:
                k=3*m+12*f+2
                upper=2*m+5*f+2
                assert k>upper
                tested+=1
    return {"symbolic_difference":"m+7f",
            "nonzero_parameter_monomials_excluded":"all m,f >= 0 with m+f > 0",
            "finite_auxiliary_checks":tested}


def main():
    out={"five_object_mixed_component":check_five_object_component(),
         "pure_a_components":check_pure_a_components(),
         "augmentation_tensor_norm":check_tensor_norm(),
         "universal_weight_inequality":check_weight_inequality(),
         "full_MF_HH_minus1_proved":False,
         "full_MF_Connes_coker_proved":False}
    destination=Path(__file__).with_name('integral_mixed_exact.json')
    destination.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps(out,indent=2,ensure_ascii=False))
    print('Saved:',destination)

if __name__=='__main__':
    main()
