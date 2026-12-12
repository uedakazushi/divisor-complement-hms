#!/usr/bin/env python3
"""Exact global fan and SNC combinatorics for the sextic weight-two boundary.

Python standard library only; no discovery code or previous work directory
is imported. Keep this file beside sextic_weight2_fan_exact.json.
"""
import itertools
import json
from collections import Counter
from fractions import Fraction as Q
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
            for f in itertools.combinations(cell,size)}


def main():
    data=json.loads(Path(__file__).with_name("sextic_weight2_fan_exact.json").read_text())
    weights=(2,1,1,1,1)
    assert data["weights"]==list(weights) and data["degree"]==6
    points=[tuple(p) for p in data["points"]]
    expected=[p for p in itertools.product(range(7),repeat=5)
              if sum(p)==6 and min(p)==0 and p[0]%2==0]
    assert points==expected and len(points)==129
    heights=data["height"]
    assert len(heights)==len(data["perturbation"])==len(points)
    for p,h,epsilon in zip(points,heights,data["perturbation"]):
        assert 0<=epsilon<100
        primary=-100000000 if p[0]==0 and min(p[1:])>0 else 0
        assert h==primary+10000*sum(k*k for k in p)+epsilon
    all_tetrahedra=[]
    for missing,facet in enumerate(data["facets"]):
        assert facet["missing_coordinate"]==missing
        axes=[j for j in range(5) if j!=missing]
        indices=[i for i,p in enumerate(points) if p[missing]==0]
        xyz={i:tuple(points[i][j]//weights[j] for j in axes[:3]) for i in indices}
        tetrahedra=[tuple(t) for t in facet["tetrahedra"]]
        supports=facet["supports"]
        assert len(tetrahedra)==len(supports)==108*weights[missing]
        assert len(set(tetrahedra))==len(tetrahedra)
        minimum_gap=None
        for tetrahedron,support in zip(tetrahedra,supports):
            assert len(set(tetrahedron))==4 and set(tetrahedron)<=set(indices)
            assert abs(det4([list(xyz[i])+[1] for i in tetrahedron]))==1
            num=support["numerator"]; den=support["denominator"]
            assert den>0 and len(num)==4
            for i in indices:
                gap=heights[i]*den-num[3]-sum(num[j]*xyz[i][j] for j in range(3))
                if i in tetrahedron:
                    assert gap==0
                else:
                    assert gap>0
                    minimum_gap=gap if minimum_gap is None else min(minimum_gap,gap)
        assert minimum_gap==facet["minimum_numerator_gap"]
        # Strict supports give disjoint interiors, and normalized facet volume
        # is 6^3/(product(weights)/weights[missing]) = 108*weights[missing].
        all_tetrahedra.append(tetrahedra)
        print(f"Facet {missing}: {len(tetrahedra)} unit cones, minimum gap {minimum_gap}.")
    assert sum(map(len,all_tetrahedra))==648
    assert set().union(*(set(t) for ts in all_tetrahedra for t in ts))==set(range(129))
    for a,b in itertools.combinations(range(5),2):
        common={i for i,p in enumerate(points) if p[a]==p[b]==0}
        fa={t for t in faces(all_tetrahedra[a],3) if set(t)<=common}
        fb={t for t in faces(all_tetrahedra[b],3) if set(t)<=common}
        assert fa==fb and len(fa)==18*weights[a]*weights[b]

    inside={i for i,p in enumerate(points) if p[0]==0 and min(p[1:])>0}
    assert len(inside)==10
    inner=[t for t in all_tetrahedra[0] if set(t)<=inside]
    assert len(inner)==8
    coordinate_id={tuple(points[i][j]-1 for j in range(1,5)):i for i in inside}
    vertex=[coordinate_id[tuple(2*int(i==j) for j in range(4))] for i in range(4)]
    def midpoint(i,j):
        return coordinate_id[tuple(int(k==i)+int(k==j) for k in range(4))]
    ordinary=[tuple(sorted([vertex[i]]+[midpoint(i,j) for j in range(4) if j!=i]))
              for i in range(4)]
    diagonal=[midpoint(0,1),midpoint(2,3)]
    equator=[midpoint(0,2),midpoint(0,3),midpoint(1,3),midpoint(1,2)]
    ordinary.extend(tuple(sorted(diagonal+[equator[i],equator[(i+1)%4]]))
                    for i in range(4))
    assert set(inner)==set(ordinary)
    chambers=Counter()
    outer_quad=[]
    for tetrahedron in all_tetrahedra[0]:
        if set(tetrahedron)<=inside:
            continue
        rows=[points[i][1:] for i in tetrahedron]
        choices=[j for j in range(4) if all(row[j]==min(*row,1) for row in rows)]
        assert len(choices)==1
        j=choices[0]; chambers[j]+=1
        internal=tuple(sorted(set(tetrahedron)&inside))
        if len(internal)==3:
            external=next(iter(set(tetrahedron)-inside))
            assert points[external][j+1]==0
            assert all(points[i][j+1]==1 for i in internal)
            # Only product and q_j survive on this three-component orbit.
            for other in range(4):
                if other!=j:
                    assert any(points[i][other+1]>1 for i in internal)
            outer_quad.append(internal)
    assert chambers==Counter({0:52,1:52,2:52,3:52})
    incidence=Counter(tuple(sorted(f)) for t in inner for f in itertools.combinations(t,3))
    boundary={f for f,n in incidence.items() if n==1}
    assert len(boundary)==16 and set(outer_quad)==boundary and len(outer_quad)==16
    strict=129
    dual=inner+[tuple(sorted((strict,*f))) for f in boundary]
    assert [len(faces(dual,k)) for k in range(1,5)]==[11,35,48,24]

    # Valuation comparison with the pre-existing quadratic semistable model.
    # z_j=+/-u*q_j/P, u^2=s/P. On an interior divisor ord(s)=ord(P)=1.
    mapped={i:tuple(Q(points[i][j]-1) for j in range(1,5)) for i in inside}
    assert set(mapped.values())==set(coordinate_id)
    mapped[strict]=(Q(1,2),)*4
    for i,v in mapped.items():
        assert sum(v)==2
        # Old normalized coarse lattice: all coordinates integral or all half
        # integral, with even integral sum.
        assert all(x.denominator==1 for x in v) or all(x.denominator==2 for x in v)
    for tetrahedron in dual:
        # For the ordinary ball the lattice covolume is 2; for the orbifold
        # ball it is 1. This is precisely the old 8/16 construction.
        determinant=abs(det4([mapped[i] for i in tetrahedron]))
        assert determinant==(1 if strict in tetrahedron else 2)
    print("All ten common faces agree; all 129 rays are used.")
    print("Newton chambers: 8 central plus 52+52+52+52 outside.")
    print("Central subdivision is the old ordinary 2Delta3 triangulation (01|23).")
    print("Strict component cones its 16 boundary triangles; SNC dual f=(11,35,48,24).")
    print("All eleven valuations and all 8+16 deepest cones match quadratic base change.")
    print("VERIFIED sextic weight-two-boundary global crepant SNC fan.")


if __name__=="__main__":
    main()
