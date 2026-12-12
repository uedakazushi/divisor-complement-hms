"""Exact finite check of the Fermat-quintic H^3 diagonal characters.

The proof is geometric (finite quotient by mu_5); this script independently
checks the residue/Jacobian description. Only standard-library arithmetic.
"""

import itertools
import json
from pathlib import Path


def main():
    rows = []
    totals = [0] * 5
    for q in range(4):
        counts = [0] * 5
        for exponents in itertools.product(range(4), repeat=5):
            if sum(exponents) == 5 * q:
                counts[(exponents[0] + 1) % 5] += 1
        rows.append({
            "hodge_type": [3 - q, q],
            "jacobian_degree": 5 * q,
            "dimension": sum(counts),
            "mu5_exponent_multiplicities": counts,
        })
        totals = [a + b for a, b in zip(totals, counts)]
    assert [r["dimension"] for r in rows] == [1, 101, 101, 1]
    assert totals == [0, 51, 51, 51, 51]
    assert sum(totals) == 204
    output = {
        "variety": "x0^5+x1^5+x2^5+x3^5+x4^5=0 in P4",
        "automorphism": "x0 -> zeta5*x0; x1,x2,x3,x4 fixed",
        "character_exponent": "b0+1 modulo 5",
        "rows": rows,
        "total_mu5_exponent_multiplicities": totals,
        "invariant_H3_dimension": totals[0],
        "all_checks_passed": True,
    }
    target = Path(__file__).with_name("quintic_symmetry_exact.json")
    target.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
