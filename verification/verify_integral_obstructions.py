#!/usr/bin/env python3
"""Exact checks for v16's two ordinary mixed-complex obstructions.

Only the standard library is used. All identities are verified over Z, so the
same identities specialize to every commutative coefficient ring. This checks
the explicit algebra in the proofs, not the external complex HMS/cyclic
comparison or the asserted integral MF groups (which remain unproved).
"""

from collections import Counter
from itertools import product
import argparse
import json
from pathlib import Path


def add(*terms):
    out = Counter()
    for vector, factor in terms:
        for key, value in vector.items():
            out[key] += factor * value
    return {key: value for key, value in out.items() if value}


def apply(operator, vector):
    return add(*[(operator(key), value) for key, value in vector.items()])


def singleton(key):
    return {key: 1}


# One factor Q: four vertices v_0,...,v_3 in cohomological degree 0 and
# three edges e_0,...,e_2 in degree 1, numbered 0,...,6.
def degree_one(key):
    return int(key >= 4)


def d_one(key):
    if key >= 4:
        return {}
    out = {}
    if key > 0:
        out[key + 3] = 1
    if key < 3:
        out[key + 4] = -1
    return out


def h_one(key):
    return {j: 1 for j in range(key - 3, 4)} if key >= 4 else {}


def projection_one(key):
    return {j: 1 for j in range(4)} if key == 0 else {}


TENSOR_BASIS = list(product(range(7), repeat=4))
UNIT_TENSOR = {key: 1 for key in product(range(4), repeat=4)}


def d_tensor(key):
    out = {}
    preceding_degree = 0
    for index in range(4):
        sign = (-1) ** preceding_degree
        for new, coefficient in d_one(key[index]).items():
            target = key[:index] + (new,) + key[index + 1 :]
            out = add((out, 1), ({target: coefficient}, sign))
        preceding_degree += degree_one(key[index])
    return out


def h_tensor(key):
    # H = h x 1 x 1 x 1 + P x h x 1 x 1 + ... + P x P x P x h.
    # P kills every basis element except v_0, so nonzero prefixes have
    # degree 0 and their Koszul sign is +1.
    out = {}
    for index in range(4):
        if any(value != 0 for value in key[:index]):
            continue
        for prefix in product(range(4), repeat=index):
            for new, coefficient in h_one(key[index]).items():
                target = prefix + (new,) + key[index + 1 :]
                out = add((out, 1), ({target: coefficient}, 1))
    return out


def projection_tensor(key):
    return UNIT_TENSOR.copy() if key == (0, 0, 0, 0) else {}


def check_tensor_contraction():
    for key in range(7):
        assert apply(d_one, d_one(key)) == {}
        assert add((apply(d_one, h_one(key)), 1),
                   (apply(h_one, d_one(key)), 1)) == add(
                       (singleton(key), 1), (projection_one(key), -1))
    for key in TENSOR_BASIS:
        assert apply(d_tensor, d_tensor(key)) == {}
        assert add((apply(d_tensor, h_tensor(key)), 1),
                   (apply(h_tensor, d_tensor(key)), 1)) == add(
                       (singleton(key), 1), (projection_tensor(key), -1))
        assert apply(h_tensor, h_tensor(key)) == {}
        assert apply(h_tensor, projection_tensor(key)) == {}
        assert apply(projection_tensor, h_tensor(key)) == {}
    ranks = Counter(sum(degree_one(x) for x in key) for key in TENSOR_BASIS)
    assert [ranks[i] for i in range(5)] == [256, 768, 864, 432, 81]
    assert sum((-1) ** i * ranks[i] for i in range(5)) == 1
    assert apply(d_tensor, UNIT_TENSOR) == {}
    return {
        "tensor_basis_checked": len(TENSOR_BASIS),
        "cochain_ranks": [ranks[i] for i in range(5)],
        "identities": ["d^2=0", "dH+Hd=1-ip", "H^2=0", "Hi=0", "pH=0"],
        "cohomology_over_Z": {"0": "Z", "positive_degrees": "0"},
    }


# The tensor-length-one summand of the ordinary 3-CY completion, expressed
# using the cochain model above. D has homological degree 2-|q|; E has 3-|q|.
# b_D=d, b_E=-d and B(Dq)=Eq. No completed tensor algebra is being tested.
def b_completion(key):
    tag, tensor = key
    return {(tag, target): value * (1 if tag == "D" else -1)
            for target, value in d_tensor(tensor).items()}


def B_completion(key):
    tag, tensor = key
    return {("E", tensor): 1} if tag == "D" else {}


def h_completion(key):
    tag, tensor = key
    return {(tag, target): value * (1 if tag == "D" else -1)
            for target, value in h_tensor(tensor).items()}


def projection_completion(key):
    tag, tensor = key
    return {(tag, target): value for target, value in projection_tensor(tensor).items()}


def check_completion_summand():
    for tag in ("D", "E"):
        for tensor in TENSOR_BASIS:
            key = (tag, tensor)
            assert apply(b_completion, b_completion(key)) == {}
            assert apply(B_completion, B_completion(key)) == {}
            assert add((apply(b_completion, B_completion(key)), 1),
                       (apply(B_completion, b_completion(key)), 1)) == {}
            assert add((apply(b_completion, h_completion(key)), 1),
                       (apply(h_completion, b_completion(key)), 1)) == add(
                           (singleton(key), 1), (projection_completion(key), -1))
            assert add((apply(B_completion, h_completion(key)), 1),
                       (apply(h_completion, B_completion(key)), 1)) == {}
    casimir = {("D", key): 1 for key in UNIT_TENSOR}
    CY_class = {("E", key): 1 for key in UNIT_TENSOR}
    assert apply(B_completion, casimir) == CY_class
    assert apply(b_completion, casimir) == apply(b_completion, CY_class) == {}
    assert casimir[("D", (0, 0, 0, 0))] == 1
    assert CY_class[("E", (0, 0, 0, 0))] == 1
    return {
        "mixed_basis_checked": 2 * len(TENSOR_BASIS),
        "identities": ["b^2=0", "B^2=0", "bB+Bb=0", "bH+Hb=1-ip", "BH+HB=0"],
        "homology_over_Z": {"2": "Z", "3": "Z", "all_other_degrees": "0"},
        "Connes_B_HH2_to_HH3": [[1]],
        "scope": "The actual tensor-length-one small-model summand; not the full MF category",
    }


SMALL_DEGREES = {"z": -6, "t1": -5, "y1": -4, "t2": -3, "y2": -2, "x": -1}
SMALL_b = {"y1": {"t1": 1}, "y2": {"t2": 1}}
SMALL_B = {"z": {"t1": 1}, "y1": {"t2": 1}, "y2": {"x": 1}}
SMALL_h = {"t1": {"y1": 1}, "t2": {"y2": 1}}


def check_cubic_block():
    b = lambda key: SMALL_b.get(key, {})
    B = lambda key: SMALL_B.get(key, {})
    h = lambda key: SMALL_h.get(key, {})
    for key, degree in SMALL_DEGREES.items():
        assert all(SMALL_DEGREES[t] == degree - 1 for t in b(key))
        assert all(SMALL_DEGREES[t] == degree + 1 for t in B(key))
        assert apply(b, b(key)) == apply(B, B(key)) == {}
        assert add((apply(b, B(key)), 1), (apply(B, b(key)), 1)) == {}
        projected = singleton(key) if key in ("z", "x") else {}
        assert add((apply(b, h(key)), 1), (apply(h, b(key)), 1)) == add(
            (singleton(key), 1), (projected, -1))

    def d_poly(key):
        power, name = key
        return add(({(power, target): value for target, value in b(name).items()}, 1),
                   ({(power + 1, target): value for target, value in B(name).items()}, 1))

    corrected = {(0, "z"): 1, (1, "y1"): -1, (2, "y2"): 1}
    assert all(SMALL_DEGREES[name] - 2 * power == -6 for power, name in corrected)
    result = apply(d_poly, corrected)
    assert result == {(3, "x"): 1}
    return {
        "generators_and_homological_degrees": SMALL_DEGREES,
        "mixed_identities_over_Z": True,
        "ordinary_homology_over_Z": {"-6": "Z z", "-1": "Z x"},
        "identity": "(b+uB)(z-u*y1+u^2*y2)=u^3*x",
        "first_nonzero_transgression": {"page": 3, "source": "HH_-6", "target": "u^3 HH_-1", "coefficient": 1},
        "scope": "An explicit mixed complex realizing d3; no map to the full MF category is asserted",
    }


def check_directed_paths():
    vertices = list(product(range(4), repeat=4))
    path_count = 0
    diagonal_count = 0
    for source in vertices:
        for target in vertices:
            if not all(left <= right for left, right in zip(source, target)):
                continue
            path_count += 1
            if source == target:
                diagonal_count += 1
            else:
                assert sum(source) < sum(target)
    assert path_count == 10**4 and diagonal_count == 4**4
    return {
        "vertices": len(vertices),
        "path_basis": path_count,
        "diagonal_paths": diagonal_count,
        "every_nonidentity_path_strictly_increases_height": True,
        "consequence": "No positive normalized relative Hochschild chain can close cyclically",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("integral_obstructions_exact.json"),
                        help="Write the exact-check report to this JSON file")
    args = parser.parse_args()
    report = {
        "status": "PASS",
        "coefficient_ring": "Z (all coefficient-ring specializations follow)",
        "tensor_A4_cochain_contraction": check_tensor_contraction(),
        "ordinary_CY_completion_length_one": check_completion_summand(),
        "strict_cubic_transgression_block": check_cubic_block(),
        "directed_path_check": check_directed_paths(),
        "limitations": [
            "Does not prove an integral HMS comparison",
            "Does not prove HH_-1(G_Z)=Z^53 or coker B=Z plus Z/5",
            "Does not replace the fine diagonalizable grading group by a constant finite group",
            "Does not compute completed or second-kind Hochschild homology",
        ],
    }
    output = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
