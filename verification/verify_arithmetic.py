"""Exact finite checks for the arithmetic consequences of the quintic coordinate.

All-order integrality of (Q(z)/z)^(1/10) is the external theorem of
Krattenthaler--Rivoal, arXiv:0907.2577v2, Corollary 1 and Remark (a).
This program checks finite coefficients/congruences using rational arithmetic.
It does not prove all-order integrality, an integral HMS equivalence, a
crystalline Frobenius comparison, or an integral period-lattice comparison.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import argparse
import json

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--degree", type=int, default=60)
parser.add_argument("--output", type=Path)
args = parser.parse_args()
N = args.degree
assert N >= 44, "Use at least degree 44 to check the first three quartic mod-5 terms."


def one(n=N):
    return [F(1)] + [F(0)] * n


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def scale(a, c):
    return [c * x for x in a]


def mul(a, b):
    out = [F(0)] * (N + 1)
    for i, ai in enumerate(a[:N + 1]):
        if not ai:
            continue
        for j, bj in enumerate(b[:N + 1 - i]):
            if bj:
                out[i + j] += ai * bj
    return out


def inv(a):
    assert a[0]
    out = [F(0)] * (N + 1)
    out[0] = F(1) / a[0]
    for n in range(1, N + 1):
        out[n] = -sum((a[j] * out[n-j] for j in range(1, n+1)), F(0)) / a[0]
    return out


def power(a, n):
    assert n >= 0
    ans = one()
    while n:
        if n & 1:
            ans = mul(ans, a)
        a = mul(a, a)
        n >>= 1
    return ans


def exp_scaled(a, factor=F(1), degree=N):
    assert a[0] == 0
    out = one(degree)
    for n in range(1, degree + 1):
        out[n] = sum((j * factor * a[j] * out[n-j]
                      for j in range(1, n+1)), F(0)) / n
    return out


def compose(a, b):
    assert b[0] == 0
    out = [F(0)] * (N + 1)
    for c in reversed(a[:N + 1]):
        out = mul(out, b)
        out[0] += c
    return out


def substitute_power(a, p):
    out = [F(0)] * (N + 1)
    for i in range(N // p + 1):
        out[p*i] = a[i]
    return out


def valuation(a, p):
    if not a:
        return None
    a = F(a)
    numerator, denominator = abs(a.numerator), a.denominator
    v = 0
    while numerator % p == 0:
        numerator //= p
        v += 1
    while denominator % p == 0:
        denominator //= p
        v -= 1
    return v


def integers(a):
    assert all(c.denominator == 1 for c in a)
    return [int(c) for c in a]


def mod(a, p):
    assert a.denominator % p
    return (a.numerator * pow(a.denominator, -1, p)) % p


def digit_sum(n, p):
    ans = 0
    while n:
        ans += n % p
        n //= p
    return ans


harmonic = [F(0)]
for j in range(1, 5*max(N, 125) + 1):
    harmonic.append(harmonic[-1] + F(1, j))
F0 = [F(factorial(5*n), factorial(n)**5) for n in range(N + 1)]
G1 = [5*F0[n]*(harmonic[5*n]-harmonic[n]) for n in range(N + 1)]
L = mul(G1, inv(F0))
U = exp_scaled(L)
H = exp_scaled(L, F(1, 10))
Q = [F(0)] + U[:N]
identity = [F(0), F(1)] + [F(0)]*(N - 1)

# Lagrange inversion: [q^n] P(q) = [z^(n-1)] exp(-n L(z))/n.
P = [F(0)] * (N + 1)
for n in range(1, N + 1):
    P[n] = exp_scaled(L, F(-n), n - 1)[n - 1] / n
psi = scale(P, -1)
V = inv(compose(H, P))
assert compose(Q, P) == identity
assert compose(P, Q) == identity
assert power(H, 10) == U
assert [F(0)] + power(V, 10)[:N] == P
for seq in [F0, U, H, Q, P, psi, V]:
    integers(seq)

assert Q[:7] == list(map(F, [0, 1, 770, 1014275, 1703916750,
                              3286569025625, 6927574106027654]))
assert psi[:7] == list(map(F, [0, -1, 770, -171525, 81623000,
                                35423171250, 54572818340154]))
assert H[:3] == [F(1), F(77), F(74747)]
assert V[:3] == [F(1), F(-77), F(-9528)]

# A maximal-root check: any integral r-th root requires r | 770.
# The seventh and eleventh roots already fail in degree two.
root7_second = exp_scaled(L, F(1, 7), 2)[2]
root11_second = exp_scaled(L, F(1, 11), 2)[2]
assert root7_second == F(760175, 7)
assert root11_second == F(744775, 11)
assert root7_second.denominator == 7 and root11_second.denominator == 11

for n in range(1, N + 1):
    assert valuation(F0[n], 5) == digit_sum(n, 5)
logarithmic_period_subsequence = []
for r in range(4):
    n = 5**r
    coefficient = 5*F(factorial(5*n), factorial(n)**5)*(harmonic[5*n]-harmonic[n])
    assert valuation(coefficient, 5) == 1-r
    logarithmic_period_subsequence.append({"r": r, "degree": n, "valuation": 1-r})
assert all(mod(F0[n], 5) == 0 for n in range(1, N + 1))
for n in range(N + 1):
    if n % 5 != 1:
        assert mod(Q[n], 5) == mod(P[n], 5) == 0
    if n % 2 != 1:
        assert mod(Q[n], 2) == mod(P[n], 2) == 0
    assert mod((n - 1)*psi[n], 5) == 0
assert mod(psi[6], 5) == 4
assert all(mod(psi[n], 5) == 0 for n in range(2, 6))

congruences = {}
for p in [2, 3, 5, 7, 11, 13]:
    e = 1 + valuation(F(10), p)
    dwork_numerator = add(mul(F0, substitute_power(G1, p)),
                          scale(mul(substitute_power(F0, p), G1), -p))
    assert all(c == 0 or valuation(c, p) >= e for c in dwork_numerator)
    quotient_Q = mul(substitute_power(U, p), power(inv(U), p))
    inverse_unit = power(V, 10)
    quotient_P = mul(substitute_power(inverse_unit, p), power(inv(inverse_unit), p))
    for quotient in [quotient_Q, quotient_P]:
        assert quotient[0] == 1
        assert all(c == 0 or valuation(c, p) >= e for c in quotient[1:])
    congruences[str(p)] = {
        "required_p_adic_valuation": e,
        "Dwork_numerator_min_valuation": min(valuation(c, p) for c in dwork_numerator if c),
        "Q_Frobenius_unit_min_valuation": min(valuation(c, p) for c in quotient_Q[1:] if c),
        "P_Frobenius_unit_min_valuation": min(valuation(c, p) for c in quotient_P[1:] if c),
    }

# Coordinate-conjugate Frobenius on t: Phi_p(t) = psi(Q(-t)^p).
# This is a formal-base endomorphism, not a claimed geometric/crystalline one.
phi5_z = compose(P, power(Q, 5))
phi5_t = [-((-1)**n)*phi5_z[n] for n in range(N + 1)]
assert phi5_t[5] == 1 and phi5_t[6] == -3850
assert all(c == 0 or valuation(c, 5) >= 2
           for n, c in enumerate(phi5_t) if n != 5)
assert valuation(phi5_t[6], 5) == 2

# Quartic ramification viewed in the natural base coordinate.
q_natural_of_s = substitute_power(Q, 4)
assert [(n, mod(c, 5)) for n, c in enumerate(q_natural_of_s[:min(N+1, 64)])
        if mod(c, 5)] == [(4, 1), (24, 4), (44, 3)]
quartic_root_unit = exp_scaled(substitute_power(L, 4), F(1, 4))
r_of_s = [F(0)] + quartic_root_unit[:N]
assert power(r_of_s, 4) == q_natural_of_s
assert r_of_s[5] == F(385, 2)
assert all(c.denominator & (c.denominator - 1) == 0 for c in r_of_s)
assert min(n for n in range(2, N + 1) if mod(r_of_s[n], 5)) == 21
assert mod(r_of_s[21], 5) == 1
assert [mod(c, 2) for c in q_natural_of_s] == [mod(c, 2) for c in power(Q, 4)]

report = {
    "version": "v17",
    "status": "PASS",
    "truncation_degree": N,
    "sources": {
        "integer_tenth_root": "https://arxiv.org/pdf/0907.2577v2; Corollary 1, Remark (a)",
        "Dwork_criterion": "same source, Lemmas 9-10",
        "arithmetic_HMS_scope": "https://arxiv.org/pdf/2312.01949v3; Theorems B-C, Example 1.4, Remark 1.11",
    },
    "checks": [
        "both inverse identities over Q",
        "integer Q, inverse P=-psi, H=(Q/z)^(1/10), V=(P/q)^(1/10)",
        "root7/root11 degree-two nonintegrality; maximal-root obstruction",
        "v5((5n)!/(n!)^5)=base-5 digit sum",
        "v5([z^(5^r)]G1)=1-r for r=0,1,2,3 (degree 125 included)",
        "mod-5 and mod-2 support in degrees congruent to 1",
        "first nonlinear mod-5 psi jet is degree 6 with coefficient 4",
        "Dwork numerator and enhanced Frobenius congruences for six primes",
        "coordinate-conjugate Frobenius Phi5=t^5 mod 25, sharp at degree 6",
        "quartic natural coordinate and first mod-5 deviation at degree 24",
        "quartic source normalization lies in Z[1/2] and fails integrality at degree 5",
        "char-2 quartic natural coordinate equals Q(s)^4",
    ],
    "Q_of_z": integers(Q),
    "psi_of_q": integers(psi),
    "integer_tenth_root_H": integers(H),
    "inverse_tenth_root_V": integers(V),
    "nonzero_mod5_Q": [[n, mod(c, 5)] for n, c in enumerate(Q) if mod(c, 5)],
    "nonzero_mod5_psi": [[n, mod(c, 5)] for n, c in enumerate(psi) if mod(c, 5)],
    "nonzero_mod2_psi": [[n, mod(c, 2)] for n, c in enumerate(psi) if mod(c, 2)],
    "root7_degree2": str(root7_second),
    "root11_degree2": str(root11_second),
    "G1_first_negative_5_adic_valuation": next(
        {"degree": n, "valuation": valuation(c, 5)}
        for n, c in enumerate(G1) if c and valuation(c, 5) < 0),
    "G1_5_power_subsequence": logarithmic_period_subsequence,
    "congruences": congruences,
    "Phi5_t_first_terms": [[n, int(c)] for n, c in enumerate(phi5_t[:11]) if c],
    "quartic_natural_nonzero_mod5": [[n, mod(c, 5)]
                                   for n, c in enumerate(q_natural_of_s) if mod(c, 5)],
    "quartic_source_root_first_coefficient": str(r_of_s[5]),
    "quartic_source_root_first_mod5_term": [21, 1],
    "limitations": "Exact finite verification only. All-order root integrality is cited, and no integral HMS, geometric Frobenius, or integral period-lattice comparison follows from these checks.",
}
target = args.output or Path(__file__).with_name("arithmetic_exact.json")
target.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(f"PASS: exact arithmetic mirror-coordinate checks through degree {N}.")
print("mod-5 psi:", report["nonzero_mod5_psi"])
print("first nonintegral G1 coefficient at 5:", report["G1_first_negative_5_adic_valuation"])
print("quartic mod-5:", report["quartic_natural_nonzero_mod5"])
print(target)
