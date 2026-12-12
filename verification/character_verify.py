#!/usr/bin/env python3
"""Exact integral character transfer, including the residual v4 tower.

This verifies a finite tensor certificate for the proof in
v19_character_findings.md, then checks all 520 Z[z]-heads independently.
It does not assume any formula for the actual Connes operator.
"""
from collections import defaultdict
from pathlib import Path
import json
import sys
import time

HERE = Path(__file__).resolve().parent
if not (HERE / 'integral_hh_compute.py').exists():
    sys.path.insert(0, str(HERE / 'cy3_divisor_complement_hms_research_v17' / 'verification'))
import integral_hh_compute as c


def include_perturbed(head):
    vec = c.include_state(head)
    out = defaultdict(int)
    for _ in range(30):
        if not vec:
            return c.cleaned(out)
        c.addto(out, vec)
        vec = {s: -n for s, n in U(vec).items()}
    raise AssertionError('Finite perturbation bound exceeded.')


def project_perturbed(vec):
    out = defaultdict(int)
    for _ in range(30):
        if not vec:
            return c.cleaned(out)
        c.addto(out, c.apply_op(vec, c.project_state))
        vec = {s: -n for s, n in L(vec).items()}
    raise AssertionError('Finite perturbation bound exceeded.')


def U(vec):
    return c.apply_op(c.apply_op(vec, c.perturb_state), c.h_state)


def L(vec):
    return c.apply_op(c.apply_op(vec, c.h_state), c.perturb_state)


def character(vec, i):
    return {(A, mask, c.shifted(lam, c.PGEN[i])): n
            for (A, mask, lam), n in vec.items()}


def tensor(A, mask, factors, coefficient=1):
    out = {}
    for ds in c.DIGITS:
        val = coefficient
        for digit, factor in zip(ds, factors):
            val *= factor[digit]
        if val:
            out[(tuple(A), mask, c.INDEX[ds])] = val
    return out


def plus(*vectors):
    out = defaultdict(int)
    for vec in vectors:
        c.addto(out, vec)
    return c.cleaned(out)


def minus(a, b):
    return [x-y for x, y in zip(a, b)]


def finite_tensor_certificate():
    a = [[int(i == j) for i in range(5)] for j in range(5)]
    nu = [1]*5
    g = minus(a[3], a[4])
    r = minus(a[2], a[3])
    s = minus(a[0], a[4])
    t = minus(a[4], a[3])
    b = (5, 0, 0, 5, 5)
    d = (6, 1, 1, 6, 6)
    e = (6, 1, 1, 1, 6)
    v = c.include_state((4, 0, 0, 0))
    us = [v]
    for _ in range(4):
        us.append(U(us[-1]))
    expected_us = [
        tensor((5, 0, 5, 5, 5), 29, [a[4], nu, nu, nu], -1),
        tensor(b, 24, [g, a[4], nu, nu]),
        plus(tensor(d, 27, [a[3], a[4], nu, nu], -1),
             tensor(d, 30, [a[3], a[3], nu, nu])),
        {},
    ]
    for actual, expected in zip(us[1:], expected_us):
        assert actual == expected

    h_zero = 0
    for i in range(1, 5):
        for k in range(1, 4):
            if (i, k) not in ((1, 1), (2, 2)):
                assert not c.apply_op(character(us[k], i), c.h_state)
                h_zero += 1
    expected_11 = [
        plus(tensor(b, 24, [s, a[4], nu, nu]),
             tensor(b, 24, [g, a[3], nu, nu]),
             tensor(d, 27, [g, a[3], nu, nu]),
             tensor(d, 29, [s, a[3], nu, nu], -1)),
        plus(tensor(d, 30, [a[3], a[2], nu, nu]),
             tensor(d, 30, [a[4], a[3], nu, nu], -1),
             tensor(e, 17, [g, g, a[4], nu]),
             tensor(e, 18, [r, r, a[3], nu]),
             tensor(e, 20, [g, r, a[3], nu]),
             tensor(e, 24, [g, g, a[3], nu])),
        plus(tensor(e, 18, [a[2], r, a[3], nu]),
             tensor(e, 18, [a[3], g, a[4], nu], -1)),
        {},
    ]
    expected_22 = [
        plus(tensor(e, 17, [g, s, a[4], nu]),
             tensor(e, 18, [r, t, a[3], nu]),
             tensor(e, 20, [g, t, a[3], nu]),
             tensor(e, 24, [g, s, a[3], nu])),
        plus(tensor(e, 18, [a[2], t, a[3], nu]),
             tensor(e, 18, [a[3], s, a[4], nu], -1)),
        {},
    ]
    exceptional = []
    for i, k, expected in [(1, 1, expected_11), (2, 2, expected_22)]:
        vec = character(us[k], i)
        a0_support = set()
        counts = [len(vec)]
        for want in expected:
            assert not c.apply_op(vec, c.project_state)
            a0_support.update(A[0] for A, mask, lam in vec)
            vec = L(vec)
            assert vec == want
            counts.append(len(vec))
        assert not vec
        assert a0_support <= {5, 6}
        exceptional.append({'i': i, 'k': k,
                            'successive_state_counts': counts,
                            'A0_support': sorted(a0_support)})
    head_a0 = sorted({r+5*k for r, k, eps, m in c.basis(-4)})
    assert head_a0 == [4, 8, 10, 12, 16]
    assert not ({5, 6} & set(head_a0))
    return {'U_iterate_tensor_equalities': 4,
            'zero_h_character_U_equalities': h_zero,
            'exceptional_tensor_equalities_including_termination': 7,
            'degree_minus4_head_A0': head_a0,
            'exceptional_recursions': exceptional}


def all_head_certificate():
    heads = [(0, 0, 0, m) for m in range(256)]
    heads += [(0, 1, 1, m) for m in range(256)]
    heads += [(r, 0, eps, 0) for r in range(1, 5) for eps in range(2)]
    count = 0
    v_verified = []
    for head in heads:
        included = include_perturbed(head)
        for i in range(1, 5):
            actual = project_perturbed(character(included, i))
            expected = c.apply_op(character(c.include_state(head), i), c.project_state)
            assert actual == expected, (head, i, actual, expected)
            count += 1
            if head == (4, 0, 0, 0):
                assert actual == {head: 1}
                v_verified.append(i)
    assert len(heads) == 520 and count == 2080
    return {'Z[z]_heads': len(heads), 'exact_character_column_equalities': count,
            'residual_v_fixed_by': v_verified,
            'scope': 'all z powers, by Z[z]-linearity; no degree truncation'}


def main():
    started = time.monotonic()
    result = {'scope': 'Integral character action only; actual Connes is not assumed.',
              'tensor_certificate': finite_tensor_certificate(),
              'all_heads': all_head_certificate(),
              'passed': True,
              'seconds': round(time.monotonic()-started, 3)}
    destination = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE/'character_exact.json'
    destination.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
