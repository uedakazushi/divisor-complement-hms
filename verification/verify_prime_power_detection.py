#!/usr/bin/env python3
"""Finite checks for the proved prime-power visibility lemma, not a calculation of actual MF d_2."""
import json
from math import gcd
from pathlib import Path

def v5(j):
    s=0
    while j%5==0:
        j//=5;s+=1
    return s

cases=[]
count=0
for j in range(1,251):
    s=v5(j)
    for r in range(1,6):
        modulus=5**r
        target_order=gcd(5*j,modulus)
        images=[(c*j)%target_order for c in range(5)]
        assert len(set(images)) == (1 if r<=s else 5)
        for c in range(5):
            # Changes of the first bar lift add B(e)=5j f.
            for boundary in [-7,-1,0,1,8]:
                t=(c*j+boundary*5*j)%modulus
                if r==s+1:
                    assert t%(5**s)==0
                    recovered=(t//(5**s))*pow(j//(5**s),-1,5)%5
                    assert recovered==c
                count+=1
        if j in [1,2,5,10,25,125] and r<=4:
            cases.append(dict(j=j,valuation=s,r=r,target_order=target_order,images=images))

# Strict mixed witness in basis (v,a,h,e,f): b(h)=a;
# B(v)=a, B(h)=-cj f, B(e)=5j f. This gives d2(v)=cj f.
def matmul(a,b):
    n=len(a)
    return [[sum(a[i][k]*b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
for j in [1,2,5,10,25,125]:
    for c in range(5):
        b=[[0]*5 for _ in range(5)]; B=[[0]*5 for _ in range(5)]
        b[1][2]=1
        B[1][0]=1;B[4][2]=-c*j;B[4][3]=5*j
        bb=matmul(b,b);BB=matmul(B,B);bB=matmul(b,B);Bb=matmul(B,b)
        assert not any(x for row in bb+BB for x in row)
        assert all(bB[i][k]+Bb[i][k]==0 for i in range(5) for k in range(5))
        # D(v-u h)=u² c j f exactly.
        assert B[1][0]-b[1][2]==0 and -B[4][2]==c*j

out={'status':'passed','scope':'Prime-power visibility and strict toy witnesses; no actual MF coefficient computed',
     'lattice_cases':1250,'representative_checks':count,'strict_mixed_cases':30,
     'selected_examples':cases}
path=Path(__file__).with_suffix('.json');path.write_text(json.dumps(out,indent=2))
print(json.dumps({k:v for k,v in out.items() if k!='selected_examples'},indent=2))
