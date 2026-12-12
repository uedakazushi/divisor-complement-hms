#!/usr/bin/env python3
"""Integral character-cover HH complex: finite Fermat perturbation calculation.

This is a research computation, not by itself a proof of the comparison with
ordinary Hochschild chains. All arithmetic here is exact over Z.
"""
from __future__ import annotations

from collections import defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
import argparse
import json
import time

DIGITS = tuple(product(range(5), repeat=4))
INDEX = {v: i for i, v in enumerate(DIGITS)}
ZERO = (0, 0, 0, 0)
PGEN = ((4, 4, 4, 4), (1, 0, 0, 0), (0, 1, 0, 0),
        (0, 0, 1, 0), (0, 0, 0, 1))
PREFIX = [ZERO]
for p in PGEN[:-1]:
    PREFIX.append(tuple((a+b) % 5 for a,b in zip(PREFIX[-1], p)))


def cleaned(v):
    return {s: c for s, c in v.items() if c}


def addto(out, vec, coefficient=1):
    for s, c in vec.items():
        out[s] += coefficient*c


@lru_cache(maxsize=None)
def shifted(lam, delta):
    return INDEX[tuple((a+b) % 5 for a,b in zip(DIGITS[lam], delta))]


def sign_at(mask, i):
    return -1 if (mask & ((1 << i)-1)).bit_count() % 2 else 1


def apply_op(vec, op):
    out = defaultdict(int)
    for state, c in vec.items():
        addto(out, op(state), c)
    return cleaned(out)


def full_degree(state):
    A, mask, _ = state
    assert sum(A) % 5 == 0
    return mask.bit_count() - 2*(sum(A)//5)


def perturb_state(state):
    """x0(1-P0)iota0 plus the ordered mixed-potential exterior term."""
    A, mask, lam = state
    out = defaultdict(int)
    if mask & 1:
        out[(A, mask ^ 1, lam)] += 1
        out[(A, mask ^ 1, shifted(lam, PGEN[0]))] -= 1
    A1 = tuple(a+1 for a in A)
    for i in range(5):
        if not mask & (1 << i):
            out[(A1, mask | (1 << i), shifted(lam, PREFIX[i]))] += sign_at(mask, i)
    return cleaned(out)


def fermat_state(state):
    """The four exact periodic resolutions, including xi(1-Pi)iota_i."""
    A, mask, lam = state
    out = defaultdict(int)
    for i in range(1, 5):
        sg = sign_at(mask, i)
        if mask & (1 << i):
            out[(A, mask ^ (1 << i), lam)] += sg
            out[(A, mask ^ (1 << i), shifted(lam, PGEN[i]))] -= sg
        else:
            A1 = list(A); A1[i] += 5; A1 = tuple(A1)
            for t in range(5):
                delta = tuple(t*x % 5 for x in PGEN[i])
                out[(A1, mask | (1 << i), shifted(lam, delta))] += sg
    return cleaned(out)


@lru_cache(maxsize=100000)
def h_state(state):
    """Tensor contraction h=sum (ip)_{<i} h_i, in integral bases."""
    A, mask, lam = state
    r = A[0] % 5
    ds = DIGITS[lam]
    out = defaultdict(int)
    for i in range(1, 5):
        # All earlier factors must survive their projection to the head.
        prefix_options = [(list(ds), 1)]
        possible = True
        for j in range(1, i):
            bit = bool(mask & (1 << j))
            if r == 0:
                if A[j] != 0 or bit or ds[j-1] == 4:
                    possible = False; break
                opts = ((ds[j-1], 1), (4, -1))
            else:
                if A[j] != r or not bit or ds[j-1] != 4:
                    possible = False; break
                opts = tuple((a, 1) for a in range(5))
            new = []
            for v, c in prefix_options:
                for a, ca in opts:
                    vv = v.copy(); vv[j-1] = a
                    new.append((vv, c*ca))
            prefix_options = new
        if not possible:
            continue
        sg = sign_at(mask, i)
        if mask & (1 << i):
            # h_N: odd level k to even level k-1, except the r>0 head.
            if ds[i-1] != 4 or (r > 0 and A[i] == r):
                continue
            assert A[i] >= 5
            A1 = list(A); A1[i] -= 5; A1 = tuple(A1)
            for v, c in prefix_options:
                v[i-1] = 4
                out[(A1, mask ^ (1 << i), INDEX[tuple(v)])] += sg*c
        else:
            # h_(1-P): even level to odd level, except the r=0 head.
            if r == 0 and A[i] == 0:
                continue
            for v, c in prefix_options:
                for a in range(ds[i-1], 4):
                    vv = v.copy(); vv[i-1] = a
                    out[(A, mask | (1 << i), INDEX[tuple(vv)])] += sg*c
    return cleaned(out)


def project_state(state):
    A, mask, lam = state
    r = A[0] % 5
    k = (A[0]-r)//5
    eps = mask & 1
    ds = DIGITS[lam]
    if r == 0:
        if mask & 30 or any(A[i] for i in range(1, 5)) or 4 in ds:
            return {}
        m = 0
        for a in ds:
            m = 4*m+a
        return {(r, k, eps, m): 1}
    if mask & 30 != 30 or any(A[i] != r for i in range(1, 5)) or ds != (4,4,4,4):
        return {}
    return {(r, k, eps, 0): 1}


def include_state(head):
    r, k, eps, m = head
    A = (r+5*k, r, r, r, r)
    mask = eps | (30 if r else 0)
    if r:
        return {(A, mask, lam): 1 for lam in range(625)}
    ds = []
    mm = m
    for _ in range(4):
        ds.append(mm % 4); mm //= 4
    ds.reverse()
    out = {}
    for bits in product(range(2), repeat=4):
        dd = tuple(4 if b else a for a,b in zip(ds,bits))
        out[(A, mask, INDEX[dd])] = (-1)**sum(bits)
    return out


def basis(degree):
    out = []
    for r in range(5):
        for eps in range(2):
            numerator = (eps if r == 0 else 4+eps-2*r)-degree
            if numerator < 0 or numerator % 2:
                continue
            k = numerator//2
            if r == 0 and eps == 1 and k == 0:
                continue
            out.extend((r,k,eps,m) for m in range(256 if r == 0 else 1))
    return out


def transfer_column(head, stats=None):
    vec = include_state(head)
    ans = defaultdict(int)
    iterations = 0
    peak = len(vec)
    while vec:
        delta = apply_op(vec, perturb_state)
        addto(ans, apply_op(delta, project_state))
        nxt = apply_op(delta, h_state)
        vec = {s: -c for s,c in nxt.items()}
        peak = max(peak, len(delta), len(vec))
        iterations += 1
        if iterations > 80:
            raise RuntimeError('local nilpotence bound exceeded')
    if stats is not None:
        stats['max_iterations'] = max(stats.get('max_iterations', 0), iterations)
        stats['max_column_states'] = max(stats.get('max_column_states', 0), peak)
    return cleaned(ans)


def matrix(degree, progress=False):
    src, dst = basis(degree), basis(degree-1)
    indices = {s:i for i,s in enumerate(dst)}
    columns = []
    stats = {}
    started = time.monotonic()
    for i,s in enumerate(src):
        col = transfer_column(s, stats)
        assert all(t in indices for t in col), (degree,s,col)
        columns.append({indices[t]:c for t,c in col.items()})
        if progress and (i % 32 == 0 or i+1 == len(src)):
            print(json.dumps({'degree':degree,'column':i+1,'of':len(src),
                              'seconds':round(time.monotonic()-started,2),**stats}), flush=True)
    return {'degree':degree,'source':src,'target':dst,'columns':columns,'stats':stats}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--degree',type=int,nargs='+',default=[0,-1,-2])
    ap.add_argument('--single',type=int)
    ap.add_argument('--output',default=str(Path(__file__).with_name('v17_integral_hh_matrices.json')))
    args = ap.parse_args()
    if args.single is not None:
        for degree in args.degree:
            b=basis(degree); stats={}
            c=transfer_column(b[args.single],stats)
            print(json.dumps({'source':b[args.single],'column':list(c.items()),'stats':stats}))
        return
    data={str(j):matrix(j,True) for j in args.degree}
    Path(args.output).write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({'output':args.output,'degrees':args.degree}),flush=True)


if __name__ == '__main__':
    main()
