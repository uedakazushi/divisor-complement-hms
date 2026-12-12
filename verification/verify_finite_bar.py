#!/usr/bin/env python3
"""Exact finite bookkeeping for the v21 nonminimal bar-transfer model.

This checks the length bound, coefficient-word expansion, and integral chain
ranks.  It does not verify Polishchuk--Positselski's theorem, the actual mixed
comparison, or any value of the unknown c_j.
"""
from itertools import combinations, product
from math import comb
from pathlib import Path
import json


def compositions(n, width=5):
    if width == 1:
        yield (n,)
        return
    for a in range(n + 1):
        for rest in compositions(n - a, width - 1):
            yield (a,) + rest


def rank_formula(q):
    result = 0
    by_length = {}
    for k in range(6):
        if (k - q) % 2:
            continue
        n = (k - q) // 2
        if n < 0:
            continue
        a = comb(n - k + 4, 4) if n >= k else 0
        a += sum(comb(n - r + 4, 4) for r in range(1, 5) if n >= r)
        by_length[k] = comb(5, k) * a
        result += by_length[k]
    return result * 625, by_length


def rank_enumerated(q):
    count = 0
    for k in range(6):
        if (k - q) % 2:
            continue
        n = (k - q) // 2
        for r in range(5):
            if n < r:
                continue
            for b in compositions(n - r):
                A = tuple(r + 5 * t for t in b)
                assert sum(A) == 5 * n
                for J in combinations(range(5), k):
                    if all(A[i] >= 1 for i in J):
                        count += 1
    return count * 625


def main():
    ranks = []
    for q in range(3, -15, -1):
        rank, by_length = rank_formula(q)
        assert rank == rank_enumerated(q)
        ranks.append({"homological_degree": q, "rank": rank,
                      "monomials_by_exterior_length": by_length})
    assert rank_formula(-4)[0] == 353750
    assert rank_formula(-12)[0] == 6347500

    # Read each tuple from left to right in p X_1 h ... h X_l i.
    words = []
    by_u = {r: [] for r in range(4)}
    for length in range(1, 8):
        allowed = [k for k in range(6) if k + 2 * length - 1 <= 5]
        if length >= 4:
            assert allowed == []
            continue
        for word in product(("W", "B"), repeat=length):
            u_power = word.count("B")
            item = {"operators": "".join(word), "sign": (-1)**(length-1),
                    "u_power": u_power,
                    "exterior_increase": 2 * length - 1,
                    "allowed_source_lengths": allowed}
            words.append(item)
            by_u[u_power].append(item)
    assert [len(by_u[r]) for r in range(4)] == [3, 6, 4, 1]
    assert by_u[3][0]["allowed_source_lengths"] == [0]

    # The inverse of 1+G2+G4 modulo filtration increase 6.
    noncomm = {(): 1, (2,): 1, (4,): 1}
    inverse = {(): 1, (2,): -1, (2, 2): 1, (4,): -1}
    for left, right in ((noncomm, inverse), (inverse, noncomm)):
        answer = {}
        for a, ca in left.items():
            for b, cb in right.items():
                if sum(a + b) <= 5:
                    answer[a + b] = answer.get(a + b, 0) + ca * cb
        answer = {a: c for a, c in answer.items() if c}
        assert answer == {(): 1}

    result = {"status": "passed", "scope": "exact finite bookkeeping only",
              "actual_cj_evaluated": False, "rank_degrees_checked": len(ranks),
              "chain_ranks": ranks, "transfer_words": words,
              "primitive_marker_inverse_checked": True,
              "maximum_bar_length": 5, "maximum_u_degree": 3,
              "spectral_sequence_dr_vanish_for_r_gt_3": "not asserted"}
    target = Path(__file__).with_name("finite_bar_exact.json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": "passed", "output": target.name,
                      "rank_degrees_checked": len(ranks),
                      "transfer_words": len(words),
                      "actual_cj_evaluated": False}))


if __name__ == "__main__":
    main()
