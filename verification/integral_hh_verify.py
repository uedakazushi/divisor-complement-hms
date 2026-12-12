#!/usr/bin/env python3
"""Exact, all-order coefficient certificate for the v17 ordinary HH SDR.

Only the Python standard library is used.  The 520 tested columns generate
the whole head complex over Z[z]; none of the assertions is a truncation
in z.  The categorical ordinary-HH comparison is proved in the accompanying
text.  This file does not calculate or identify the Connes operator.
"""
from __future__ import annotations

from collections import defaultdict
from itertools import product
from math import comb
from pathlib import Path
import hashlib
import json

import integral_hh_compute as c


def matmul(a, b):
    return [[sum(x*y for x, y in zip(row, col))
             for col in zip(*b)] for row in a]


def matadd(a, b, sign=1):
    return [[x+sign*y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def single_factor():
    ident = eye(5)
    cyclic = [[int(i == (j+1) % 5) for j in range(5)] for i in range(5)]
    diff = matadd(ident, cyclic, -1)
    norm = [[1]*5 for _ in range(5)]
    h = [[int(j <= i <= 3) for j in range(5)] for i in range(5)]
    k = [[int(i == j == 4) for j in range(5)] for i in range(5)]
    e4aug = [[int(i == 4) for j in range(5)] for i in range(5)]
    nuc = [[int(j == 4) for j in range(5)] for i in range(5)]
    zero = [[0]*5 for _ in range(5)]
    assert matmul(diff, h) == matadd(ident, e4aug, -1)
    assert matmul(h, diff) == matadd(ident, nuc, -1)
    assert matmul(norm, k) == nuc
    assert matmul(k, norm) == e4aug
    assert matmul(h, k) == zero == matmul(k, h)
    assert matmul(diff, norm) == zero == matmul(norm, diff)
    return {"matrix_size": 5, "identities": 8, "arithmetic": "integers"}


def full_state(state):
    out = defaultdict(int)
    c.addto(out, c.fermat_state(state))
    c.addto(out, c.perturb_state(state))
    return c.cleaned(out)


def polynomial_square():
    # The five Ai all equal one make every exterior mask admissible.
    # Translation equivariance and the polynomial formulas make the same
    # identity valid for every character and every monomial exponent.
    for mask in range(32):
        vec = {((1, 1, 1, 1, 1), mask, 0): 1}
        first = c.apply_op(vec, full_state)
        assert all(c.full_degree(s) == c.full_degree(next(iter(vec)))-1
                   for s in first)
        assert not c.apply_op(first, full_state)
    return {"exterior_masks": 32,
            "scope": "polynomial identity; translation-equivariant"}


D4 = tuple(product(range(4), repeat=4))
ID4 = {v: i for i, v in enumerate(D4)}


def inverse_translation_column(m):
    # p^{-1}(e_j-e_4): -f_3 for j=0; f_{j-1}-f_3 otherwise.
    options = [([(j-1, 1)] if j else [])+[(3, -1)] for j in D4[m]]
    out = defaultdict(int)
    for factors in product(*options):
        digits = tuple(a for a, _ in factors)
        coeff = 1
        for _, a in factors:
            coeff *= a
        out[ID4[digits]] += coeff
    return c.cleaned(out)


def expected_column(head):
    r, k, eps, m = head
    if r == 0 and eps:
        out = defaultdict(int)
        out[(0, k, 0, m)] += 1
        for n, a in inverse_translation_column(m).items():
            out[(0, k, 0, n)] -= a
        return c.cleaned(out)
    if 1 <= r <= 3 and not eps:
        return {(r+1, k, 1, 0): 1}
    return {}


def head_certificate():
    # e and f have labels (0,0,0,m) and (0,1,1,m); r>0 heads have k=0.
    heads = [(0, 0, 0, m) for m in range(256)]
    heads += [(0, 1, 1, m) for m in range(256)]
    heads += [(r, 0, eps, 0) for r in range(1, 5) for eps in range(2)]
    assert len(heads) == 520
    iterations = defaultdict(int)
    peak = 0
    term_nonzero = [0]*4
    for head in heads:
        vec = c.include_state(head)
        assert c.apply_op(vec, c.project_state) == {head: 1}
        assert not c.apply_op(vec, c.fermat_state)
        assert not c.apply_op(vec, c.h_state)
        stopped = None
        for order in range(4):
            delta = c.apply_op(vec, c.perturb_state)
            projected = c.apply_op(delta, c.project_state)
            if order == 0:
                assert projected == expected_column(head), (head, projected)
            else:
                assert not projected, (head, order, projected)
            term_nonzero[order] += bool(projected)
            vec = c.apply_op(delta, c.h_state)
            peak = max(peak, len(delta), len(vec))
            if not vec and stopped is None:
                stopped = order+1
        assert not vec, (head, "(h delta)^4 i did not vanish")
        assert stopped is not None
        iterations[stopped] += 1
    return {
        "Z[z]_generators": len(heads),
        "z_degree": -2,
        "nonzero_p_delta_hdelta_power_columns": term_nonzero,
        "nilpotence_exponent_histogram": dict(sorted(iterations.items())),
        "maximum_intermediate_integer_states": peak,
        "identities": ["p i = 1", "d_F i = 0", "h i = 0",
                       "(h delta)^4 i = 0",
                       "p delta (h delta)^k i = 0 for 1 <= k <= 3",
                       "p delta i: f -> z(1-T)e; v_r -> w_(r+1), 1<=r<=3"],
        "scope": "all z powers, by Z[z]-linearity; no truncation"
    }


def analytic_transfer_formulas():
    """Check the separate closed formulas used in the written proof."""
    def shift(v, steps):
        return [v[(i-steps) % 5] for i in range(5)]

    def h(v):
        return [sum(v[:i+1]) if i < 4 else 0 for i in range(5)]

    def tensor_state(A, mask, factors, coefficient=1):
        out = {}
        for ds in c.DIGITS:
            a = coefficient
            for digit, factor in zip(ds, factors):
                a *= factor[digit]
            if a:
                out[(A, mask, c.INDEX[ds])] = a
        return out

    nu = [1]*5
    for m, digits in enumerate(D4):
        factors = [[int(i == j)-int(i == 4) for i in range(5)] for j in digits]
        u = [shift(v, -1) for v in factors]
        v = [shift(v, -2) for v in factors]
        j2 = h(u[1])
        alpha = u[0][4]
        even = tensor_state((1,1,1,1,1), 6,
                            [nu,j2,u[2],u[3]], -alpha)
        odd = defaultdict(int)
        c.addto(odd, tensor_state((6,1,1,1,1), 14,
                                 [nu,j2,v[2],v[3]], alpha))
        c.addto(odd, tensor_state((6,1,1,1,1), 22,
                                 [nu,j2,u[2],v[3]], alpha))
        for head, expected in [((0,0,0,m), even), ((0,1,1,m), c.cleaned(odd))]:
            vec = c.include_state(head)
            for _ in range(2):
                vec = c.apply_op(c.apply_op(vec, c.perturb_state), c.h_state)
            assert vec == expected, (head, "analytic broad square")
    a3 = [0,0,0,1,0]
    a4 = [0,0,0,0,1]
    g = [0,0,0,1,-1]
    expected = [
        tensor_state((5,0,5,5,5), 29, [a4,nu,nu,nu], -1),
        tensor_state((5,0,0,5,5), 24, [g,a4,nu,nu]),
    ]
    third = defaultdict(int)
    c.addto(third, tensor_state((6,1,1,6,6), 27, [a3,a4,nu,nu], -1))
    c.addto(third, tensor_state((6,1,1,6,6), 30, [a3,a3,nu,nu]))
    expected.append(c.cleaned(third))
    expected.append({})
    vec = c.include_state((4,0,0,0))
    for want in expected:
        vec = c.apply_op(c.apply_op(vec, c.perturb_state), c.h_state)
        assert vec == want, "analytic v4 formula"
    return {"broad_square_columns": 512, "v4_iterates": 4,
            "scope": "independent closed tensor formulas in the written proof"}


def integer_difference_smith():
    # Build T independently of the full character-cover transfer.
    cols = [inverse_translation_column(m) for m in range(256)]
    t = [[cols[j].get(i, 0) for j in range(256)] for i in range(256)]
    power = eye(256)
    for _ in range(5):
        # Sparse left multiplication by T.
        out = [[0]*256 for _ in range(256)]
        for k, col in enumerate(cols):
            for i, value in col.items():
                for j, entry in enumerate(power[k]):
                    if entry:
                        out[i][j] += value*entry
        power = out
    assert power == eye(256)
    a = matadd(eye(256), t, -1)
    n = len(a)
    pivots = 0
    while pivots < n:
        pivot = next(((i, j) for i in range(pivots, n)
                      for j in range(pivots, n) if abs(a[i][j]) == 1), None)
        if pivot is None:
            break
        i, j = pivot
        a[pivots], a[i] = a[i], a[pivots]
        for row in a:
            row[pivots], row[j] = row[j], row[pivots]
        if a[pivots][pivots] == -1:
            a[pivots] = [-x for x in a[pivots]]
        for i in range(pivots+1, n):
            q = a[i][pivots]
            if q:
                for j in range(pivots+1, n):
                    a[i][j] -= q*a[pivots][j]
                a[i][pivots] = 0
        for j in range(pivots+1, n):
            a[pivots][j] = 0
        pivots += 1
    assert pivots == 204
    assert all(not x for row in a[pivots:] for x in row[pivots:])
    return {"lattice_rank": 256, "T_order_divides": 5,
            "smith_units": pivots, "smith_zero_entries": n-pivots,
            "nonunit_entries": [],
            "method": "unimodular unit pivots, exact zero residual",
            "note": "this matrix is 1-T, not the Connes operator"}


def raw_count(j):
    by_exterior = {}
    for p in range(6):
        count = 0
        for r in range(5):
            numerator = p-2*r-j
            if numerator < 0 or numerator % 2:
                continue
            k = numerator//2-(p if r == 0 else 0)
            if k >= 0:
                count += comb(5, p)*comb(k+4, 4)
        if count:
            by_exterior[p] = count
    return {"monomials_by_exterior_length": by_exterior,
            "monomials": sum(by_exterior.values()),
            "chain_rank": 625*sum(by_exterior.values())}


def main():
    data = {
        "status": "PASS",
        "single_factor_SDR": single_factor(),
        "polynomial_differential_square": polynomial_square(),
        "uniform_finite_HPL": head_certificate(),
        "analytic_coefficient_formulas": analytic_transfer_formulas(),
        "integer_lattice": integer_difference_smith(),
        "fine_degree_counts": {j: raw_count(j) for j in range(-4, 4)},
        "residual_complex": {
            "module": "M[z]e + M[z]f + Z[z]w_1 + Z[z]v_4",
            "degrees": {"z": -2, "e": 0, "f": -1, "w_1": 3, "v_4": -4},
            "differential": "d f = z(1-T)e; all other generators closed",
            "HH_ranks": {"j>=4": 0, "3": 1, "2": 0, "1": 1,
                         "0": 256, "-1": 53, "-2": 52, "j<=-3": 53},
            "integral_torsion": "none"
        },
        "limits": [
            "The ordinary HH/MF comparison is the accompanying mathematical proof, not a numerical inference.",
            "Connes B and all higher cyclic operations are not calculated here.",
            "No constant-group replacement of mu_5 and no division by 5 are used.",
            "Arbitrary-base HH refers to the derived base-changed integral model; full MF over a singular base is not identified."
        ]
    }
    assert data["fine_degree_counts"][-1]["monomials"] == 91
    assert data["fine_degree_counts"][-1]["chain_rank"] == 56875
    for filename in ("integral_hh_compute.py", "integral_hh_verify.py"):
        data.setdefault("source_sha256", {})[filename] = hashlib.sha256(
            Path(__file__).with_name(filename).read_bytes()).hexdigest()
    output = Path(__file__).with_name("integral_hh_check.json")
    output.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"status": "PASS", "output": str(output),
                      "heads": 520, "ordinary_HH_minus_1_rank": 53,
                      "ordinary_HH_minus_2_rank": 52,
                      "Connes_comparison": "not claimed"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
