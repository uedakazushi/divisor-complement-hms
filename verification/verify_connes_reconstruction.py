#!/usr/bin/env python3
"""Exact arithmetic checks for the v8 Connes reconstruction statements.

Uses the v7 boundary lattice certificate as input.  All ranks are measured by
Gaussian elimination over the stated prime field, not assigned from the rank
formula.  The 448-dimensional examples reproduce the compatible arithmetic
models of the v7 verifier; they are NOT asserted to be explicit geometric
markings of H^2(E;Z).  The geometric cubic is separately recomputed from the
stored ambient intersection matrix.

Usage:
  python verify_connes_reconstruction.py [output.json] [--source source.json]
Only Python's standard library is required.
"""

import argparse
import hashlib
import json
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path


def determinant(matrix):
    """Exact Bareiss elimination, for the small integer matrices."""
    a = [list(row) for row in matrix]
    n = len(a)
    if n == 0:
        return 1
    sign, previous = 1, 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        value = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * value - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
            a[i][k] = 0
        previous = value
    return sign * a[-1][-1]


def matvec(matrix, vector):
    return [sum(a * b for a, b in zip(row, vector)) for row in matrix]


def rank_mod_prime(matrix, prime):
    """Ordinary row elimination, including singular matrices."""
    a = [[entry % prime for entry in row] for row in matrix]
    rows, columns = len(a), len(a[0]) if a else 0
    rank = 0
    for column in range(columns):
        pivot = next((i for i in range(rank, rows) if a[i][column]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inverse = pow(a[rank][column], -1, prime)
        if inverse != 1:
            a[rank][column:] = [(v * inverse) % prime
                                for v in a[rank][column:]]
        for i in range(rank + 1, rows):
            factor = a[i][column]
            if factor:
                a[i][column] = 0
                for j in range(column + 1, columns):
                    a[i][j] = (a[i][j] - factor * a[rank][j]) % prime
        rank += 1
        if rank == rows:
            break
    return rank


def codimension_one_minors_gcd(matrix):
    n, result = len(matrix), 0
    for row, column in product(range(n), repeat=2):
        minor = [[matrix[i][j] for j in range(n) if j != column]
                 for i in range(n) if i != row]
        result = gcd(result, abs(determinant(minor)))
    return result


def check_small_lattices(source, primes):
    records = []
    integral_reconstruction_checks = 0
    for case_number, case in enumerate(source["small_lattice_checks"]):
        gram, h, kernel = case["gram"], case["h0"], case["kernel_basis_columns"]
        n = len(gram)
        assert gram == [list(row) for row in zip(*gram)]
        assert abs(determinant(gram)) == 1 and gcd(*h) == 1
        covector = matvec(gram, h)
        norm = sum(x * y for x, y in zip(covector, h))
        assert norm == case["D"] and norm > 0
        assert all(sum(covector[i] * kernel[i][j] for i in range(n)) == 0
                   for j in range(n - 1))
        # The stored kernel columns span the saturated integer kernel.
        maximal_minor_gcd = 0
        for omitted in range(n):
            maximal_minor_gcd = gcd(
                maximal_minor_gcd,
                abs(determinant([kernel[i] for i in range(n) if i != omitted])))
        assert maximal_minor_gcd == 1

        presentation = [kernel[i] + [h[i]] for i in range(n)]
        assert abs(determinant(presentation)) == norm
        measured_ranks = {}
        for prime in primes:
            # h is nonzero modulo every p, so quotienting its line subtracts 1.
            measured = rank_mod_prime(presentation, prime) - 1
            expected = n - 1 - int(norm % prime == 0)
            assert measured == expected
            measured_ranks[str(prime)] = measured

        multiplicities = sorted({item["m"] for item in case["checks"]
                                 if item["k"] == 1})
        reconstruction = []
        for m in multiplicities:
            ph = [kernel[i] + [m * h[i]] for i in range(n)]
            order = abs(determinant(ph))
            assert codimension_one_minors_gcd(ph) == 1
            assert order == m * norm
            d = sum((m * x) * (m * y) for x, y in zip(covector, h))
            assert m * order == d
            integral_reconstruction_checks += 1
            reconstruction.append({"m": m, "d": d, "torsion_coker_B": order})
        records.append({"source_case": case_number, "rank_L": n,
                        "primitive_norm_d": norm,
                        "measured_connes_ranks": measured_ranks,
                        "integral_reconstruction": reconstruction})
    return records, integral_reconstruction_checks


def valuation(number, prime):
    value = 0
    while number % prime == 0:
        value += 1
        number //= prime
    return value


def check_geometric_examples(source, primes):
    records = []
    for case in source["geometric_calculation"]["examples"]:
        h_ambient = case["E_class"]
        ambient_gram = case["ambient_gram"]
        pairings = matvec(ambient_gram, h_ambient)
        d = sum(x * y for x, y in zip(h_ambient, pairings))
        c, q = case["c2X_E"], case["chi_E"]
        assert d == case["d"] and d + c == q and gcd(*h_ambient) == 1
        n = q - 2
        positive, negative = case["signature_E"]
        signature = positive - negative
        assert positive + negative == n and 3 * signature == d - 2 * q

        # Reproduce the characteristic-vector arithmetic model used in v7.
        threes = (d - signature) // 8
        assert 8 * threes == d - signature and 0 <= threes < positive
        h = [3] * threes + [1] * (n - threes)
        signs = [1] * positive + [-1] * negative
        covector = [sign * x for sign, x in zip(signs, h)]
        assert sum(x * y for x, y in zip(h, covector)) == d
        pivot = next(i for i in range(n) if h[i] == covector[i] == 1)
        other = [i for i in range(n) if i != pivot]

        # K_j=e_j-lambda_j*e_pivot.  Rows "other,pivot" make [K,h]
        # an arrow matrix.  The upper-left (n-1)-minor is exactly the identity.
        presentation = [
            [int(i == j) for j in other] + [h[i]] for i in other
        ]
        presentation.append([-covector[j] for j in other] + [h[pivot]])
        reduced_last_entry = (h[pivot] +
                              sum(covector[j] * h[j] for j in other))
        assert reduced_last_entry == d
        matrix_digest = hashlib.sha256(
            json.dumps(presentation, separators=(",", ":")).encode()).hexdigest()
        measured_ranks = {}
        for prime in primes:
            measured = rank_mod_prime(presentation, prime) - 1
            assert measured == q - 3 - int(d % prime == 0)
            measured_ranks[str(prime)] = measured
        # Free UCT applies in the stated primitive, H_2-torsion-free setting.
        low = case["SH_low_degree_datum_conditional_on_BV_comparison"]
        assert (n, n - 1) == (low["rank_SH4"], low["rank_SH5"])
        assert low["torsion_SH4_order"] == 1
        assert low["torsion_coker_Delta5_order"] == d
        records.append({
            "E_class": h_ambient, "ambient_gram": ambient_gram,
            "d_recomputed": d, "c2X_E": c, "chi_E": q,
            "dim_HH_minus2": n - 1, "dim_HH_minus1": n,
            "measured_connes_ranks": measured_ranks,
            "integer_coker_B": {"free_rank": 1, "cyclic_torsion_order": d},
            "Hilbert_polynomial_n3_n": [str(Fraction(d, 6)),
                                       str(Fraction(c, 12))],
            "compatible_arithmetic_model": {
                "not_claimed_to_be_geometric_lattice_marking": True,
                "signature": [positive, negative],
                "positive_coordinates_equal_to_3": threes,
                "all_other_coordinates_equal_to_1": n - threes,
                "pivot": pivot, "matrix_shape": [n, n],
                "presentation_matrix_sha256": matrix_digest,
                "Smith_of_presentation": {"unit_count": n - 1,
                                           "last_factor": d},
                "Smith_of_B": {"unit_count": n - 2, "last_factor": d,
                               "extra_zero_target_rows": 1},
            },
            "p3_power_coefficient_cokernel": [
                {"exponent_a": a, "free_R_order": 3**a,
                 "other_cyclic_order": 3**min(a, valuation(d, 3))}
                for a in range(1, 5)],
        })
    assert [row["measured_connes_ranks"]["5"] for row in records] == [446, 447]
    assert [row["measured_connes_ranks"]["11"] for row in records] == [447, 446]
    return records


def locate_source(explicit):
    if explicit:
        return Path(explicit)
    here = Path(__file__).resolve().parent
    candidates = [here / "boundary_bv_lattice_exact.json"]
    return next((path for path in candidates if path.is_file()), candidates[0])


def main():
    if not __debug__:
        raise RuntimeError("Run without -O; verification uses assertions.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?",
                        default=str(Path(__file__).with_name(
                            "connes_reconstruction_exact.json")))
    parser.add_argument("--source")
    args = parser.parse_args()
    source_path = locate_source(args.source)
    raw = source_path.read_bytes()
    source = json.loads(raw)
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    small, integral_count = check_small_lattices(source, primes)
    examples = check_geometric_examples(source, primes)
    report = {
        "status": "all exact arithmetic checks passed",
        "input_certificate": source_path.name,
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "primes_checked": primes,
        "small_integer_lattices": small,
        "integral_reconstruction_count": integral_count,
        "prime_field_rank_checks": (len(small) + len(examples)) * len(primes),
        "geometric_examples": examples,
        "scope": (
            "Finite exact arithmetic only. The geometric cubic is recomputed "
            "from the existing ambient intersection matrices. The explicit "
            "448-dimensional matrices are compatible arithmetic models, not "
            "claimed geometric markings. Floer/Connes comparison, Morita "
            "invariance and free-coefficient base change use the accompanying "
            "proofs; this script does not prove them."),
    }
    Path(args.output).write_text(json.dumps(report, indent=2, ensure_ascii=False)
                                + "\n", encoding="utf-8")
    print(f"PASS: {len(small)} integer lattice matrices; "
          f"{integral_count} m,d reconstruction checks.")
    print(f"PASS: {report['prime_field_rank_checks']} exact prime-field rank checks.")
    print("PASS: F5 ranks = (446, 447); F11 ranks = (447, 446).")
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
