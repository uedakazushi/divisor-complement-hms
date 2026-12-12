#!/usr/bin/env python3
"""Independent all-degree formula for the sextic doubled-polarization mirror.

The proof for all degrees is in the TeX note. This verifier checks its exact
finite input: all 648 diagonal sectors in degrees 0..12; whole Koszul matrices
through chi-power 4; the reduced P-multiplication formula at chi-powers 0..12.
Uses the sibling low-degree verifier solely for exact Koszul matrix construction
and rational ranks, not for its low-degree assertions or expected answers.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import importlib.util


def load_existing():
    here = Path(__file__).resolve().parent
    target = here / 'verify_sextic_double_polarization_hh.py'
    spec = importlib.util.spec_from_file_location('low_hh', target)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


H = load_existing()


def reduced_identity(k):
    # R = C[u,x_i]/(6*x_i^5+u*prod_{j!=i}x_j) is free over C[u].
    # R_{k chi} has basis u^(3k-2a) P^a, 0<=a<=4, 3k-2a>=0.
    # The domain of P multiplication has u^(3k-2-2a) P^a.
    target = [(a, 3*k-2*a) for a in range(5) if 3*k-2*a >= 0]
    source = [(a, 3*k-2-2*a) for a in range(5) if 3*k-2-2*a >= 0]
    indices = {item: i for i, item in enumerate(target)}
    matrix = [[Fraction(0) for _ in source] for _ in target]
    for j, (a, b) in enumerate(source):
        if a < 4:
            dest, coeff = (a+1, b), Fraction(1)
        else:
            # P^5 = (u^4 / 6^4) P^3 in R.
            dest, coeff = (3, b+4), Fraction(1, 6**4)
        assert dest in indices
        matrix[indices[dest]][j] = coeff
    rank = H.rational_rank(matrix)
    cokernel = len(target) - rank
    kernel = len(source) - rank
    assert cokernel == 1
    assert kernel == int(k >= 4)
    return {'chi_power': k, 'source_dimension': len(source),
            'target_dimension': len(target), 'rank': rank,
            'H0': cokernel, 'Hminus1': kernel}


def all_twisted(max_degree):
    tally = Counter()
    by_kind = {'narrow_u_fixed': Counter(), 'narrow_u_moving': Counter(), 'broad': Counter()}
    multiplicities = Counter()
    for kval in product(range(6), repeat=4):
        if sum(kval) % 2 or not any(kval):
            continue
        fixed = ([0] if sum(kval) % 6 == 0 else []) + [i+1 for i, k in enumerate(kval) if k == 0]
        moving = [i for i in range(5) if i not in fixed]
        kind = ('narrow_u_fixed' if 0 in fixed else 'narrow_u_moving') if all(kval) else 'broad'
        multiplicities[kind] += 1
        for t in range(max_degree+1):
            count = 0
            for km in (0, 1):
                if km and 0 not in fixed:
                    continue
                twice_u = t-len(moving)-km
                if twice_u % 2:
                    continue
                u = twice_u//2
                degree = 6*u + sum(H.WEIGHTS[i] for i in moving) + 2*km
                bounds = {i: 4 for i in fixed if i}
                for monomial in H.weighted_monomials(degree, tuple(fixed), bounds):
                    exponent = tuple(monomial[i]-(i in moving)-(i == 0)*km for i in range(5))
                    if H.trivial_character(exponent, True):
                        count += 1
            expected = int(t >= 3) if kind == 'narrow_u_fixed' else int(t == 3) if kind == 'narrow_u_moving' else 0
            assert count == expected, (kval, t, count, expected)
            tally[t] += count
            by_kind[kind][t] += count
    assert multiplicities == {'narrow_u_fixed': 105, 'narrow_u_moving': 208, 'broad': 334}
    return dict(tally), {k: dict(v) for k, v in by_kind.items()}, dict(multiplicities)


def topological_coefficients(max_degree, r=1, e=-204, q=108):
    coeff = [0]*(max_degree+1)
    for j, a in {0: 1, 2: r-1, 3: r-e+q}.items():
        if j <= max_degree:
            coeff[j] += a
    for k in range(1, max_degree//2+1):
        for j, a in {0: 1, 2: q-3, 3: q-3, 5: 1}.items():
            if j+2*k <= max_degree:
                coeff[j+2*k] += a
    return coeff


def verify():
    finite_koszul = []
    for k in range(1, 5):
        whole = H.koszul_weight_piece(k, True)
        reduced = reduced_identity(k)
        assert whole['homology_dimensions'] == [reduced['H0'], reduced['Hminus1'], 0, 0, 0, 0]
        finite_koszul.append(whole)
    reduced_checks = [reduced_identity(k) for k in range(13)]
    twisted, sectors_by_kind, multiplicities = all_twisted(12)
    total = []
    for t in range(13):
        identity = 1 if t % 2 == 0 else int(t >= 7)
        total.append(identity + twisted.get(t, 0))
    expected = topological_coefficients(12)
    assert total == expected
    assert total == [1, 0, 1, 313, 106, 105, 106, 106, 106, 106, 106, 106, 106]
    report = {
        'whole_Koszul_comparisons': finite_koszul,
        'reduced_P_multiplication': reduced_checks,
        'nonidentity_sector_multiplicities': multiplicities,
        'twisted_by_kind': sectors_by_kind,
        'HH_degrees_0_to_12': total,
        'A_side_topological_prediction': expected,
        'all_degree_rational_formula': '(1+z^7+105*z^3+105*z^4)/(1-z^2)+208*z^3',
    }
    print(json.dumps(report, indent=2))
    print('PASS: all sectors in degrees 0..12, reduced and full Koszul complexes, and all-degree rational formula input.')


if __name__ == '__main__':
    verify()
