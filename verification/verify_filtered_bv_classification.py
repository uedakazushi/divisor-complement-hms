#!/usr/bin/env python3
"""Exact finite checks for the v8 filtered BV classification.

Only the Python standard library is used.  The proof for arbitrary ranks and
all powers of s is in filtered_bv_classification.tex; finite enumeration here
checks the signs, nonzero off-diagonal blocks, and degenerate rank cases.
No truncation is applied to products or to the BV operator.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
import json
from pathlib import Path


Monomial = tuple[str, int]
Vector = dict[Monomial, int]


def add(*terms: tuple[int, Vector]) -> Vector:
    result: defaultdict[Monomial, int] = defaultdict(int)
    for scalar, vector in terms:
        for monomial, coefficient in vector.items():
            result[monomial] += scalar * coefficient
    return {monomial: coefficient for monomial, coefficient in result.items()
            if coefficient}


def determinant(matrix: list[list[int]]) -> Fraction:
    n = len(matrix)
    work = [[Fraction(value) for value in row] for row in matrix]
    result = Fraction(1)
    for column in range(n):
        pivot = next((row for row in range(column, n)
                      if work[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            result = -result
        value = work[column][column]
        result *= value
        for row in range(column + 1, n):
            multiplier = work[row][column] / value
            for index in range(column + 1, n):
                work[row][index] -= multiplier * work[column][index]
    return result


def nonsingular_symmetric_matrix(n: int) -> list[list[int]]:
    """U^t diag(1,-1,...) U, with U upper unitriangular and dense."""
    upper = [[int(i == j) if i >= j else i + j + 1
              for j in range(n)] for i in range(n)]
    diagonal = [1 if i % 2 == 0 else -1 for i in range(n)]
    return [[sum(upper[t][i] * diagonal[t] * upper[t][j]
                 for t in range(n)) for j in range(n)] for i in range(n)]


class CupBV:
    def __init__(self, a: int, k: int, g: int, *, nonzero_k: bool = True,
                 nonzero_eta: bool = True, matrix: list[list[int]] | None = None):
        self.a, self.k, self.g = a, k, g
        self.q = nonsingular_symmetric_matrix(a + k) if matrix is None else matrix
        self.matrix_k = [[((i + 1) * (j + 1) + int(i == j))
                          if nonzero_k else 0
                          for j in range(a)] for i in range(a)]
        self.eta = {("P" + str(i), 0): (-1) ** i * (i + 1)
                    for i in range(g)} if nonzero_eta else {}
        self.base = (["1"] + ["A" + str(i) for i in range(a)]
                     + ["B" + str(i) for i in range(k)]
                     + ["C" + str(i) for i in range(k)]
                     + ["D" + str(i) for i in range(a)] + ["T"])
        self.base_degree = {"1": 0, "A": 2, "B": 3, "C": 4,
                            "D": 5, "T": 7, "P": 3}
        self.base_weight = {"1": 0, "A": 0, "B": 0, "C": 1,
                            "D": 1, "T": 1, "P": 0}
        assert determinant(self.q) != 0
        assert all(self.q[i][j] == self.q[j][i]
                   for i in range(a + k) for j in range(a + k))

    def degree(self, x: Monomial) -> int:
        return self.base_degree[x[0][0]] + 2 * x[1]

    def weight(self, x: Monomial) -> int:
        return self.base_weight[x[0][0]] + x[1]

    def basis(self, max_power: int) -> list[Monomial]:
        return ([(name, power) for name in self.base
                 for power in range(max_power + 1)]
                + [("P" + str(i), 0) for i in range(self.g)])

    @lru_cache(maxsize=None)
    def monomial_product(self, x: Monomial, y: Monomial) -> Monomial | None:
        name_x, power_x = x
        name_y, power_y = y
        power = power_x + power_y
        if name_x == "1":
            return None if name_y.startswith("P") and power else (name_y, power)
        if name_y == "1":
            return None if name_x.startswith("P") and power else (name_x, power)
        pair = {name_x[0], name_y[0]}
        if pair in ({"A", "D"}, {"B", "C"}) and name_x[1:] == name_y[1:]:
            return ("T", power)
        return None

    def multiply(self, x: Vector, y: Vector) -> Vector:
        result: defaultdict[Monomial, int] = defaultdict(int)
        for monomial_x, coefficient_x in x.items():
            for monomial_y, coefficient_y in y.items():
                product = self.monomial_product(monomial_x, monomial_y)
                if product is not None:
                    # Every nonzero product has an even factor or the unit.
                    result[product] += coefficient_x * coefficient_y
        return {monomial: coefficient for monomial, coefficient in result.items()
                if coefficient}

    def m_column(self, column: int, extra_power: int = 0) -> Vector:
        result = {}
        for row in range(self.k):
            if self.q[row][column]:
                result[("C" + str(row), extra_power)] = self.q[row][column]
        for row in range(self.a):
            if self.q[self.k + row][column]:
                result[("A" + str(row), extra_power + 1)] = self.q[self.k + row][column]
        return result

    @lru_cache(maxsize=None)
    def delta_monomial(self, x: Monomial) -> tuple[tuple[Monomial, int], ...]:
        name, power = x
        if name == "1":
            result = self.eta if power == 2 else {}
        elif name.startswith("B") and power:
            result = add((power, self.m_column(int(name[1:]), power - 1)))
        elif name.startswith("D"):
            index = int(name[1:])
            extra = {("A" + str(row), power + 1): power * self.matrix_k[row][index]
                     for row in range(self.a) if power * self.matrix_k[row][index]}
            result = add((power + 1, self.m_column(self.k + index, power)),
                         (1, extra))
        else:
            result = {}
        return tuple(sorted(result.items()))

    def delta(self, x: Vector) -> Vector:
        return add(*[(coefficient, dict(self.delta_monomial(monomial)))
                     for monomial, coefficient in x.items()])

    def seven_term(self, x: Monomial, y: Monomial, z: Monomial) -> bool:
        vx, vy, vz = {x: 1}, {y: 1}, {z: 1}
        px, py = self.degree(x) % 2, self.degree(y) % 2
        xy, yz, xz = self.multiply(vx, vy), self.multiply(vy, vz), self.multiply(vx, vz)
        lhs = self.delta(self.multiply(xy, vz))
        rhs = add(
            (1, self.multiply(self.delta(xy), vz)),
            ((-1) ** px, self.multiply(vx, self.delta(yz))),
            (-1 if ((px - 1) * py) % 2 else 1, self.multiply(vy, self.delta(xz))),
            (-1, self.multiply(self.delta(vx), yz)),
            (-(-1) ** px, self.multiply(self.multiply(vx, self.delta(vy)), vz)),
            (-(-1) ** (px + py), self.multiply(xy, self.delta(vz))),
        )
        return lhs == rhs


def check_case(a: int, k: int, g: int, matrix: list[list[int]] | None = None) -> dict:
    ring = CupBV(a, k, g, matrix=matrix)
    basis = ring.basis(2)
    extended_basis = ring.basis(7)
    for x in extended_basis:
        image = ring.delta({x: 1})
        assert not ring.delta(image), ("square", (a, k, g), x)
        for y in image:
            assert ring.degree(y) == ring.degree(x) - 1
            assert ring.weight(y) <= ring.weight(x)
        if ring.weight(x) == 0:
            assert not image
    triples = 0
    for x in basis:
        for y in basis:
            for z in basis:
                assert ring.seven_term(x, y, z), ("seven_term", (a, k, g), x, y, z)
                triples += 1
    # Associativity of the actual cup multiplication is checked independently.
    associativity_checks = 0
    for x in basis:
        for y in basis:
            for z in basis:
                vx, vy, vz = {x: 1}, {y: 1}, {z: 1}
                assert ring.multiply(ring.multiply(vx, vy), vz) == ring.multiply(vx, ring.multiply(vy, vz))
                associativity_checks += 1
    # E_eta lowers the weight strictly and changes precisely s^2.
    no_eta = CupBV(a, k, g, nonzero_eta=False, matrix=matrix)
    eta_checks = 0
    for x in extended_basis:
        difference = add((1, ring.delta({x: 1})), (-1, no_eta.delta({x: 1})))
        assert difference == (ring.eta if x == ("1", 2) else {})
        assert all(ring.weight(y) < ring.weight(x) for y in difference)
        eta_checks += 1
    # Local winding-j formula when K=0, including both V and D summands.
    local = CupBV(a, k, g, nonzero_k=False, matrix=matrix)
    local_checks = 0
    for winding in range(1, 8):
        for alpha in range(k):
            actual = local.delta({("B" + str(alpha), winding): 1})
            expected = add((winding, local.m_column(alpha, winding - 1)))
            assert actual == expected
            local_checks += 1
        for index in range(a):
            actual = local.delta({("D" + str(index), winding - 1): 1})
            expected = add((winding, local.m_column(k + index, winding - 1)))
            assert actual == expected
            local_checks += 1
    # K is a genuine same-weight correction, detected already at winding two.
    correction_checks = 0
    for index in range(a):
        actual = ring.delta({("D" + str(index), 1): 1})
        expected = add((2, ring.m_column(k + index, 1)))
        difference = add((1, actual), (-1, expected))
        assert difference == {("A" + str(row), 2): ring.matrix_k[row][index]
                              for row in range(a) if ring.matrix_k[row][index]}
        assert difference and all(ring.weight(y) == 2 for y in difference)
        correction_checks += 1
    return {
        "a": a, "k": k, "g": g,
        "matrix_M": ring.q,
        "det_M": str(determinant(ring.q)),
        "basis_size_for_triples": len(basis),
        "seven_term_checks": triples,
        "associativity_checks": associativity_checks,
        "square_zero_degree_filtration_checks": len(extended_basis),
        "socle_deformation_checks": eta_checks,
        "local_bv_checks_K_zero": local_checks,
        "winding_two_detects_K_checks": correction_checks,
    }


def main() -> None:
    cases = [(0, 0, 2), (0, 1, 1), (1, 0, 1), (1, 1, 2),
             (2, 1, 1), (1, 2, 1), (2, 0, 0), (0, 2, 0), (2, 2, 2)]
    results = [check_case(*parameters) for parameters in cases]
    # The abstract classification needs only the full M to be nonsingular;
    # unlike the geometric subfamily, its BB and DD blocks may be singular.
    results.append(check_case(1, 1, 1, [[0, 1], [1, 0]]))
    keys = [key for key in results[0] if key.endswith("checks") or "checks_" in key]
    totals = {key: sum(case[key] for case in results) for key in keys}
    result = {
        "status": "PASS",
        "arithmetic": "exact integers, Fraction Gaussian determinant",
        "scope": "finite checks; arbitrary ranks and powers are proved in the TeX fragment",
        "parameter_families": len(results),
        "cases": results,
        "totals": totals,
    }
    destination = Path(__file__).with_name("filtered_bv_verification_exact.json")
    destination.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("PASS: filtered BV classification exact finite verification")
    print("Parameter families:", len(results))
    for key, value in totals.items():
        print(f"{key}: {value}")
    print("Checked edge cases a=0, k=0, a=k=0, and g=0.")
    print("No products or BV outputs were truncated.")
    print("Finite verification supplements, and does not replace, the general proof.")
    print("Certificate:", destination.name)


if __name__ == "__main__":
    main()
