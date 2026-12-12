#!/usr/bin/env python3
"""Exact projective crepant fan and SNC central combinatorics for the
weight-four boundary of the double octic. Python standard library only.
The accompanying JSON is a finite certificate, not an imported solver.
"""
import itertools
import json
from collections import Counter
from pathlib import Path


def det3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def det4(a):
    return sum((-1)**j*a[0][j]*det3([[a[i][k] for k in range(4) if k!=j]
                                    for i in range(1,4)]) for j in range(4))


def faces(cells, size):
    return {tuple(sorted(f)) for cell in cells
            for f in itertools.combinations(cell, size)}


def main():
    data=json.loads(Path(__file__).with_name('octic_weight4_fan_exact.json').read_text())
    weights=(4,1,1,1,1)
    assert data['weights']==list(weights) and data['degree']==8
    points=[tuple(p) for p in data['points']]
    expected=[p for p in itertools.product(range(9),repeat=5)
              if sum(p)==8 and min(p)==0 and p[0]%4==0]
    assert points==expected and len(points)==200
    heights=data['height']
    inside={i for i,p in enumerate(points) if p[0]==0 and min(p[1:])>0}
    assert len(inside)==35
    assert len(heights)==len(data['perturbation'])==len(points)
    for i,(p,h,eps) in enumerate(zip(points,heights,data['perturbation'])):
        assert 0<=eps<1000
        assert h==(-100000000 if i in inside else 0)+10000*sum(k*k for k in p)+eps
    all_tetrahedra=[]
    for missing,facet in enumerate(data['facets']):
        assert facet['missing_coordinate']==missing
        axes=[j for j in range(5) if j!=missing]
        indices=[i for i,p in enumerate(points) if p[missing]==0]
        xyz={i:tuple(points[i][j]//weights[j] for j in axes[:3]) for i in indices}
        tetrahedra=[tuple(t) for t in facet['tetrahedra']]
        supports=facet['supports']
        assert len(tetrahedra)==len(supports)==128*weights[missing]
        assert len(set(tetrahedra))==len(tetrahedra)
        minimum_gap=None
        for tet,support in zip(tetrahedra,supports):
            assert len(set(tet))==4 and set(tet)<=set(indices)
            assert abs(det4([list(xyz[i])+[1] for i in tet]))==1
            num=support['numerator'];den=support['denominator']
            assert den>0 and len(num)==4
            for i in indices:
                gap=heights[i]*den-num[3]-sum(num[j]*xyz[i][j] for j in range(3))
                if i in tet:
                    assert gap==0
                else:
                    assert gap>0
                    minimum_gap=gap if minimum_gap is None else min(minimum_gap,gap)
        assert minimum_gap==facet['minimum_numerator_gap']
        all_tetrahedra.append(tetrahedra)
        print(f'Facet {missing}: {len(tetrahedra)} basic cones; minimum exact support gap {minimum_gap}.')
    assert sum(map(len,all_tetrahedra))==1024
    assert set().union(*(set(t) for ts in all_tetrahedra for t in ts))==set(range(200))
    for a,b in itertools.combinations(range(5),2):
        common={i for i,p in enumerate(points) if p[a]==p[b]==0}
        fa={t for t in faces(all_tetrahedra[a],3) if set(t)<=common}
        fb={t for t in faces(all_tetrahedra[b],3) if set(t)<=common}
        assert fa==fb and len(fa)==16*weights[a]*weights[b]
    inner=[t for t in all_tetrahedra[0] if set(t)<=inside]
    assert len(inner)==64
    # These points, after translating by (1,1,1,1), are every lattice point
    # of 4Delta3. Strict lower supports, volume and boundary give a ball.
    assert {tuple(points[i][j]-1 for j in range(1,5)) for i in inside}=={
        p for p in itertools.product(range(5),repeat=4) if sum(p)==4}
    chambers=Counter();outer_quad=[]
    for tet in all_tetrahedra[0]:
        if set(tet)<=inside:continue
        rows=[points[i][1:] for i in tet]
        choices=[j for j in range(4) if all(row[j]==min(*row,1) for row in rows)]
        assert len(choices)==1
        j=choices[0];chambers[j]+=1
        internal=tuple(sorted(set(tet)&inside))
        if len(internal)==3:
            external=next(iter(set(tet)-inside))
            assert points[external][j+1]==0
            assert all(points[i][j+1]==1 for i in internal)
            for other in range(4):
                if other!=j:
                    assert any(points[i][other+1]>1 for i in internal)
            outer_quad.append(internal)
    assert chambers==Counter({0:112,1:112,2:112,3:112})
    incidence=Counter(tuple(sorted(f)) for t in inner for f in itertools.combinations(t,3))
    assert set(incidence.values())=={1,2}
    boundary={f for f,n in incidence.items() if n==1}
    assert len(boundary)==64 and set(outer_quad)==boundary and len(outer_quad)==64
    for f in boundary:
        assert sum(all(points[i][j]==1 for i in f) for j in range(1,5))==1
    strict=200
    dual=inner+[tuple(sorted((strict,*f))) for f in boundary]
    fvector=[len(faces(dual,k)) for k in range(1,5)]
    assert fvector==[36,164,256,128]
    assert set(Counter(tuple(sorted(f)) for t in dual for f in itertools.combinations(t,3)).values())=={2}
    assert 36-164+256-128==0
    print('All 200 rays occur; all ten shared facet subdivisions agree.')
    print('Newton chambers: 64 central plus four chambers of 112 basic cones.')
    print('The central 4Delta3 ball has 64 boundary triangles; coning its boundary gives PL S^3.')
    print('Central fiber: 35 exceptional components plus strict transform; f=(36,164,256,128).')
    print('Expected Kummer highest monodromy: 4^3 * 2 = 128.')
    print('VERIFIED octic weight-four-boundary projective crepant SNC fan.')


if __name__=='__main__':
    main()
