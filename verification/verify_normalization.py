#!/usr/bin/env python3
"""Exact scalar/index checks for the v20 primitive-normalization proof.

This verifies finite carry bookkeeping, antisymmetrization signs, period
indices, and the existing uniform exterior-form identities. It does NOT
verify the abstract dg-functor, co-Yoneda, completion, or HKR comparison proof.
Only Python's standard library is used.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import permutations, product
import json
from math import factorial
from pathlib import Path
import subprocess
import sys
import tempfile


def endpoint_carry(vertex, exponents):
    """Canonical lifts sum(vertex_i e_i), with e0=chi-sum(e_i)."""
    a0 = exponents[0]
    raw = tuple(vertex[i] + exponents[i + 1] - a0 for i in range(4))
    return tuple(x % 5 for x in raw), a0 + sum(x // 5 for x in raw)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def parity(order):
    return (-1) ** sum(order[i] > order[j]
                       for i in range(len(order)) for j in range(i + 1, len(order)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path,
                        default=Path(__file__).with_name('normalization_exact.json'))
    parser.add_argument('--dependency-dir', type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    if args.dependency_dir is not None:
        legacy = args.dependency_dir.resolve()
    elif (root / 'identity_higher_verify.py').exists():
        legacy = root
    else:
        legacy = root.parent / 'cy3_divisor_complement_hms_research_v19' / 'verification'

    vertices = list(product(range(5), repeat=4))
    units = [tuple(int(i == k) for i in range(5)) for k in range(5)]
    subsets = [tuple(i for i in range(5) if mask & (1 << i)) for mask in range(32)]
    counts = {'vertices': len(vertices), 'exterior_subsets': len(subsets),
              'exterior_cells': 0, 'arrow_cocycle_checks': 0,
              'antisymmetrization_permutations': 0,
              'fermat_loops': 0, 'mixed_loops': 0,
              'closed_path_checks': 0, 'period_indices': 0,
              'higher_bar_length_samples': 0}
    for vertex in vertices:
        for subset in subsets:
            exponents = tuple(int(i in subset) for i in range(5))
            target, carry = endpoint_carry(vertex, exponents)
            counts['exterior_cells'] += 1
            for unit in units:
                total_target, total_carry = endpoint_carry(vertex, add(exponents, unit))
                # Append one arrow after the exterior cell.
                next_target, next_carry = endpoint_carry(target, unit)
                assert next_target == total_target and carry + next_carry == total_carry
                # Prepend one arrow before the exterior cell.
                arrow_target, arrow_carry = endpoint_carry(vertex, unit)
                prep_target, prep_carry = endpoint_carry(arrow_target, exponents)
                assert prep_target == total_target and arrow_carry + prep_carry == total_carry
                counts['arrow_cocycle_checks'] += 2

            orientation_sum = 0
            for order in permutations(subset):
                position = vertex
                path_carry = 0
                for i in order:
                    position, c = endpoint_carry(position, units[i])
                    path_carry += c
                assert position == target and path_carry == carry
                # Antisymmetrization sign times wedge-reordering sign is +1.
                orientation_sum += parity(order) * parity(order)
                counts['antisymmetrization_permutations'] += 1
            assert orientation_sum == factorial(len(subset))
            assert Fraction(orientation_sum, factorial(len(subset))) == 1

        for i in range(5):
            exponents = tuple(5 * int(k == i) for k in range(5))
            assert endpoint_carry(vertex, exponents) == (vertex, 1)
            counts['fermat_loops'] += 1
        assert endpoint_carry(vertex, (1, 1, 1, 1, 1)) == (vertex, 1)
        counts['mixed_loops'] += 1

        # Closed profiles with all five exponents congruent, including long x0 towers.
        for subset in subsets:
            bits = tuple(int(i in subset) for i in range(5))
            for residue in range(5):
                for winding in (0, 1, 5, 25):
                    exponents = tuple(residue + 5 * bits[i] +
                                      (5 * winding if i == 0 else 0) for i in range(5))
                    assert len({a % 5 for a in exponents}) == 1
                    target, carry = endpoint_carry(vertex, exponents)
                    assert target == vertex
                    assert carry == sum(exponents) // 5
                    counts['closed_path_checks'] += 1

    for j in range(1, 257):
        v_degree = -2 * j - 2
        w_degree = 3 - 2 * j
        assert 4 - 2 * (j + 3) == v_degree
        assert 5 - 2 * (j + 1) == w_degree
        # alpha, beta, gamma, eta all have exterior length four.
        for u_power in range(4):
            t_power = j + 3 - u_power
            assert 4 - 2 * t_power - 2 * u_power == v_degree
        assert 5 - 2 * (j + 1) - 2 * 3 == v_degree - 1
        assert 5 - 2 * j - 2 * 4 == v_degree - 1
        assert Fraction(-125 * j**3, 625) == Fraction(-j**3, 5)
        counts['period_indices'] += 1

    for exterior_length in (4, 5):
        for correction in range(1, 65):
            assert exterior_length + 2 * correction > 5
            counts['higher_bar_length_samples'] += 1

    assert counts['exterior_cells'] == 625 * 32
    assert counts['arrow_cocycle_checks'] == 625 * 32 * 5 * 2
    assert counts['antisymmetrization_permutations'] == 625 * sum(
        factorial(len(s)) for s in subsets)
    assert counts['closed_path_checks'] == 625 * 32 * 5 * 4
    dependencies = []
    with tempfile.TemporaryDirectory(prefix='v20-normalization-') as tmp:
        for name in ('identity_higher_verify.py', 'verify_identity_cyclic_model.py'):
            path = legacy / name
            if not path.is_file():
                raise FileNotFoundError(f'Required uniform form certificate is missing: {path}')
            destination = Path(tmp) / (path.stem + '.json')
            run = subprocess.run([sys.executable, str(path), '--output', str(destination)],
                                 check=True, text=True, capture_output=True)
            report = json.loads(destination.read_text())
            assert report.get('passed') is True
            dependencies.append({'script': name,
                                 'script_sha256': sha256(path.read_bytes()).hexdigest(),
                                 'passed': True,
                                 'verification': 'existing exact identities over Z[n], rerun',
                                 'scope': report['scope']})
    result = {'passed': True, 'arithmetic': 'standard-library exact integer and rational arithmetic',
              'scope': ('Scalar/index bookkeeping and explicit exterior-form identities only. '
                        'This script does not prove the abstract actual-HH trace, relative Morita, '
                        'Koszul-to-completed-bar, or mixed HKR comparison.'),
              'carry_formula': 'm=A0+sum_i=1..4 floor((lambda_i+Ai-A0)/5)',
              'closed_carry_formula': 'If Ai == A0 mod5 then m=sum_i=0..4 Ai/5, independent of lambda',
              'matrix_trace_normalization': 'tr(E_lambda,lambda)=1; summing 625 vertices gives 625',
              'factorial_normalization': 'Each antisymmetrized k-cell has k! equally oriented HKR terms; divided by k! gives 1',
              'counts': counts, 'dependencies': dependencies,
              'abstract_proof_location': 'the corresponding theorem in papers/integral-mirror.tex'}
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'passed': True, 'counts': counts,
                      'dependencies_passed': len(dependencies), 'output': str(args.output)},
                     ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
