#!/usr/bin/env python3
"""Independent, uniform-in-n checks of the rational identity cyclic model.

Coefficients are integer polynomials in n. x0^(5n) is factored from each
form. No symbolic algebra package is used. This checks the identities;
the quasi-isomorphism and completion argument is in the audit note.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path


def norm(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return tuple(a)


def add(a, b):
    return norm(tuple((a[i] if i < len(a) else 0) +
                      (b[i] if i < len(b) else 0)
                      for i in range(max(len(a), len(b)))))


def scale(a, c):
    return norm(tuple(c*x for x in a))


def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return norm(out)


def put(out, key, coefficient):
    out[key] = add(out.get(key, ()), coefficient)
    if not out[key]:
        del out[key]


def form_add(a, b, coefficient=1):
    out = dict(a)
    for key, c in b.items():
        put(out, key, scale(c, coefficient))
    return out


def derivative(form):
    """x0^(-5n) d(x0^(5n) form), with the n twist differentiated."""
    out = {}
    for (powers, mask), c in form.items():
        for i in range(5):
            if mask & (1 << i):
                continue
            sg = (-1)**((mask & ((1 << i)-1)).bit_count())
            if powers[i]:
                pp = list(powers); pp[i] -= 1
                put(out, (tuple(pp), mask | (1 << i)), scale(c, sg*powers[i]))
            if i == 0:
                pp = list(powers); pp[0] -= 1
                assert pp[0] >= 0
                put(out, (tuple(pp), mask | 1), scale(mul(c, (0, 5)), sg))
    return out


def wedge_dW(form):
    partials = {0: [((0, 1, 1, 1, 1), 1)]}
    for i in range(1, 5):
        e = [0]*5; e[i] = 4
        p = [1]*5; p[i] = 0
        partials[i] = [(tuple(e), 5), (tuple(p), 1)]
    out = {}
    for (powers, mask), c in form.items():
        for i, monomials in partials.items():
            if mask & (1 << i):
                continue
            sg = (-1)**((mask & ((1 << i)-1)).bit_count())
            for monomial, a in monomials:
                pp = tuple(x+y for x, y in zip(powers, monomial))
                put(out, (pp, mask | (1 << i)), scale(c, sg*a))
    return out


def degree(form):
    ans = set()
    for powers, mask in form:
        A = tuple(a+((mask >> i) & 1) for i, a in enumerate(powers))
        assert len({a % 5 for a in A}) == 1
        ans.add(mask.bit_count()-2*sum(A)//5)
    assert len(ans) == 1
    return ans.pop()


def serial(form):
    return [{'powers': list(powers), 'exterior': [i for i in range(5) if mask & (1 << i)],
             'polynomial_coefficients_in_n': list(c)}
            for (powers, mask), c in sorted(form.items())]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--output', type=Path,
                    default=Path(__file__).with_name('identity_cyclic_exact.json'))
    args = ap.parse_args()
    A = mul((4, 5), (3, 5))
    square = mul((1, 1), (1, 1))
    cube = mul(square, (1, 1))
    quartic = mul(mul((1, 5), (2, 5)), A)
    alpha = {((4, 3, 3, 3, 3), 30): (625,),
             ((4, 0, 4, 4, 4), 29): (125,),
             ((5, 0, 1, 5, 5), 27): (25,),
             ((6, 0, 0, 5, 5), 30): (-25,)}
    beta = {((3, 2, 2, 2, 2), 30): scale((4, 5), 625),
            ((6, 0, 0, 0, 5), 30): scale((1, 1), 25),
            ((5, 0, 0, 1, 5), 23): scale((1, 1), 25)}
    gamma = {((2, 1, 1, 1, 1), 30): scale(A, 625),
             ((6, 0, 0, 0, 0), 30): scale(square, -25),
             ((5, 0, 0, 0, 1), 15): scale(square, 25)}
    eta = {((1, 0, 0, 0, 0), 30): scale(mul(A, (2, 5)), 625)}
    omega = {((0, 0, 0, 0, 0), 31): (625,)}
    assert not wedge_dW(alpha)
    assert derivative(alpha) == wedge_dW(beta)
    assert derivative(beta) == wedge_dW(gamma)
    cubic_remainder = form_add(derivative(gamma), wedge_dW(eta), -1)
    assert cubic_remainder == {((5, 0, 0, 0, 0), 31): scale(cube, -125)}
    quartic_remainder = {key: scale(c, -1) for key, c in derivative(eta).items()}
    assert quartic_remainder == {((0, 0, 0, 0, 0), 31): scale(quartic, -625)}
    assert not derivative(omega)
    assert [degree(f) for f in (alpha, beta, gamma, eta, omega)] == [-4, -2, 0, 2, 3]
    report = {
        'passed': True,
        'coefficient_arithmetic': 'integer polynomials in n; x0^(5n) factored',
        'identities': ['b(alpha)=0', 'd(alpha)=b(beta)', 'd(beta)=b(gamma)',
                       'd(gamma)-b(eta)=-125(n+1)^3*x0^5*Omega',
                       '-d(eta)=-625*product_r=1^4(5n+r)*Omega',
                       'd(omega)=0'],
        'gamma_after_factoring_x0_5n': serial(gamma),
        'eta_after_factoring_x0_5n': serial(eta),
        'u3_remainder': serial(cubic_remainder),
        'u4_remainder': serial(quartic_remainder),
        'fine_degrees_at_n_zero': {'alpha': -4, 'beta': -2,
                                   'gamma': 0, 'eta': 2, 'omega': 3},
        'normalized_rational_formula': (
            'D(a_(j-1))=-(j^3/5)*u^3*omega_j'
            '-product_r=1^4(5j-r)*u^4*omega_(j-1), j>=1'),
        'scope': ('The normalization omega_j=625*x0^(5j)*Omega is an '
                  'explicit form basis. No identification of this basis '
                  'with the primitive integral HH lattice is asserted.'),
    }
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({'passed': True, 'uniform_in_n': True, 'output': str(args.output)}))


if __name__ == '__main__':
    main()
