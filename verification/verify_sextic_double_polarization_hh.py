#!/usr/bin/env python3
"""Exact low-degree equivariant Hochschild calculation for the sextic 2D mirror.

Potential: W=sum(x_i**6)+u*prod(x_i).  Input theorem:
Lekili--Ueda (2022), Theorem 3.1 / formula (3.7),
equivalently Ballard--Favero--Katzarkov's equivariant Koszul formula.
This program verifies finite linear algebra and character enumeration, not HMS.
All matrix ranks are over Q. No sampled group elements or floating arithmetic.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json

WEIGHTS = (2, 1, 1, 1, 1)
DEGREE = 6
ZERO = (0,) * 5


def rational_rank(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    if not a:
        return 0
    pivot_row = 0
    for column in range(len(a[0])):
        pivot = next((r for r in range(pivot_row, len(a)) if a[r][column]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][column]
        a[pivot_row] = [x / scale for x in a[pivot_row]]
        for r in range(pivot_row + 1, len(a)):
            scale = a[r][column]
            if scale:
                a[r] = [x - scale * y for x, y in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == len(a):
            break
    return pivot_row


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def unit(i, power=1):
    return tuple(power if j == i else 0 for j in range(5))


def weighted_monomials(degree, variables=tuple(range(5)), bounds=None):
    if degree < 0:
        return []
    out = []

    def recur(at, remaining, powers):
        if at == len(variables):
            if remaining == 0:
                out.append(tuple(powers))
            return
        i = variables[at]
        upper = remaining // WEIGHTS[i]
        if bounds is not None and i in bounds:
            upper = min(upper, bounds[i])
        for value in range(upper + 1):
            powers[i] = value
            recur(at + 1, remaining - value * WEIGHTS[i], powers)
        powers[i] = 0

    recur(0, degree, [0] * 5)
    return out


def trivial_character(exponents, plus=True):
    # On ker(chi), t0=(t1*t2*t3*t4)^(-1).  The annihilator of
    # {k in (Z/6)^4 : sum(k) even} is {0, (3,3,3,3)}.
    residues = tuple((exponents[i] - exponents[0]) % 6 for i in range(1, 5))
    return residues == (0,) * 4 or (plus and residues == (3,) * 4)


def differential_polynomials():
    result = []
    for i in range(5):
        cross = tuple(0 if j == i else 1 for j in range(5))
        terms = [(cross, 1)]
        if i:
            terms.append((unit(i, 5), 6))
        result.append(terms)
    return result


def koszul_weight_piece(chi_power, plus=True):
    bases = []
    for k in range(6):
        basis = []
        for wedge in combinations(range(5), k):
            degree = DEGREE * chi_power - sum(DEGREE - WEIGHTS[i] for i in wedge)
            for monomial in weighted_monomials(degree):
                char = tuple(monomial[i] - (i in wedge) for i in range(5))
                if trivial_character(char, plus):
                    basis.append((wedge, monomial))
        bases.append(basis)
    differentials = []
    dW = differential_polynomials()
    for k in range(1, 6):
        targets = {x: i for i, x in enumerate(bases[k - 1])}
        matrix = [[0 for _ in bases[k]] for _ in bases[k - 1]]
        for column, (wedge, monomial) in enumerate(bases[k]):
            for at, i in enumerate(wedge):
                smaller = wedge[:at] + wedge[at + 1:]
                for exponent, coefficient in dW[i]:
                    key = (smaller, add(monomial, exponent))
                    assert key in targets
                    matrix[targets[key]][column] += (-1) ** at * coefficient
        differentials.append(matrix)
    for k in range(4):
        assert all(sum(differentials[k][i][j] * differentials[k + 1][j][l]
                       for j in range(len(bases[k + 1]))) == 0
                   for i in range(len(bases[k])) for l in range(len(bases[k + 2])))
    ranks = [rational_rank(matrix) for matrix in differentials]
    homology = []
    for k in range(6):
        outgoing = ranks[k - 1] if k else 0
        incoming = ranks[k] if k < 5 else 0
        homology.append(len(bases[k]) - outgoing - incoming)
    return {"chi_power": chi_power, "chain_dimensions": list(map(len, bases)),
            "differential_ranks": ranks, "homology_dimensions": homology}


def twisted_sectors(plus=True):
    tally = Counter()
    by_type = Counter()
    group_count = narrow_count = narrow_t0_fixed = 0
    for k in product(range(6), repeat=4):
        if plus and sum(k) % 2:
            continue
        group_count += 1
        if k == (0,) * 4:
            continue
        fixed = ([0] if sum(k) % 6 == 0 else []) + [i + 1 for i, ki in enumerate(k) if ki == 0]
        moving = [i for i in range(5) if i not in fixed]
        codimension = len(moving)
        if all(k):
            narrow_count += 1
            narrow_t0_fixed += (0 in fixed)
        contributions = {2: 0, 3: 0}
        for t in (2, 3):
            for koszul_minus in (0, 1):
                if koszul_minus and 0 not in fixed:
                    continue
                twice_u = t - codimension - koszul_minus
                if twice_u % 2:
                    continue
                u = twice_u // 2
                degree = 6 * u + sum(WEIGHTS[i] for i in moving) + 2 * koszul_minus
                bounds = {i: 4 for i in fixed if i}
                for monomial in weighted_monomials(degree, tuple(fixed), bounds):
                    char = tuple(monomial[i] - (i in moving) - (i == 0) * koszul_minus
                                 for i in range(5))
                    if trivial_character(char, plus):
                        contributions[t] += 1
        if all(k):
            assert contributions == {2: 0, 3: 1}
        else:
            assert contributions == {2: 0, 3: 0}
        for t, number in contributions.items():
            tally[t] += number
        by_type[(len(fixed), 0 in fixed, contributions[2], contributions[3])] += 1
    return {"group_order": group_count, "narrow_count": narrow_count,
            "narrow_t0_fixed": narrow_t0_fixed, "HH2": tally[2], "HH3": tally[3],
            "sector_types": [{"fixed_dimension": f, "x0_fixed": z, "HH2_each": a,
                              "HH3_each": b, "count": n}
                             for (f, z, a, b), n in sorted(by_type.items())]}


def verify():
    report = {}
    for plus in (True, False):
        identity2 = koszul_weight_piece(1, plus)
        identity3 = koszul_weight_piece(2, plus)
        sectors = twisted_sectors(plus)
        hh2 = identity2["homology_dimensions"][0] + sectors["HH2"]
        hh3 = identity3["homology_dimensions"][1] + sectors["HH3"]
        expected = (1, 313) if plus else (0, 625)
        assert (hh2, hh3) == expected
        report["Gamma_plus" if plus else "Gamma_full"] = {
            "identity_degree_chi": identity2,
            "identity_degree_2chi": identity3,
            "twisted_sectors": sectors,
            "HH2": hh2, "HH3": hh3, "difference": hh3 - hh2}
    assert report["Gamma_plus"]["twisted_sectors"]["narrow_count"] == (5**4 + 1) // 2
    print(json.dumps(report, indent=2))
    print("PASS: exact Koszul ranks and every diagonal sector; HH2=1, HH3=313, difference=312.")


if __name__ == "__main__":
    verify()
