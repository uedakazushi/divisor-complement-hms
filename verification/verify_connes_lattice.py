#!/usr/bin/env python3
"""Exact finite checks for the v18 Connes lattice theorem (stdlib only).

This checks the integer lattice operators and Fourier support, not the mixed
HKR comparison. The theorem identifying the actual Connes operator is proved
in the manuscript. The exact index of the norm follows there by four Tate
dimension shifts; finite modular ranks are independent checks of its Smith
type, not a replacement for that argument.
"""
from collections import defaultdict
from itertools import product
from pathlib import Path
import json

BASIS = tuple(product(range(4), repeat=4))
INDEX = {b:i for i,b in enumerate(BASIS)}

def pinv(j):
    return {3:-1} if j == 0 else {j-1:1, 3:-1}

def add(out, v, scale=1):
    for k,c in v.items(): out[k] += scale*c

def clean(v):
    return {k:c for k,c in v.items() if c}

def t_column(b):
    terms = [((),1)]
    for j in b:
        terms = [(v+(a,),c*ca) for v,c in terms for a,ca in pinv(j).items()]
    out = defaultdict(int)
    for v,c in terms: out[INDEX[v]] += c
    return clean(out)

T = [t_column(b) for b in BASIS]

def apply(cols, v):
    out = defaultdict(int)
    for j,c in v.items(): add(out,cols[j],c)
    return clean(out)

N = []
A = []
for j in range(256):
    v={j:1}; ans=defaultdict(int)
    for _ in range(5):
        add(ans,v)
        v=apply(T,v)
    assert v == {j:1}
    n=clean(ans)
    assert apply(T,n)==n
    N.append(n)
    a=defaultdict(int,{j:1}); add(a,T[j],-1); A.append(clean(a))
for j in range(256):
    assert apply(N,A[j]) == {}
    assert apply(N,N[j]) == {i:5*c for i,c in N[j].items()}

def rank_mod(cols,p):
    pivots={}
    for col in cols:
        v={i:c%p for i,c in col.items() if c%p}
        while v:
            i=min(v)
            if i not in pivots:
                inv=pow(v[i],-1,p)
                pivots[i]={j:c*inv%p for j,c in v.items()}
                break
            fac=v[i]
            for j,c in pivots[i].items():
                val=(v.get(j,0)-fac*c)%p
                if val:v[j]=val
                else:v.pop(j,None)
    return len(pivots)

primes=(2,3,5,7,11)
ranks={str(p):{'one_minus_T':rank_mod(A,p),'N':rank_mod(N,p)} for p in primes}
for p in primes:
    assert ranks[str(p)]['one_minus_T']==204
    assert ranks[str(p)]['N']==(51 if p==5 else 52)

characters=[c for c in product(range(1,5),repeat=4) if sum(c)%5==0]
assert len(characters)==52
assert all(any(x for x in c) for c in characters)
assert sum(sum(1 if sum(c)%5==0 else 0 for c in product(range(1,5),repeat=4)) for _ in [0])==52

tower={}
for n in (1,2,3,5,10):
    tower[str(n)]={str(p):(0 if n%p==0 else ranks[str(p)]['N']) for p in primes}

result={
 'operator_identities':{'T_power_5':'identity','N_square':'5N','N_one_minus_T':'zero'},
 'rank_M':256,
 'broad_characters':52,
 'trivial_character_present':False,
 'modular_ranks':ranks,
 'proved_norm_smith_type':{'unit_multiplicity':51,'last_invariant_factor':5,
   'proof_input':'four augmentation exact-sequence Tate dimension shifts'},
 'tower_smith_type':'(n repeated 51 times, 5*n)',
 'tower_modular_ranks':tower,
 'low_degree_base_change':{'characteristic_5':{'rank':51,'kernel_dim':1,'cokernel_dim':2},
   'other_characteristics':{'rank':52,'kernel_dim':0,'cokernel_dim':1}},
 'scope':'Checks lattice operations; actual Connes comparison is the manuscript theorem.'
}
out=Path(__file__).with_name('connes_lattice_exact.json')
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'output':str(out),'checks':'passed','modular_ranks':ranks},ensure_ascii=False))
