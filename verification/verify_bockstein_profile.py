#!/usr/bin/env python3
"""Exact algebraic checks for the prime-power local Bockstein profiles.

Standard library only. Smith factors are recovered independently from all
determinantal divisors of the 4x3/4x4 integral presentation blocks. Then
successive coefficient Bocksteins are computed on their Moore resolutions.
This is not a verification of a Floer comparison or geometric realization.
"""
from collections import Counter
from functools import reduce
from itertools import combinations, permutations
from math import gcd, prod
import json


def determinant(matrix):
    n = len(matrix)
    answer = 0
    for permutation in permutations(range(n)):
        sign = -1 if sum(permutation[i] > permutation[k]
                         for i in range(n) for k in range(i+1, n)) % 2 else 1
        answer += sign * prod(matrix[i][permutation[i]] for i in range(n))
    return answer


def smith_from_minors(matrix):
    """Nonzero Smith factors from gcds of all r-minors; matrices are full rank."""
    rows, columns = len(matrix), len(matrix[0])
    previous = 1
    factors = []
    for rank in range(1, min(rows, columns)+1):
        minors = []
        for row_ids in combinations(range(rows), rank):
            for column_ids in combinations(range(columns), rank):
                minors.append(abs(determinant([
                    [matrix[i][k] for k in column_ids] for i in row_ids
                ])))
        divisor = reduce(gcd, minors)
        assert divisor and divisor % previous == 0
        factors.append(divisor // previous)
        previous = divisor
    assert all(factors[i+1] % factors[i] == 0 for i in range(len(factors)-1))
    return factors


def valuation(number, prime):
    result = 0
    while number % prime == 0:
        result += 1
        number //= prime
    return result


def moore_bocksteins(diagonal, prime, free_even_rank):
    """Compute surviving Moore generators and exact divided differentials.

    A surviving odd generator y with d y=n*x has page-r differential
    (n/p^r mod p)*x. Survivors have already passed all earlier lift tests.
    """
    survivors = [int(n) for n in diagonal if n % prime == 0]
    initial_odd_dimension = len(survivors)
    ranks = {}
    dimensions = []
    page = 1
    while survivors:
        assert all(n % prime**page == 0 for n in survivors)
        coefficients = [(n // prime**page) % prime for n in survivors]
        rank = sum(coefficient != 0 for coefficient in coefficients)
        dimensions.append((page, len(survivors), free_even_rank+len(survivors)))
        if rank:
            ranks[page] = rank
        survivors = [n for n, coefficient in zip(survivors, coefficients)
                     if coefficient == 0]
        page += 1
        assert page < 100
    assert sum(ranks.values()) == initial_odd_dimension
    assert sum(r*rank for r, rank in ranks.items()) == sum(
        valuation(n, prime) for n in diagonal)
    return ranks, initial_odd_dimension, free_even_rank+initial_odd_dimension


def presentation_factors(j, d):
    # These blocks arise from the unimodular lattice [[0,1],[1,-d]],
    # the primitive h0=(d,1), and h0^2=d. Extra lattice directions give j.
    matrix4 = [[1, 0, 0], [-j, 0, d], [0, -j, 1], [0, 0, -j]]
    matrix6 = [[-j, 1, 0, 0], [0, -j, 0, d],
               [0, 0, -j, 1], [0, 0, 0, -j]]
    return smith_from_minors(matrix4), smith_from_minors(matrix6)


def check_profile(prime, a, d, b, factors=None):
    j = prime**a
    v = valuation(d, prime)
    t = min(a, v)
    four, six = factors or presentation_factors(j, d)
    four = four + [j]*(b-2)
    six = six + [j]*(b-2)
    observed4, odd4, even4 = moore_bocksteins(four, prime, 1)
    observed6, odd6, even6 = moore_bocksteins(six, prime, 0)
    expected4 = Counter({a: b-2})
    expected4[a+t] += 1
    expected6 = expected4.copy()
    expected6[3*a-t] += 1
    assert observed4 == +expected4
    assert observed6 == +expected6
    assert (odd4, even4) == (b-1, b)
    assert (odd6, even6) == (b, b)
    assert prod(four) == j**(b-1)*gcd(j, d)
    assert prod(six) == j**(b+2)
    assert max(observed6) <= 3*a
    # Coefficient length must retain p-adic exponent, not only F_p dimensions.
    assert sum(r*rank for r, rank in observed4.items()) == a*(b-1)+t
    assert sum(r*rank for r, rank in observed6.items()) == a*(b+2)
    return {'degree_3_to_4': observed4, 'degree_5_to_6': observed6,
            'mod_p_dimensions_3_4': [odd4, even4]}


formal_profiles = 0
presentation_pairs = 0
for prime in [2, 3, 5, 7]:
    for a in range(1, 6):
        for v in range(8):
            for prime_to_p_unit in [1, prime+1]:
                d = prime_to_p_unit * prime**v
                factors = presentation_factors(prime**a, d)
                presentation_pairs += 1
                for b in [2, 5, 17]:
                    check_profile(prime, a, d, b, factors)
                    formal_profiles += 1

main_pair_profiles = 0
main_pair_table = {}
for name, d in [('E1', 270), ('E2', 198)]:
    for prime in [2, 3, 5, 11]:
        for a in range(1, 5):
            result = check_profile(prime, a, d, 448)
            main_pair_profiles += 1
            if a == 1 and prime in [5, 11]:
                main_pair_table[f'{name}_j{prime}'] = result

assert main_pair_table['E1_j5']['degree_3_to_4'] == {1: 446, 2: 1}
assert main_pair_table['E2_j5']['degree_3_to_4'] == {1: 447}
assert main_pair_table['E1_j11']['degree_3_to_4'] == {1: 447}
assert main_pair_table['E2_j11']['degree_3_to_4'] == {1: 446, 2: 1}

# Non-primitive arithmetic identities that enter the one-winding theorem.
gcd_checks = 0
for m in range(1, 13):
    for D in range(1, 19):
        d = m*m*D
        for j in range(1, 31):
            g = gcd(m, j)
            rho = g*g*gcd(D, j//g)
            assert rho == gcd(j*j, m*j, d) == gcd(d, j*g)
            assert d % rho == 0
            assert (rho == d) == (j % (d//m) == 0)
            gcd_checks += 1

print(json.dumps({
    'status': 'PASS',
    'independent_special_presentation_pairs': presentation_pairs+main_pair_profiles,
    'formal_prime_power_profile_cases': formal_profiles,
    'main_pair_prime_power_profile_cases': main_pair_profiles,
    'nonprimitive_gcd_identity_cases': gcd_checks,
    'main_pair_low_winding_table': main_pair_table,
    'scope': 'Exact integral matrices, Moore Bocksteins, and arithmetic only. '
             'No Floer comparison, u-natural stabilization, or Morita claim is tested.'
}, indent=2, sort_keys=True))
