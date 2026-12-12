"""Exact arithmetic checks for the signature reconstruction in the v9 paper.

These checks test numerical consequences and normalization ambiguities.  They
do not replace the categorical comparison, Hodge theory, or Yau's theorem.
Only the Python standard library is required.
"""
from fractions import Fraction
from pathlib import Path
import json
from math import prod


def check_pair(d, c):
    assert d > 0 and c >= 0
    q = d + c
    chi_o = Fraction(d + q, 12)
    assert chi_o.denominator == 1 and chi_o >= 1
    positive = 2 * int(chi_o - 1)
    negative = q - 3 - positive
    assert negative > positive >= 0
    assert negative - positive == Fraction(2 * q - d, 3) + 1
    for signature in [(positive, negative), (negative, positive)]:
        p = min(signature)
        recovered_d = 6 * p - q + 12
        recovered_c = 2 * q - 6 * p - 12
        assert (recovered_d, recovered_c) == (d, c)
    wrong_d = 6 * negative - q + 12
    assert wrong_d == 4 * q + 6 - d and wrong_d > q
    values = {}
    for n in range(-5, 6):
        value = Fraction(d * n**3, 6) + Fraction(c * n, 12)
        assert value.denominator == 1
        values[str(n)] = int(value)
    return {
        'd': d, 'c': c, 'q': q,
        'primitive_signature': [positive, negative],
        'wrong_sign_candidate_d': wrong_d,
        'hilbert_coefficients': [str(Fraction(d, 6)), str(Fraction(c, 12))],
        'hilbert_values_minus5_to5': values,
    }


examples = []
for multidegree in [(5,), (2, 4), (3, 3), (2, 2, 3), (2, 2, 2, 2)]:
    ambient_coordinates = 4 + len(multidegree)
    assert sum(multidegree) == ambient_coordinates
    d_h = prod(multidegree)
    c2_coefficient = Fraction(sum(x*x for x in multidegree) - ambient_coordinates, 2)
    assert c2_coefficient.denominator == 1
    c_h = int(c2_coefficient) * d_h
    for m in range(1, 13):
        record = check_pair(m**3 * d_h, m * c_h)
        record.update({'family': list(multidegree), 'hyperplane_multiple': m})
        examples.append(record)

for label, d, c, signature in [
    ('X_(2,2,3) in P1xP1xP2; E=(1,2,3)', 270, 180, [118, 329]),
    ('X_(2,2,3) in P1xP1xP2; E=(1,8,1)', 198, 252, [106, 341]),
]:
    record = check_pair(d, c)
    assert record['primitive_signature'] == signature
    record['family'] = label
    examples.append(record)

admissible_numerical_pairs = 0
flat_numerical_cases = 0
for q in range(1, 501):
    for d in range(1, q + 1):
        if (d + q) % 12:
            continue
        check_pair(d, q - d)
        admissible_numerical_pairs += 1
        flat_numerical_cases += int(d == q)

certificate = {
    'scope': 'Exact numerical checks; no claim that all enumerated pairs are geometrically realized.',
    'geometric_family_examples': examples,
    'geometric_family_example_count': len(examples),
    'enumerated_admissible_pairs_q_at_most_500': admissible_numerical_pairs,
    'included_c_zero_numerical_cases': flat_numerical_cases,
    'signature_flip_checks': 2 * (len(examples) + admissible_numerical_pairs),
    'no_categorical_or_analytic_claim_is_verified_by_this_program': True,
}
target = Path(__file__).with_name('real_hilbert_exact.json')
target.write_text(json.dumps(certificate, ensure_ascii=False, indent=2) + '\n')
print(f'PASS: {len(examples)} geometric family examples and '
      f'{admissible_numerical_pairs} admissible numerical pairs; '
      'signature flips, wrong-branch exclusion, and Hilbert integrality checked.')
