#!/usr/bin/env python3
"""Independent exact certificate for the auxiliary norm/intersection pairing.

Checks the integral cyclic pairing, all 625 group-ring orbit coefficients,
relation descent, and the sign of the stated Pham cup formula. It does not
identify this auxiliary pairing with an actual categorical cyclic pairing,
nor verify a geometric HMS functor or the unknown higher operations.
"""
from itertools import product
from pathlib import Path
import json


def phi(a):
    return (1, -1, 0, 0, 0)[a % 5]


def matmul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def transpose(a):
    return [list(col) for col in zip(*a)]


def product_int(xs):
    out = 1
    for x in xs:
        out *= x
    return out


def norm_coefficient(a):
    # B([x],1) = - beta_M(Nx,1), N = sum_{s=0}^4 T^s.
    return -sum(product_int(phi(x-s) for x in a) for s in range(5))


def pham_coefficient(a):
    # Eliminate t4 = (t1*t2*t3)^(-1), keeping exactly the chosen generator 1.
    reduced = [(a[i] - a[3]) % 5 for i in range(3)]
    return (-product_int(phi(x) for x in reduced)
            -product_int(phi(-x) for x in reduced))


def main():
    q = [[phi(a-b) for b in range(4)] for a in range(4)]
    qinv = [[int(a >= b) for b in range(4)] for a in range(4)]
    identity = [[int(a == b) for b in range(4)] for a in range(4)]
    t = [[0, 0, 0, -1], [1, 0, 0, -1],
         [0, 1, 0, -1], [0, 0, 1, -1]]
    assert q == [[1, 0, 0, 0], [-1, 1, 0, 0],
                 [0, -1, 1, 0], [0, 0, -1, 1]]
    assert matmul(q, qinv) == identity == matmul(qinv, q)
    assert matmul(matmul(transpose(t), q), t) == q
    assert all(phi(k + 1) == -phi(-k) for k in range(5))
    assert sum(phi(k) for k in range(5)) == 0

    tuples = list(product(range(5), repeat=4))
    coefficients = {a: norm_coefficient(a) for a in tuples}
    for a in tuples:
        value = coefficients[a]
        assert value == pham_coefficient(a)
        assert value == coefficients[tuple((-x) % 5 for x in a)]
        # Descend along the diagonal T-coinvariant relation.
        assert value == coefficients[tuple((x-1) % 5 for x in a)]
        for i in range(4):
            # Each Phi_5(t_i) relation is annihilated by the full norm form.
            relation = 0
            for k in range(5):
                shifted = list(a)
                shifted[i] = (shifted[i] + k) % 5
                relation += coefficients[tuple(shifted)]
            assert relation == 0

    # The tensor product of four unimodular 4x4 forms is unimodular;
    # the displayed integer inverse supplies its tensor-product inverse.
    result = {
        "passed": True,
        "arithmetic": "exact integers; Python standard library",
        "single_factor_matrix": q,
        "single_factor_integer_inverse": qinv,
        "single_factor_determinant": 1,
        "tensor_rank": 4**4,
        "tensor_determinant": 1,
        "full_H_orbit_coefficients_checked": len(tuples),
        "cyclotomic_relation_checks": 4*len(tuples),
        "diagonal_relation_checks": len(tuples),
        "symmetry_checks": len(tuples),
        "pham_formula_sign": "negative sum of the two triple products",
        "marking": "1 in each cyclotomic factor maps to t_i-1 in I(C5)",
        "primary_source": {
            "authors": "D. Gvirtz and A. N. Skorobogatov",
            "title": "Cohomology and the Brauer groups of diagonal surfaces",
            "result": "Lemma 2.1 and Proposition 2.4",
            "url": "https://eprints.gla.ac.uk/284299/1/284299.pdf",
        },
        "categorical_scope": "auxiliary ordinary lattice pairing only",
        "does_not_verify": ["actual Hochschild/cyclic pairing", "HMS functor",
                            "higher mixed operations", "c_j or tau_j values"],
        "J_isomorphism": "proved from primitivity and unimodularity in text, not inferred from this finite certificate",
    }
    output = Path(__file__).with_name("norm_intersection_audit_exact.json")
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"passed": True, "output": str(output),
                      "orbit_coefficients": len(tuples),
                      "relation_checks": 5*len(tuples)}))


if __name__ == "__main__":
    main()
