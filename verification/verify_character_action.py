#!/usr/bin/env python3
"""Exact integral transfer of the four character generators in degrees -2,-1.

The equations are checked on finite free Z[z]-heads, not by truncating z.
Requires the bundled integral_hh_compute.py in the same directory.
"""
from collections import defaultdict
from pathlib import Path
import json
import sys
import time

here = Path(__file__).resolve().parent
import integral_hh_compute as c


def include_perturbed(head):
    vec = c.include_state(head)
    out = defaultdict(int)
    for k in range(30):
        if not vec:
            return c.cleaned(out)
        c.addto(out, vec)
        vec = {s: -n for s, n in c.apply_op(c.apply_op(vec, c.perturb_state), c.h_state).items()}
    raise AssertionError('The known finite perturbation bound was exceeded.')


def project_perturbed(vec):
    out = defaultdict(int)
    for k in range(30):
        if not vec:
            return c.cleaned(out)
        c.addto(out, c.apply_op(vec, c.project_state))
        vec = {s: -n for s, n in c.apply_op(c.apply_op(vec, c.h_state), c.perturb_state).items()}
    raise AssertionError('The known finite perturbation bound was exceeded.')


def character(vec, i):
    return {(A, mask, c.shifted(lam, c.PGEN[i])): n
            for (A, mask, lam), n in vec.items()}


def run():
    started = time.monotonic()
    out = {'scope': 'Exact character transfer in ordinary HH; no Connes formula is assumed.',
           'degrees': {}, 'passed': True}
    for degree in (-2, -1, 0):
        heads = c.basis(degree)
        assertions = 0
        for head in heads:
            included = include_perturbed(head)
            for i in range(1, 5):
                actual = project_perturbed(character(included, i))
                expected = c.apply_op(character(c.include_state(head), i), c.project_state)
                assert actual == expected, (degree, head, i, actual, expected)
                assertions += 1
        out['degrees'][str(degree)] = {'heads': len(heads), 'character_generators': 4,
                                       'exact_column_equalities': assertions}
    out['seconds'] = round(time.monotonic() - started, 3)
    return out


if __name__ == '__main__':
    result = run()
    dest = Path(sys.argv[1]) if len(sys.argv) > 1 else here / 'character_action_exact.json'
    dest.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
