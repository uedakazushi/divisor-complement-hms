#!/usr/bin/env python3
"""Finite exact checks for projector and degree bookkeeping, not functor proofs."""
from itertools import product
from math import factorial
from pathlib import Path
import json


def valuation(n, p):
    count = 0
    while n and n % p == 0:
        count += 1
        n //= p
    return count


def main():
    elements = list(product(range(5), repeat=4))
    coefficients = [__import__('math').prod(4 if a == 0 else -1 for a in x) for x in elements]
    index = {x: i for i, x in enumerate(elements)}
    convolution = [0] * 625
    for x, cx in zip(elements, coefficients):
        for y, cy in zip(elements, coefficients):
            z = tuple((a + b) % 5 for a, b in zip(x, y))
            convolution[index[z]] += cx * cy
    assert convolution == [625 * c for c in coefficients]
    assert sum(coefficients) == 0
    assert coefficients[0] == 256
    t_norm_trace = sum(coefficients[index[(k, k, k, k)]] for k in range(5))
    assert t_norm_trace == 5 * 52
    character_broad = [x for x in elements if all(x)]
    assert len(character_broad) == 256
    assert sum(sum(x) % 5 == 0 for x in character_broad) == 52
    assert sum(sum(x) % 5 != 0 for x in character_broad) == 204

    degree_cases = 0
    for m in range(201):
        # F_j has degree 1-2j. The nonnegative cyclic column is p=m+1-j.
        cells = [(j, m + 1 - j) for j in range(1, m + 2)]
        assert all((1 - 2*j) - 2*p == -2*m - 1 for j, p in cells)
        assert [j for j, p in cells if p == 0] == [m + 1]
        assert [j for j, p in cells if p > 0] == list(range(1, m + 1))
        degree_cases += 1

    prime_cases = 0
    primes = [2, 3, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]
    for ell in primes:
        for m in range(1, ell + 1):
            broad_valuation = 52 * sum(valuation(j, ell) for j in range(1, m + 1))
            residual_bound = 3 * valuation(factorial(m - 1), ell)
            assert residual_bound == 0
            assert broad_valuation == (52 if m == ell else 0)
            prime_cases += 1

    result = {
        'status': 'passed',
        'group_ring_coefficients': 625,
        'convolution_products': 625**2,
        'character_count': 625,
        'broad_character_rank': 256,
        'broad_T_invariant_rank': 52,
        'degree_cases': degree_cases,
        'first_prime_cases': prime_cases,
        'scope': 'Finite exact projector and index checks only; actual axis functor and mixed equivalence require the manuscript proof.',
    }
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
