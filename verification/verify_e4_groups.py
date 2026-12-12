#!/usr/bin/env python3
"""Exact arithmetic checks supporting the v21 E4 formulas.

This is NOT a proof of the actual mixed-complex or spectral-sequence claim.
It verifies rank bookkeeping, the finite torsion coordinate change, and the
telescoping cardinality formula for all allowed lambda choices in the tested
range.  The mathematical proof is in the corresponding theorem in papers/integral-mirror.tex.
"""
from fractions import Fraction
from itertools import product
from math import factorial, gcd
from pathlib import Path
import json


def lam(j, choices):
    return choices.get(j, 5)


def a(j, choices):
    z = Fraction(lam(j, choices) * j**3, 5)
    assert z.denominator == 1
    return z.numerator


def q_order(k):
    return 5 * k**52


def aa_order(k, choices):
    return q_order(k) // lam(k, choices)


def g_order(j, choices):
    r = aa_order(j - 1, choices) * a(j, choices)
    assert r == Fraction(lam(j, choices), lam(j - 1, choices)) * j**3 * (j - 1)**52
    return r


def rank_in_total(m):
    answer = 0
    for p in range(m + 1):
        j = m - p
        if j == 0:
            answer += 1
        elif j == 1:
            answer += int(p < 3)
        elif p == 0:
            answer += 53
        elif p in (1, 2):
            answer += 1
    return answer


def main():
    rank_cases = 0
    for m in range(501):
        expected = [1, 2, 55][m] if m < 3 else 56
        assert rank_in_total(m) == expected
        rank_cases += 1

    torsion_shift_cases = 0
    for j in range(6, 1001, 5):
        assert gcd(j**3, 5) == 1
        k = j - 1
        modulus = 5 * k
        aa = j**3
        for tau_multiplier in range(5):
            tau = tau_multiplier * k
            eta = pow(aa, -1, 5) * tau
            assert (aa * eta - tau) % modulus == 0
            for w in range(7):
                # -a W + tau = -a (W - eta) in the torsion coordinate.
                assert ((-aa * w + tau) - (-aa * (w - eta))) % modulus == 0
                torsion_shift_cases += 1

    cardinality_cases = 0
    ambiguous_lambdas = list(range(5, 41, 5))
    for vals in product((1, 5), repeat=len(ambiguous_lambdas)):
        choices = dict(zip(ambiguous_lambdas, vals))
        for m in range(3, 43):
            if m == 3:
                lhs = q_order(1)
            else:
                lhs = q_order(m - 2) * aa_order(m - 3, choices)
                for j in range(2, m - 2):
                    lhs *= g_order(j, choices)
            rhs = 5 * factorial(m - 2)**52 * factorial(m - 3)**3
            assert lhs == rhs
            cardinality_cases += 1

    result = {
        "status": "passed",
        "rank_cases": rank_cases,
        "torsion_coordinate_shift_cases": torsion_shift_cases,
        "cardinality_cases": cardinality_cases,
        "all_lambda_assignments": 2**len(ambiguous_lambdas),
        "scope": "Exact finite checks only; does not prove the mixed comparison or E4 degeneration theorem.",
    }
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
