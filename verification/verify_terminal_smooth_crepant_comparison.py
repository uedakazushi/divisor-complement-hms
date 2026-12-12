#!/usr/bin/env python3
"""Exact example: terminal Q-factorial toric fourfold versus smooth K-model.

Keep beside both sextic_*_fan_exact.json files and verify_sextic_weight2_fan.py.
No other work directory or nonstandard package is used.
"""
import itertools
import json
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path

from verify_sextic_weight2_fan import det4


def check(data,weights):
    points=[tuple(p) for p in data["points"]]
    assert points==[p for p in itertools.product(range(7),repeat=5)
                    if sum(p)==6 and min(p)==0
                    and all(p[i]%weights[i]==0 for i in range(5))]
    heights=data["height"]
    volumes=[]
    all_tetrahedra=[]
    for missing,facet in enumerate(data["facets"]):
        assert facet["missing_coordinate"]==missing
        indices=[i for i,p in enumerate(points) if p[missing]==0]
        axes=[j for j in range(5) if j!=missing]
        xyz={i:tuple(points[i][j]//weights[j] for j in axes[:3]) for i in indices}
        local_volumes=[]
        tets=[tuple(t) for t in facet["tetrahedra"]]
        assert len(tets)==len(set(tets))==len(facet["supports"])
        for tet,support in zip(tets,facet["supports"]):
            assert len(set(tet))==4 and set(tet)<=set(indices)
            volume=abs(det4([list(xyz[i])+[1] for i in tet]))
            assert volume>0
            local_volumes.append(volume)
            num=support["numerator"]; den=support["denominator"]
            assert den>0
            for i in indices:
                gap=heights[i]*den-num[3]-sum(num[j]*xyz[i][j] for j in range(3))
                assert (gap==0 if i in tet else gap>0)
        assert sum(local_volumes)==108*weights[missing]
        volumes.extend(local_volumes)
        all_tetrahedra.append(tets)
    assert set().union(*(set(t) for ts in all_tetrahedra for t in ts))==set(range(129))
    for a,b in itertools.combinations(range(5),2):
        common={i for i,p in enumerate(points) if p[a]==p[b]==0}
        def tris(facet):
            return {tuple(sorted(t)) for tet in all_tetrahedra[facet]
                    for t in itertools.combinations(tet,3) if set(t)<=common}
        assert tris(a)==tris(b)
    return Counter(volumes)


def main():
    here=Path(__file__).parent
    old=json.loads((here/"sextic_stack_triangulation_exact.json").read_text())
    new=json.loads((here/"sextic_weight2_fan_exact.json").read_text())
    assert check(old,(1,2,1,1,1))==Counter({1:646,2:1})
    assert check(new,(2,1,1,1,1))==Counter({1:648})
    reordered={(p[1],p[0],p[2],p[3],p[4]) for p in old["points"]}
    assert reordered==set(map(tuple,new["points"]))
    # Old heavy coordinate axis -> new heavy fan ray; other axes remain light.
    matrix=[[Q(-1,2),0,0,0],[Q(-1,2),1,0,0],
            [Q(-1,2),0,1,0],[Q(-1,2),0,0,1]]
    assert det4(matrix)==Q(-1,2)
    def mul(v):
        return tuple(sum(matrix[i][j]*v[j] for j in range(4)) for i in range(4))
    def new_lattice(v):
        return all((6*x).denominator==1 for x in v) and sum(v).denominator==1
    old_cosets=[tuple(Q(k,6) for k in ks)
                for ks in itertools.product(range(6),repeat=4)
                if ks[0]%2==0 and sum(ks)%6==0]
    new_cosets=[ks for ks in itertools.product(range(6),repeat=4) if sum(ks)%6==0]
    assert len(old_cosets)==108 and len(new_cosets)==216
    assert all(new_lattice(mul(v)) for v in old_cosets)
    assert all(new_lattice(mul(tuple(Q(int(i==j)) for j in range(4)))) for i in range(4))
    assert abs(det4(matrix))*Q(1,108)==Q(1,216)  # inclusion + covolume equality
    old_rays=[(-2,-1,-1,-1),(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]
    new_rays=[(Q(-1,2),)*4,(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]
    permutation=(1,0,2,3,4)
    for i in range(5):
        assert mul(old_rays[i])==new_rays[permutation[i]]
    for p in old["points"]:
        v=tuple(sum(Q(p[i],6)*old_rays[i][j] for i in range(5)) for j in range(4))
        reordered=(p[1],p[0],p[2],p[3],p[4])
        w=tuple(sum(Q(reordered[i],6)*new_rays[i][j] for i in range(5)) for j in range(4))
        assert mul(v)==w
    # Same rays do not imply equal restrictions to all proper cones.  This
    # records the exact scope of the comparison of resolved generic pencils.
    old_points=[(p[1],p[0],p[2],p[3],p[4]) for p in old["points"]]
    new_points=list(map(tuple,new["points"]))
    old_tets={permutation[i]:[tuple(old_points[j] for j in tet)
                             for tet in facet["tetrahedra"]]
              for i,facet in enumerate(old["facets"])}
    new_tets={i:[tuple(new_points[j] for j in tet)
                 for tet in facet["tetrahedra"]]
              for i,facet in enumerate(new["facets"])}
    face_differences={}
    for a,b in itertools.combinations(range(5),2):
        def triangles(tets):
            return {tuple(sorted(t)) for tet in tets[a]
                    for t in itertools.combinations(tet,3)
                    if all(p[a]==p[b]==0 for p in t)}
        face_differences[a,b]=len(triangles(old_tets)^triangles(new_tets))
    assert face_differences=={(0,1):0,(0,2):0,(0,3):0,(0,4):0,
                             (1,2):12,(1,3):16,(1,4):24,
                             (2,3):12,(2,4):8,(3,4):12}
    # The old unique nonbasic cone has scalar half-sum lattice generator.
    central=[(6,0,0,0),(2,2,1,1),(2,1,2,1),(2,1,1,2)]
    half_sum=tuple(sum(Q(p[j],12) for p in central) for j in range(4))
    assert half_sum==(Q(1),Q(1,3),Q(1,3),Q(1,3))
    assert (3*half_sum[0]).denominator==1
    assert all((6*x).denominator==1 for x in half_sum[1:])
    assert sum(half_sum).denominator==1
    assert sum((Q(1,2),)*4)==2  # age two; no fixed proper coordinate face
    print("Old: 129 rays, 647 cones, volumes 646*1 + 1*2.")
    print("New: same 129 rays, 648 cones, all volume one.")
    print("Coordinate map determinant -1/2; old covolume 1/108 -> new 1/216.")
    print("The map is a lattice isomorphism and identifies all five base rays.")
    print("Both strict coherent fans are projective crepant over the same coarse P.")
    print("Shared 2-faces: 4 identical, 6 different; no fixed-resolution")
    print("generic-family isomorphism is asserted from this comparison.")
    print("VERIFIED: one isolated terminal scalar mu_2 point can disappear under")
    print("a different smooth crepant birational model (not a resolution morphism).")


if __name__=="__main__":
    main()
