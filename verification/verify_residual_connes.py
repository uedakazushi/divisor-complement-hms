#!/usr/bin/env python3
"""Exact checks for the v19 residual Connes calculation.

This verifies the finite HPL representatives, axis vanishing, and a uniform
polynomial identity d(x0^(5n) alpha)=dW wedge (x0^(5n) beta_n).  It does not
replace the rational mixed-HKR comparison or the torsionfree descent in
the proof.  All computations here use Python's standard library and Z.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
import importlib.util
import json
from pathlib import Path


def load_helper(path):
    spec = importlib.util.spec_from_file_location('v17_hpl', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def clean(vec):
    return {s: c for s, c in vec.items() if c != 0 and c != (0, 0)}


def sum_vectors(*vectors):
    out = defaultdict(int)
    for vec in vectors:
        for s, c in vec.items():
            out[s] += c
    return clean(out)


def hpl_lift(mod, head):
    term = mod.include_state(head)
    terms = []
    while term:
        terms.append(term)
        term = {s: -c for s, c in mod.apply_op(
            mod.apply_op(term, mod.perturb_state), mod.h_state).items()}
        assert len(terms) <= 4, 'Unexpected HPL term'
    return sum_vectors(*terms), terms


def augment(vec):
    out = defaultdict(int)
    for (A, mask, lam), c in vec.items():
        exponents = tuple(a - ((mask >> i) & 1) for i, a in enumerate(A))
        assert min(exponents) >= 0
        out[exponents, mask] += c
    return clean(out)


def axis_restriction(vec):
    return {s: c for s, c in vec.items()
            if not s[1] & 30 and all(a == 0 for a in s[0][1:])}


def linadd(a, b):
    return (a[0]+b[0], a[1]+b[1])


def add_linear(out, key, coefficient):
    out[key] = linadd(out.get(key, (0, 0)), coefficient)


def derivative_twisted(form):
    """Return x0^(-5n) d(x0^(5n) form), with coefficients a+b*n."""
    out = {}
    for (powers, mask), c in form.items():
        for i in range(5):
            if mask & (1 << i):
                continue
            sg = (-1)**((mask & ((1 << i)-1)).bit_count())
            if powers[i]:
                pp = list(powers); pp[i] -= 1
                add_linear(out, (tuple(pp), mask | (1 << i)),
                           (sg*c*powers[i], 0))
            if i == 0:
                pp = list(powers); pp[0] -= 1
                assert pp[0] >= 0
                add_linear(out, (tuple(pp), mask | 1), (0, sg*5*c))
    return clean(out)


def wedge_dW(form):
    """Multiply a form with linear-in-n coefficients on the left by dW."""
    partials = {
        0: [((0, 1, 1, 1, 1), 1)],
    }
    for i in range(1, 5):
        fermat = [0]*5; fermat[i] = 4
        mixed = [1]*5; mixed[i] = 0
        partials[i] = [(tuple(fermat), 5), (tuple(mixed), 1)]
    out = {}
    for (powers, mask), c in form.items():
        for i, coeffs in partials.items():
            if mask & (1 << i):
                continue
            sg = (-1)**((mask & ((1 << i)-1)).bit_count())
            for monomial, coeff in coeffs:
                pp = tuple(a+b for a, b in zip(powers, monomial))
                add_linear(out, (pp, mask | (1 << i)),
                           (sg*coeff*c[0], sg*coeff*c[1]))
    return clean(out)


def plain_to_linear(form):
    return {s: (c, 0) for s, c in form.items()}


def fine_degree(form):
    degrees = set()
    for (powers, mask), coeff in form.items():
        A = tuple(a + ((mask >> i) & 1) for i, a in enumerate(powers))
        assert len({a % 5 for a in A}) == 1
        degrees.add(mask.bit_count() - 2*sum(A)//5)
    assert len(degrees) == 1
    return degrees.pop()


def serial(form):
    return [{'powers': list(powers), 'exterior': [i for i in range(5) if mask & (1 << i)],
             'coefficient': list(c) if isinstance(c, tuple) else c}
            for (powers, mask), c in sorted(form.items())]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--hpl-helper', type=Path,
                    default=Path(__file__).with_name('integral_hh_compute.py'))
    ap.add_argument('--output', type=Path,
                    default=Path(__file__).with_name('residual_connes_exact.json'))
    args = ap.parse_args()
    hpl = load_helper(args.hpl_helper)
    v, v_terms = hpl_lift(hpl, (4, 0, 0, 0))
    w, w_terms = hpl_lift(hpl, (1, 0, 1, 0))
    for name, vec in [('v', v), ('w', w)]:
        assert not sum_vectors(hpl.apply_op(vec, hpl.fermat_state),
                               hpl.apply_op(vec, hpl.perturb_state)), name
        assert not axis_restriction(vec), name
        assert all(mask & 30 for A, mask, lam in vec), name

    alpha = augment(v)
    expected_alpha = {
        ((4, 3, 3, 3, 3), 30): 625,
        ((4, 0, 4, 4, 4), 29): 125,
        ((5, 0, 1, 5, 5), 27): 25,
        ((6, 0, 0, 5, 5), 30): -25,
    }
    assert alpha == expected_alpha
    omega = augment(w)
    assert omega == {((0, 0, 0, 0, 0), 31): 625}
    assert not wedge_dW(plain_to_linear(alpha))
    assert not derivative_twisted(omega)

    derivative = derivative_twisted(alpha)
    expected_derivative = {
        ((3, 3, 3, 3, 3), 31): (2500, 3125),
        ((5, 0, 0, 5, 5), 31): (-125, -125),
    }
    assert derivative == expected_derivative
    beta = {
        ((3, 2, 2, 2, 2), 30): (2500, 3125),
        ((6, 0, 0, 0, 5), 30): (25, 25),
        ((5, 0, 0, 1, 5), 23): (25, 25),
    }
    assert wedge_dW(beta) == derivative
    assert fine_degree(alpha) == -4
    assert fine_degree(omega) == 3
    assert fine_degree(derivative) == -3
    assert fine_degree(beta) == -2
    report = {
        'arithmetic': 'exact integers; linear symbolic n',
        'v_hpl_term_state_counts': [len(t) for t in v_terms],
        'w_hpl_term_state_counts': [len(t) for t in w_terms],
        'v_total_states': len(v), 'w_total_states': len(w),
        'v_exterior_supports': sorted({tuple(i for i in range(5) if mask & (1 << i))
                                       for A, mask, lam in v}),
        'axis_v_zero': True, 'axis_w_zero': True,
        'v_and_w_integral_cycles': True,
        'alpha_identity_augmentation': serial(alpha),
        'omega_identity_augmentation': serial(omega),
        'dW_wedge_alpha_zero': True,
        'd_twisted_alpha': serial(derivative),
        'beta_n_after_factoring_x0_5n': serial(beta),
        'uniform_boundary_identity': True,
        'd_twisted_top_form_zero': True,
        'fine_degrees_at_n_zero': {'alpha': -4, 'omega': 3,
                                   'd_alpha': -3, 'beta': -2},
        'scope': ('These checks establish the finite algebraic identities. '
                  'Actual Connes vanishing additionally uses rational sector '
                  'mixed HKR, the one-dimensional identity homology, and '
                  'integer torsionfree descent, as proved in the v19 text.'),
    }
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({'passed': True, 'output': str(args.output),
                      'v_states': len(v), 'w_states': len(w),
                      'uniform_in_n': True}))


if __name__ == '__main__':
    main()
