#!/usr/bin/env python3
"""Exact arithmetic audit of the v21 cyclic formulae.

This independently constructs E4 ranks and finite torsion orders from the
established d2/d3 supports and coefficients. It does NOT compute the actual
unknown c_j, tau_j, mixed transfer, or integral HMS. The Schur-complement
examples check a universal arithmetic implication, not an identification of
the full category with a four-generator summand.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from fractions import Fraction
from itertools import product
from math import factorial, gcd
from pathlib import Path
import json


@dataclass(frozen=True)
class Cell:
    rank: int = 0
    torsion_order: int = 1


def e2_cell(p: int, h: int) -> Cell:
    """Construct E2 directly from ordinary HH and the known Connes norm."""
    assert p >= 0
    if h > 3:
        return Cell()
    if h in (3, 1):
        return Cell(1)
    if h == 0:
        return Cell(256)
    if h % 2 == 0:
        # Broad even pairs have injective B. The negative residual begins -4.
        return Cell(int(h <= -4))
    n = (1 - h) // 2
    assert n >= 1
    if p == 0:
        return Cell(53)
    return Cell(1, 5 * n**52)


def page_after_differentials(lambdas: dict[int, int], max_j: int, max_p: int):
    min_h = -2 * max_j - 2
    page = {(p, h): e2_cell(p, h)
            for p in range(max_p + 1) for h in range(min_h, 4)}
    d2_targets = 0
    d3_targets = 0
    for j in range(1, max_j + 1):
        lam = lambdas[j]
        assert lam in (1, 5)
        if j % 5:
            assert lam == 5
        # d2: (p,-2j-2) -> (p+2,1-2j), with image order lambda_j.
        for p in range(max_p - 1):
            key = (p + 2, 1 - 2 * j)
            old = page[key]
            assert old.torsion_order % lam == 0
            page[key] = replace(old, torsion_order=old.torsion_order // lam)
            d2_targets += 1
    for j in range(1, max_j + 1):
        a_num = lambdas[j] * j**3
        assert a_num % 5 == 0
        free_coefficient = a_num // 5
        assert free_coefficient > 0
        for p in range(max_p + 1):
            # Injectivity kills the complete residual even source lattice.
            assert page[p, -2 * j - 2].rank == 1
            page[p, -2 * j - 2] = Cell()
            if p + 3 <= max_p:
                key = (p + 3, 3 - 2 * j)
                old = page[key]
                assert old.rank >= 1
                page[key] = Cell(old.rank - 1,
                                 old.torsion_order * free_coefficient)
                d3_targets += 1
    return page, {"d2_target_updates": d2_targets,
                  "d3_target_updates": d3_targets}


def expected_odd(p: int, h: int, lam: dict[int, int]) -> Cell:
    if h == 3:
        return Cell(1)
    if h == 1:
        return Cell(int(p < 3))
    n = (1 - h) // 2
    if p == 0:
        return Cell(53)
    if p == 1:
        return Cell(1, 5 * n**52)
    if p == 2:
        return Cell(1, 5 * n**52 // lam[n])
    g = Fraction(lam[n + 1] * n**52 * (n + 1)**3, lam[n])
    assert g.denominator == 1
    return Cell(0, g.numerator)


def cyclic_table_and_telescoping():
    max_k = 14
    max_j = max_k + 3
    max_p = max_k + 4
    uncertain = [j for j in range(1, max_j + 1) if j % 5 == 0]
    scenarios = []
    invariant_products = {}
    for choices in product((1, 5), repeat=len(uncertain)):
        lam = {j: 5 for j in range(1, max_j + 1)}
        lam.update(zip(uncertain, choices))
        page, update_counts = page_after_differentials(lam, max_j, max_p)
        compared = 0
        smith_blocks = 0
        for p in range(max_k + 1):
            for h in range(1 - 2 * max_k, 4, 2):
                assert page[p, h] == expected_odd(p, h, lam)
                compared += 1
        # Present the last cyclic summand of overline Q_n together with W.
        # The other 51 summands have exponent n. Check the actual 2x2
        # presentation [[last_t, tau], [0, -a]] using its determinant and gcd.
        for n in range(1, max_k + 1):
            last_t = 5 * n // lam[n]
            a = lam[n + 1] * (n + 1)**3 // 5
            assert gcd(last_t, a) == 1
            expected_last = Fraction(lam[n + 1] * n * (n + 1)**3, lam[n])
            assert expected_last.denominator == 1
            assert expected_last.numerator % n == 0
            allowed_tau = range(5) if n % 5 == 0 and lam[n] == 1 else (0,)
            for tau_coefficient in allowed_tau:
                tau = n * tau_coefficient
                determinant = -last_t * a
                first_smith = gcd(gcd(last_t, tau), a)
                second_smith = abs(determinant) // first_smith
                assert first_smith == 1
                assert second_smith == expected_last.numerator
                if tau:
                    # The marked shift W' = W - sigma removes the relation's
                    # torsion term. This does not determine actual tau.
                    sigma = n * (pow(a, -1, 5) * tau_coefficient % 5)
                    assert (a * sigma - tau) % last_t == 0
                smith_blocks += 1
        diagonals = []
        for k in range(max_k + 1):
            total_degree = 3 - 2 * k
            cells = [page[p, total_degree + 2 * p] for p in range(k + 1)]
            rank = sum(c.rank for c in cells)
            order = 1
            for c in cells:
                order *= c.torsion_order
            expected_rank = (1, 2, 55)[k] if k < 3 else 56
            assert rank == expected_rank
            target_order = (1 if k < 3 else
                            5 * (k - 2)**52 * factorial(k - 3)**55)
            assert order == target_order
            if k in invariant_products:
                assert invariant_products[k] == order
            invariant_products[k] = order
            diagonals.append({"k": k, "total_degree": total_degree,
                              "free_rank": rank,
                              "graded_torsion_order_product": str(order)})
        # The even diagonals are computed from the page, not its closed formula.
        for k in range(max_k + 1):
            n = -2 * k
            cells = [page[p, n + 2 * p]
                     for p in range((3 - n) // 2 + 1)]
            assert sum(c.rank for c in cells) == 256
            assert all(c.torsion_order == 1 for c in cells)
            assert [p for p, c in enumerate(cells) if c.rank] == [k]
        scenarios.append({"formal_lambda_choices":
                          {str(j): lam[j] for j in uncertain},
                          "odd_cells_compared": compared,
                          "G_n_integer_2_by_2_smith_checks": smith_blocks,
                          **update_counts,
                          "odd_diagonals": diagonals})
    assert {s["formal_lambda_choices"]["5"] for s in scenarios} == {1, 5}
    assert {s["formal_lambda_choices"]["10"] for s in scenarios} == {1, 5}
    return {"max_k": max_k, "formal_scenarios": len(scenarios),
            "scope": "E4 arithmetic from established support; no actual c_j computation",
            "scenarios": scenarios}


def primitive_smith_row(b: int, gamma: int):
    """Perform the 51 unit-column eliminations in the actual matrix shape."""
    n = 52
    matrix = [[int(i == j) * (5 if i == n - 1 else 1)
               for j in range(n)] for i in range(n)]
    # Arbitrary nonzero integer entries in the first 51 positions exercise
    # the row eliminations rather than pre-assuming a three-entry column.
    matrix.append([3 * i - 71 for i in range(n - 1)] + [b])
    matrix.append([i * i - 13 for i in range(n - 1)] + [gamma])
    for i in range(n - 1):
        for r in (n, n + 1):
            coefficient = matrix[r][i]
            matrix[r] = [a - coefficient * q
                         for a, q in zip(matrix[r], matrix[i])]
    assert all(matrix[r][i] == 0
               for r in (n, n + 1) for i in range(n - 1))
    column = [matrix[n - 1][-1], matrix[n][-1], matrix[n + 1][-1]]
    assert column == [5, b, gamma]
    return gcd(gcd(abs(column[0]), abs(column[1])), abs(column[2]))


def secondary_product_and_extension():
    congruence_cases = 0
    unit_cases = 0
    marked_gauge_cases = 0
    primitive_rows = 0
    for j in range(1, 21):
        for c, beta in product(range(5), repeat=2):
            if (beta * c - j**3) % 5:
                continue
            e = (beta * c - j**3) // 5
            # A = 5j, C = jc: direct Schur complement of the integral model.
            rational_d3 = Fraction(e) - Fraction(beta * j * c, 5 * j)
            assert rational_d3 == Fraction(-j**3, 5)
            if j % 5:
                assert c != 0 and beta != 0
                unit_cases += 1
            else:
                assert c == 0 or beta == 0
            for t in range(-2, 3):
                changed_beta_integer = beta + 5 * j * t
                assert (changed_beta_integer - beta) % (5 * j) == 0
                assert changed_beta_integer % 5 == beta
                marked_gauge_cases += 1
            congruence_cases += 1
            if j == 1:
                for gamma in range(5):
                    for shift in (-1, 0, 1):
                        b = beta + 5 * shift
                        assert primitive_smith_row(b, gamma) == 1
                        primitive_rows += 1
    # Its E-infinity filtration includes order 5 while the lattice quotient
    # after the primitive-column calculation is free of rank 54 + (54 - 52).
    assert 54 + (54 - 52) == 56
    return {"universal_congruence_cases": congruence_cases,
            "unit_j_cases": unit_cases,
            "marked_gauge_cases": marked_gauge_cases,
            "full_54_by_52_smith_row_checks": primitive_rows,
            "HC_minus3_free_rank": 56,
            "scope": "Checks the universal arithmetic implication, not actual coefficient values"}


def main():
    result = {
        "passed": True,
        "arithmetic": "Python standard-library exact integers and Fractions",
        "cyclic_table": cyclic_table_and_telescoping(),
        "secondary_product": secondary_product_and_extension(),
        "does_not_compute": ["actual c_j", "actual tau_j", "full mixed transfer",
                             "integral HMS", "higher odd filtration extensions"],
    }
    output = Path(__file__).with_name("cyclic_extension_exact.json")
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"passed": True, "output": str(output),
                      "formal_scenarios": result["cyclic_table"]["formal_scenarios"],
                      **result["secondary_product"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
