"""Exact finite checks for the v16 mirror-coordinate normalization.

The VSHS comparison and the Picard--Fuchs identification are proved/cited in
the manuscript.  This script checks their explicit series and the independent
degree-one Grassmannian integral; finite checking is not the comparison proof.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json

N = 12

def mul(a, b):
    c = [F(0)] * (N + 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b[:N + 1 - i]):
            c[i + j] += ai * bj
    return c

def inv(a):
    out = [F(0)] * (N + 1)
    out[0] = 1 / a[0]
    for n in range(1, N + 1):
        out[n] = -sum(a[j] * out[n-j] for j in range(1, n+1))/a[0]
    return out

def power(a, n):
    out = [F(1)] + [F(0)] * N
    for _ in range(n):
        out = mul(out, a)
    return out

def exp(a):
    assert a[0] == 0
    out = [F(1)] + [F(0)] * N
    for n in range(1, N + 1):
        out[n] = sum(j*a[j]*out[n-j] for j in range(1,n+1))/n
    return out

def compose(a, b):
    assert b[0] == 0
    out = [F(0)] * (N + 1)
    bn = [F(1)] + [F(0)] * N
    for an in a:
        out = [x + an*y for x,y in zip(out,bn)]
        bn = mul(bn,b)
    return out

def harmonic(n):
    return sum((F(1,j) for j in range(1,n+1)),F(0))

c = [F(factorial(5*n),factorial(n)**5) for n in range(N+1)]
g = [5*c[n]*(harmonic(5*n)-harmonic(n)) for n in range(N+1)]

def p(y):
    ans = 1
    for j in range(1,5):
        ans *= 5*y+j
    return ans

def dp(y):
    ans = 0
    for j in range(1,5):
        term = 5
        for k in range(1,5):
            if k != j:
                term *= 5*y+k
        ans += term
    return ans

for n in range(1,N+1):
    assert n**4*c[n] == 5*p(n-1)*c[n-1]
    assert n**4*g[n]-5*p(n-1)*g[n-1]+4*n**3*c[n]-5*dp(n-1)*c[n-1] == 0

h = mul(g,inv(c))
q_of_z = [F(0)] + exp(h)[:N]
z_of_q = [F(0),F(1)] + [F(0)]*(N-1)
for n in range(2,N+1):
    z_of_q[n] = -compose(q_of_z,z_of_q)[n]
identity = [F(0),F(1)] + [F(0)]*(N-1)
assert compose(q_of_z,z_of_q) == identity
assert compose(z_of_q,q_of_z) == identity
assert q_of_z[:5] == list(map(F,[0,1,770,1014275,1703916750]))
assert z_of_q[:5] == list(map(F,[0,1,-770,171525,-81623000]))

log_derivative = [F(1)] + [n*h[n] for n in range(1,N+1)]
disc = [F(1),F(-3125)] + [F(0)]*(N-1)
yukawa_z = mul(mul(power(inv(c),2),inv(disc)),power(inv(log_derivative),3))
yukawa_z = [5*a for a in yukawa_z]
yukawa_q = compose(yukawa_z,z_of_q)
assert yukawa_q[:4] == list(map(F,[5,2875,4876875,8564575000]))

# Product of the six Chern roots of Sym^5 S^* in Z[a,b].
chern = {(0,0):1}
for j in range(6):
    nxt = {}
    for (r,s),v in chern.items():
        nxt[(r+1,s)] = nxt.get((r+1,s),0)+(5-j)*v
        nxt[(r,s+1)] = nxt.get((r,s+1),0)+j*v
    chern = nxt
degree_one = chern.get((3,3),0)-chern.get((4,2),0)
assert degree_one == 2875
assert yukawa_q[1] == degree_one

def integers(a):
    assert all(v.denominator==1 for v in a)
    return [int(v) for v in a]

report = {
    'version':'v16',
    'status':'PASS',
    'truncation_degree':N,
    'checks':[
        'Picard--Fuchs holomorphic recurrence over Q',
        'Picard--Fuchs logarithmic recurrence over Q',
        'both compositional inverse identities through degree 12',
        'normalized Yukawa coefficients through degree 3',
        'degree-one Grassmannian integral over Z',
    ],
    'F0':integers(c),
    'Q_of_z':integers(q_of_z),
    't_of_q':integers([-v for v in z_of_q]),
    'yukawa_coefficients_Q':integers(yukawa_q[:-1]),
    'degree_one_grassmannian_integral':degree_one,
    'limitations':'Finite exact algebraic verification, not a proof of HMS, VSHS comparison, or all-order integrality.'
}
target = Path(__file__).with_name('period_exact.json')
target.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('PASS: exact Picard--Fuchs, inverse mirror series, Yukawa, and Chern integral checks (degree 12).')
print(target.name)
