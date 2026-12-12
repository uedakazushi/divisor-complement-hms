#!/usr/bin/env python3
"""Exact, dependency-free checks for the finite ordinary mixed packets of v17.

This script does not compute the full MF category.  It verifies the explicit
strict integral models, the polynomial cyclic contraction, and finite u^4 jets.
"""
from collections import defaultdict
from fractions import Fraction
from math import gcd
from pathlib import Path
import json

# Polynomials in m,a,u, represented by exponent tuples and integer coefficients.
ZERO = {}
ONE = {(0, 0, 0): 1}
M = {(1, 0, 0): 1}
AA = {(0, 1, 0): 1}
U = {(0, 0, 1): 1}

def padd(*args):
    out = defaultdict(int)
    for p in args:
        for e, c in p.items():
            out[e] += c
    return {e: c for e, c in out.items() if c}

def pscale(p, n):
    return {e: n*c for e, c in p.items() if n*c}

def pmul(p, q):
    out = defaultdict(int)
    for e, c in p.items():
        for f, d in q.items():
            out[tuple(x+y for x, y in zip(e, f))] += c*d
    return {e: c for e, c in out.items() if c}

def vadd(*args):
    out = {}
    for v in args:
        for name, p in v.items():
            out[name] = padd(out.get(name, ZERO), p)
    return {name: p for name, p in out.items() if p}

def vscale(v, p):
    return {name: q for name, c in v.items() if (q := pmul(c, p))}

def unit(name):
    return {name: ONE}

def apply(op, v):
    return vadd(*(vscale(op.get(name, {}), c) for name, c in v.items()))

degrees = {f'A{i}': -2 for i in range(51)}
degrees.update({f'V{i}': -1 for i in range(51)})
degrees.update(A=-2, e=-1, x=-1, z=-6, t1=-5, y1=-4, t2=-3, y2=-2)
b = {'y1': unit('t1'), 'y2': unit('t2')}
B = {f'A{i}': unit(f'V{i}') for i in range(51)}
B.update(A={'e': pscale(ONE, 5)}, z=unit('t1'), y1=unit('t2'),
         y2={'e': AA, 'x': M})
h = {'t1': unit('y1'), 't2': unit('y2')}
H = [name for name in degrees if name not in {'t1', 'y1', 't2', 'y2'}]
project = {name: unit(name) for name in H}
checks = 0
for name in degrees:
    v = unit(name)
    assert apply(b, apply(b, v)) == {}
    assert apply(B, apply(B, v)) == {}
    assert vadd(apply(b, apply(B, v)), apply(B, apply(b, v))) == {}
    assert vadd(apply(b, apply(h, v)), apply(h, apply(b, v)), apply(project, v)) == v
    checks += 4

# Exact transfer; only delta_1 and delta_3 can survive.
for name in H:
    w = unit(name)
    for arity in range(1, 6):
        got = vscale(apply(project, apply(B, w)), pscale(ONE, (-1)**(arity-1)))
        if arity == 1 and name.startswith('A'):
            expected = B[name]
        elif arity == 3 and name == 'z':
            expected = {'e': AA, 'x': M}
        else:
            expected = {}
        assert got == expected, (name, arity, got, expected)
        w = apply(h, apply(B, w))
        checks += 1

def D(v):
    return vadd(apply(b, v), vscale(apply(B, v), U))

# Unimodular polynomial change of basis; no completion is needed for this step.
U2 = pmul(U, U)
U3 = pmul(U2, U)
kappa = {'e': AA, 'x': M}
znew = vadd(unit('z'), vscale(unit('y1'), pscale(U, -1)), vscale(unit('y2'), U2))
t1new = vadd(unit('t1'), vscale(unit('t2'), U))
t2new = vadd(unit('t2'), vscale(kappa, U))
assert D(znew) == vscale(kappa, U3)
assert D(unit('y1')) == t1new
assert D(unit('y2')) == t2new
assert D(t1new) == D(t2new) == {}
checks += 5

def evaluate(p, m, a, truncate=4):
    out = defaultdict(int)
    for (i, j, k), c in p.items():
        if k < truncate:
            out[k] += c * m**i * a**j
    return {k: c for k, c in out.items() if c}

def rank(columns, p):
    """Sparse exact column rank over Q (p=0) or F_p."""
    pivots = {}
    for original in columns:
        v = {i: (Fraction(c) if p == 0 else c % p) for i, c in original.items()}
        v = {i: c for i, c in v.items() if c}
        while v:
            pivot = min(v)
            if pivot not in pivots:
                c = v[pivot]
                inv = 1/c if p == 0 else pow(c, -1, p)
                v = {i: (x*inv if p == 0 else x*inv % p) for i, x in v.items()}
                pivots[pivot] = v
                break
            c = v[pivot]
            for i, x in pivots[pivot].items():
                value = v.get(i, 0)-c*x
                if p:
                    value %= p
                if value:
                    v[i] = value
                else:
                    v.pop(i, None)
    return len(pivots)

def jet_homology_dimensions(m, a, p):
    spaces = defaultdict(list)
    for name, deg in degrees.items():
        for exponent in range(4):
            spaces[deg-2*exponent].append((name, exponent))
    maps = {}
    for deg, basis in spaces.items():
        target = {v: i for i, v in enumerate(spaces.get(deg-1, []))}
        columns = []
        for name, exponent in basis:
            col = defaultdict(int)
            for dest, coefficient in D(unit(name)).items():
                for power, value in evaluate(coefficient, m, a).items():
                    if exponent+power < 4:
                        col[target[(dest, exponent+power)]] += value
            columns.append(dict(col))
        maps[deg] = rank(columns, p)
    return {deg: len(basis)-maps.get(deg, 0)-maps.get(deg+1, 0)
            for deg, basis in spaces.items()}

jet_runs = []
for m in [-10, -5, -2, -1, 0, 1, 2, 5, 10]:
    for a in [-1, 0, 1, 2, 4, 5]:
        for p in [0, 2, 3, 5, 7]:
            r = 51 if p == 5 else 52
            k0, c0 = 52-r, 53-r
            if p == 0:
                s = int(m != 0)
            elif p == 5:
                s = int(m % 5 != 0 or a % 5 != 0)
            else:
                s = int(m % p != 0)
            expected = {-1: 53, -2: k0, -3: c0, -4: k0, -5: c0,
                        -6: k0+1-s, -7: c0-s, -8: 53, -9: 0,
                        -10: 1, -11: 0, -12: 1}
            got = jet_homology_dimensions(m, a, p)
            assert got == expected, (m, a, p, got, expected)
            jet_runs.append({'m': m, 'a': a, 'field': 'Q' if p == 0 else f'F{p}',
                             'dimensions': got})

# Every torsion unit on coker diag(1,5) has a unimodular lift.
automorphism_lifts = []
for residue in [1, 2, 3, 4]:
    d = residue
    a0 = pow(d, -1, 5)
    c = (a0*d-1)//5
    Q = [[a0, 1], [5*c, d]]
    P = [[a0, 5], [c, d]]
    assert a0*d-5*c == 1
    assert [[Q[0][0], 5*Q[0][1]], [Q[1][0], 5*Q[1][1]]] == \
           [[P[0][0], P[0][1]], [5*P[1][0], 5*P[1][1]]]
    automorphism_lifts.append({'torsion_unit': residue, 'Q': Q, 'P': P})

# Determinantal divisors of the exact 2x2 stable presentation.
stable_examples = []
for m, a in [(0, 0), (0, 1), (1, 0), (2, 3), (5, 0), (5, 1), (10, 0), (10, 1)]:
    first_minor_gcd = gcd(gcd(5, abs(a)), abs(m))
    if m:
        smith = [first_minor_gcd, 5*abs(m)//first_minor_gcd]
        free_rank = 0
    else:
        smith = [gcd(5, abs(a))]
        free_rank = 1
    stable_examples.append({'m': m, 'a': a, 'presentation': [[5, a], [0, m]],
                            'torsion_factors': [n for n in smith if n > 1],
                            'free_rank': free_rank,
                            'extension_group_order': gcd(5, abs(m))})

result = {
    'status': 'PASS',
    'scope': 'Finite three-support ordinary mixed packet only; no full-MF comparison claimed.',
    'coefficient_ring_for_identity_checks': 'Z[m,a,u]',
    'strict_model_rank': len(degrees),
    'free_homology_rank': len(H),
    'symbolic_identity_checks': checks,
    'finite_jet': {'u_power': 4, 'strict_chain_rank': 4*len(degrees),
                   'exact_rank_runs': len(jet_runs), 'runs': jet_runs},
    'torsion_unit_lifts': automorphism_lifts,
    'stable_integral_examples': stable_examples,
    'not_verified_by_finite_code': [
        'General bar strictification and derived classification: proved in the companion text.',
        'Full negative/periodic groups: proved by the exact polynomial normal form.',
        'This packet program does not verify the independent full-MF Hochschild comparison or the integer Connes map.'
    ],
}
out = Path(__file__).with_name('mixed_extension_exact.json')
out.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(json.dumps({k: result[k] for k in ['status', 'strict_model_rank', 'free_homology_rank',
                                      'symbolic_identity_checks']}, ensure_ascii=False))
print(f'Exact u^4 jet ranks: {len(jet_runs)} runs over Q,F2,F3,F5,F7')
print(out)
