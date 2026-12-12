#!/usr/bin/env python3
"""Exact arithmetic audit of the CY3 divisor-complement research note.

Requires only Python >= 3.9.  No numerical library, fan certificate, or other
project file is read.  Polynomial coefficients and barycentric coordinates are
fractions.Fraction objects; finite lattice enumerations and determinants are
integer computations.

Run:
    python3 verify_numerics.py
    python3 verify_numerics.py --all-barycentric

The second command prints the barycentric coordinates of EVERY allowed junior
lattice point for the sextic and decic, including points outside the central
tetrahedron.  The complete enumeration is performed with either command.

Scope: this checks intersection/Chern arithmetic, group orders and types, Milnor
Euler identities, and the stated particular simplices.  The geometric theorems
used to interpret these numbers are assumptions of this arithmetic audit.
"""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import gcd, lcm, prod


def require(condition, message):
    """Use an explicit check so that python -O does not disable verification."""
    if not condition:
        raise AssertionError(message)


def equal(actual, expected, label):
    require(actual == expected, f"{label}: got {actual!r}; expected {expected!r}")


class ChowRing:
    """Dictionary polynomials in Q[x_i]/(x_i**(bounds_i+1))."""

    def __init__(self, names, bounds):
        self.names = tuple(names)
        self.bounds = tuple(bounds)
        equal(len(self.names), len(self.bounds), "ring arity")
        self.zero_exp = (0,) * len(self.names)

    def constant(self, value):
        return {self.zero_exp: Fraction(value)} if value else {}

    def variable(self, index):
        exponent = tuple(int(i == index) for i in range(len(self.names)))
        return {exponent: Fraction(1)}

    def add(self, *polynomials):
        answer = {}
        for polynomial in polynomials:
            for exponent, coefficient in polynomial.items():
                answer[exponent] = answer.get(exponent, Fraction(0)) + coefficient
        return {exponent: coefficient for exponent, coefficient in answer.items()
                if coefficient}

    def scale(self, polynomial, scalar):
        scalar = Fraction(scalar)
        return {exponent: coefficient * scalar
                for exponent, coefficient in polynomial.items()
                if coefficient * scalar}

    def multiply(self, left, right):
        answer = {}
        for p, a in left.items():
            for q, b in right.items():
                exponent = tuple(x + y for x, y in zip(p, q))
                if any(x > bound for x, bound in zip(exponent, self.bounds)):
                    continue
                answer[exponent] = answer.get(exponent, Fraction(0)) + a * b
        return {exponent: coefficient for exponent, coefficient in answer.items()
                if coefficient}

    def power(self, polynomial, exponent):
        answer = self.constant(1)
        for _ in range(exponent):
            answer = self.multiply(answer, polynomial)
        return answer

    def inverse_one_plus(self, linear):
        # The maximal nonzero degree of this ring is sum(bounds).
        answer, term = self.constant(1), self.constant(1)
        for _ in range(sum(self.bounds)):
            term = self.scale(self.multiply(term, linear), -1)
            answer = self.add(answer, term)
        equal(self.multiply(answer, self.add(self.constant(1), linear)),
              self.constant(1), "finite geometric inverse")
        return answer

    def degree(self, polynomial, degree):
        return {exponent: coefficient for exponent, coefficient in polynomial.items()
                if sum(exponent) == degree}

    def display(self, polynomial):
        terms = []
        for exponent in sorted(polynomial, reverse=True):
            coefficient = polynomial[exponent]
            monomial = "*".join(name if power == 1 else f"{name}^{power}"
                                for name, power in zip(self.names, exponent) if power)
            magnitude = abs(coefficient)
            body = monomial if magnitude == 1 and monomial else str(magnitude)
            if monomial and magnitude != 1:
                body += "*" + monomial
            if not terms:
                terms.append(("-" if coefficient < 0 else "") + body)
            else:
                terms.append((" - " if coefficient < 0 else " + ") + body)
        return "".join(terms) if terms else "0"


def ambient_hilbert_polynomial(dimensions, divisor, hypersurface):
    """Use the hypersurface exact sequence, independently of Chern numbers.

    chi(P^n,O(q)) = product_{j=1}^n (q+j)/j as a polynomial, also for q<0.
    Thus chi_X(mD) = chi_A(mD) - chi_A(mD-X).
    """
    ring = ChowRing(("m",), (sum(dimensions),))
    m = ring.variable(0)
    products = []
    for shift in ((0,) * len(dimensions), hypersurface):
        polynomial = ring.constant(1)
        for n, d, s in zip(dimensions, divisor, shift):
            for j in range(1, n + 1):
                factor = ring.add(ring.scale(m, Fraction(d, j)),
                                  ring.constant(Fraction(j - s, j)))
                polynomial = ring.multiply(polynomial, factor)
        products.append(polynomial)
    return ring, ring.add(products[0], ring.scale(products[1], -1))


def check_product_examples():
    examples = [
        {
            "name": "X1: (3,3) in P^2 x P^2; D=(1,2)",
            "names": ("a", "b"), "dimensions": (2, 2), "divisor": (1, 2),
            "c2": {(2, 0): 3, (1, 1): 9, (0, 2): 3},
            "c3": {(2, 1): -27, (1, 2): -27},
            "D3": {(2, 1): 6, (1, 2): 12},
            "c2D": {(2, 1): 15, (1, 2): 21},
            "integrals": {(2, 1): 3, (1, 2): 3},
            "numbers": (54, 108, -162, 162, -324, 1, 326),
        },
        {
            "name": "X2: (2,2,3) in P^1 x P^1 x P^2; D=(1,2,1)",
            "names": ("a", "b", "c"), "dimensions": (1, 1, 2),
            "divisor": (1, 2, 1),
            "c2": {(1, 1, 0): 4, (1, 0, 1): 6, (0, 1, 1): 6, (0, 0, 2): 3},
            "c3": {(1, 1, 1): -24, (1, 0, 2): -18, (0, 1, 2): -18},
            "D3": {(1, 1, 1): 12, (1, 0, 2): 3, (0, 1, 2): 6},
            "c2D": {(1, 1, 1): 22, (1, 0, 2): 9, (0, 1, 2): 12},
            "integrals": {(1, 1, 1): 3, (1, 0, 2): 2, (0, 1, 2): 2},
            "numbers": (54, 108, -144, 162, -306, 2, 309),
        },
    ]
    print("1. PRODUCT ANTICANONICAL HYPERSURFACES")
    for example in examples:
        dimensions, divisor = example["dimensions"], example["divisor"]
        ring = ChowRing(example["names"], dimensions)
        generators = [ring.variable(i) for i in range(len(dimensions))]
        hypersurface = tuple(n + 1 for n in dimensions)
        X = ring.add(*(ring.scale(x, d) for x, d in zip(generators, hypersurface)))
        D = ring.add(*(ring.scale(x, d) for x, d in zip(generators, divisor)))
        ambient = ring.constant(1)
        for x, n in zip(generators, dimensions):
            ambient = ring.multiply(ambient, ring.power(ring.add(ring.constant(1), x), n + 1))
        cX = ring.multiply(ambient, ring.inverse_one_plus(X))
        equal(ring.degree(cX, 1), {}, example["name"] + " c1")
        c2, c3 = ring.degree(cX, 2), ring.degree(cX, 3)
        D3, c2D = ring.power(D, 3), ring.multiply(c2, D)
        for label, polynomial in (("c2", c2), ("c3", c3), ("D3", D3), ("c2D", c2D)):
            equal(polynomial, example[label], example["name"] + " " + label)

        def integrate_on_X(polynomial):
            return ring.multiply(polynomial, X).get(dimensions, Fraction(0))

        for monomial, expected in example["integrals"].items():
            equal(integrate_on_X({monomial: Fraction(1)}), expected, "basic intersection")
        d, c, eX = map(integrate_on_X, (D3, c2D, c3))
        cD = ring.multiply(cX, ring.inverse_one_plus(D))
        equal(ring.degree(cD, 1), ring.scale(D, -1), "surface c1 by adjunction")
        eD = integrate_on_X(ring.multiply(ring.degree(cD, 2), D))
        equal(eD, d + c, "surface Euler via two adjunction computations")
        eU = eX - eD
        # Picard rank uses the Lefschetz theorem stated in the note.
        r = len(dimensions)
        b2U, b3U = r - 1, r - eX + d + c
        equal((d, c, eX, eD, eU, b2U, b3U), example["numbers"], "product invariants")
        equal(1 + b2U - b3U, eU, "Betti Euler identity")
        equal(gcd(*divisor), 1, "primitivity in ambient Picard lattice")
        hilbert_ring, hilbert = ambient_hilbert_polynomial(dimensions, divisor, hypersurface)
        equal(hilbert, {(3,): d / 6, (1,): c / 12}, "ambient exact sequence vs RR")
        equal(hilbert, {(3,): Fraction(9), (1,): Fraction(9)}, "Hilbert polynomial")
        equal(sum(hilbert.values()), 18, "chi(O_X(D))")
        print("\n" + example["name"])
        for label, polynomial in (("c2(X)", c2), ("c3(X)", c3), ("D^3 class", D3), ("c2(X)D class", c2D)):
            print(f"  {label:14s} = {ring.display(polynomial)}")
        print("  (D^3,c2D,eX,eD,eU,b2U,b3U) = "
              + coordinates_text((d, c, eX, eD, eU, b2U, b3U)))
        print(f"  chi(O_X(mD)) = {hilbert_ring.display(hilbert)} [also checked from ambient exact sequence]")


MODELS = [
    {"name": "quintic", "a": (5, 5, 5, 5), "cyclic": (5, 5, 5),
     "numbers": (5, 50, -200, 55, 256, -255, 125), "point_count": 56,
     "vertices": ((2, 1, 1, 1), (1, 2, 1, 1), (1, 1, 2, 1), (1, 1, 1, 2)),
     "det": 5, "covol": 5, "volume": 1},
    {"name": "sextic", "a": (3, 6, 6, 6), "cyclic": (3, 6, 6),
     "numbers": (3, 42, -204, 45, 250, -249, 108), "point_count": 50,
     "vertices": ((6, 0, 0, 0), (2, 2, 1, 1), (2, 1, 2, 1), (2, 1, 1, 2)),
     "det": 24, "covol": 12, "volume": 2},
    {"name": "double_octic", "a": (2, 8, 8, 8), "cyclic": (2, 8, 8),
     "numbers": (2, 44, -296, 46, 343, -342, 128), "point_count": 61,
     "vertices": ((8, 0, 0, 0), (4, 2, 1, 1), (4, 1, 2, 1), (4, 1, 1, 2)),
     "det": 32, "covol": 32, "volume": 1},
    {"name": "decic", "a": (2, 5, 10, 10), "cyclic": (10, 10),
     "numbers": (1, 34, -288, 35, 324, -323, 100), "point_count": 49,
     "vertices": ((10, 0, 0, 0), (0, 10, 0, 0), (5, 2, 2, 1), (5, 2, 1, 2)),
     "det": 300, "covol": 100, "volume": 3},
]


def kernel_and_residues(a, weights, h):
    """Enumerate the product map of roots of unity by integer exponents."""
    kernel, residues = [], Counter()
    for element in product(*(range(exponent) for exponent in a)):
        residue = sum(w * n for w, n in zip(weights, element)) % h
        residues[residue] += 1
        if residue == 0:
            kernel.append(element)
    equal(set(residues), set(range(h)), "surjectivity of the product map")
    equal(set(residues.values()), {prod(a) // h}, "equal product-map fibers")
    return kernel, residues


def check_bp_models():
    print("\n2. WEIGHTED BRIESKORN--PHAM MODELS")
    print(f"{'model':14s} {'D^3':>4s} {'c2D':>5s} {'eX':>6s} {'eD':>4s} {'mu':>5s} {'eU':>6s} {'|G|':>5s}")
    for model in MODELS:
        a = model["a"]
        h = lcm(*a)
        weights = tuple(h // exponent for exponent in a)
        projective_weights = (1,) + weights
        equal(sum(weights), h - 1, "non-CY type with added weight one")
        equal(sum(projective_weights), h, "anticanonical degree")
        ring = ChowRing(("H",), (4,))
        H, total = ring.variable(0), ring.constant(1)
        for weight in projective_weights:
            total = ring.multiply(total, ring.add(ring.constant(1), ring.scale(H, weight)))
        total = ring.multiply(total, ring.inverse_one_plus(ring.scale(H, h)))
        equal(ring.degree(total, 1), {}, "weighted c1")
        integral_H4 = Fraction(1, prod(projective_weights))
        d = h * integral_H4
        c = total.get((2,), Fraction(0)) * d
        eX = total.get((3,), Fraction(0)) * d
        surface_chern = ring.multiply(total, ring.inverse_one_plus(H))
        eD = surface_chern.get((2,), Fraction(0)) * d
        equal(eD, d + c, "weighted divisor Euler")
        # Count the basis monomials of the Jacobian quotient, rather than merely
        # assigning its claimed dimension: 0 <= exponent_i <= a_i-2.
        mu = sum(1 for _ in product(*(range(exponent - 1) for exponent in a)))
        equal(mu, prod(exponent - 1 for exponent in a), "Milnor Jacobian dimension")
        eU = eX - eD
        equal(eU, 1 - mu, "Milnor bouquet Euler vs Chern Euler")
        equal(1 - eX + d + c, mu, "b3(U) from complement formula with r=1")
        kernel, residues = kernel_and_residues(a, weights, h)
        group_order = len(kernel)
        equal(group_order, Fraction(prod(a), h), "group order formula")
        orders = Counter(lcm(*(exponent // gcd(exponent, n)
                               for exponent, n in zip(a, element))) for element in kernel)
        # The sizes of n-torsion for every divisor of h determine the type of a
        # finite abelian group of exponent dividing h.
        for n in range(1, h + 1):
            if h % n == 0:
                killed_by_n = sum(count for order, count in orders.items() if n % order == 0)
                equal(killed_by_n, prod(gcd(n, factor) for factor in model["cyclic"]),
                      f"{model['name']} finite group {n}-torsion")
        equal((d, c, eX, eD, mu, eU, group_order), model["numbers"], model["name"] + " table")
        # For these four models each nontrivial stabilizer support is a single
        # coordinate point: distinct weights >1 are pairwise coprime.
        heavy_weights = [w for w in projective_weights if w > 1]
        require(all(gcd(heavy_weights[i], heavy_weights[j]) == 1
                    for i in range(len(heavy_weights)) for j in range(i)),
                "nontrivial stabilizer support is not isolated")
        print(f"{model['name']:14s} " + " ".join(f"{str(x):>{width}}" for x, width in
              zip((d, c, eX, eD, mu, eU, group_order), (4, 5, 6, 4, 5, 6, 5))))
        print(f"  h={h}; weights={projective_weights}; c(TX) through degree 3 = "
              + ring.display({exponent: coefficient for exponent, coefficient in total.items()
                              if exponent[0] <= 3}))
        print(f"  G cyclic factors={model['cyclic']}; element-order counts={dict(sorted(orders.items()))}")
        model.update(h=h, weights=weights, group_order=group_order, residue_count=len(residues))


def determinant(matrix):
    """Leibniz determinant, using integer arithmetic (only 4! terms here)."""
    n = len(matrix)
    total = 0
    for permutation in permutations(range(n)):
        inversions = sum(permutation[i] > permutation[j] for i in range(n) for j in range(i + 1, n))
        total += (-1 if inversions % 2 else 1) * prod(matrix[i][permutation[i]] for i in range(n))
    return total


def inverse_matrix(matrix):
    """Exact Gauss--Jordan inverse, independently of the determinant routine."""
    n = len(matrix)
    rows = [[Fraction(x) for x in row] + [Fraction(i == j) for j in range(n)]
            for i, row in enumerate(matrix)]
    for column in range(n):
        pivot = next((i for i in range(column, n) if rows[i][column]), None)
        require(pivot is not None, "singular vertex matrix")
        rows[column], rows[pivot] = rows[pivot], rows[column]
        divisor = rows[column][column]
        rows[column] = [x / divisor for x in rows[column]]
        for i in range(n):
            if i != column:
                multiplier = rows[i][column]
                rows[i] = [x - multiplier * y for x, y in zip(rows[i], rows[column])]
    equal([row[:n] for row in rows], [[Fraction(i == j) for j in range(n)] for i in range(n)],
          "Gauss--Jordan identity block")
    return [row[n:] for row in rows]


def matrix_vector(matrix, vector):
    return tuple(sum((a * b for a, b in zip(row, vector)), Fraction(0)) for row in matrix)


def coordinates_text(coordinates):
    return "(" + ", ".join(map(str, coordinates)) + ")"


def check_junior_simplices(all_barycentric=False):
    print("\n3. JUNIOR LATTICES AND CENTRAL TETRAHEDRA")
    print("Scaled lattice: k_i in w_i Z and sum(k_i) in h Z; junior points also have k_i>=0, sum(k_i)=h.")
    print("Matrices have the four scaled vertices as columns.  All barycentric coordinates are exact.")
    for model in MODELS:
        h, weights = model["h"], model["weights"]
        vertices = model["vertices"]
        # Enumerating each coordinate in steps of w_i is essential: enumerating
        # all integer compositions of h would use the WRONG lattice.
        points = [point for point in product(*(range(0, h + 1, w) for w in weights))
                  if sum(point) == h]
        equal(len(points), model["point_count"], model["name"] + " junior point count")
        interior = {point for point in points if all(k > 0 for k in point)}
        expected_interior = {tuple(w + int(i == j) for i, w in enumerate(weights))
                             for j in range(4) if weights[j] == 1}
        equal(interior, expected_interior, "complete interior junior-point list")
        for point in points:
            valuation = min([Fraction(k, w) for k, w in zip(point, weights)] + [Fraction(1)])
            equal(valuation, int(point in interior), "interior/boundary valuation")
        require(set(vertices) <= set(points), "a central vertex is not a junior lattice point")
        matrix = [list(row) for row in zip(*vertices)]
        det = abs(determinant(matrix))
        # The lattice prod_i(w_i Z) has covolume prod(w_i).  The sum modulo h
        # map has residue_count=h values, so imposing sum=0 adds index h.
        covolume = prod(weights) * model["residue_count"]
        equal(covolume, Fraction(h**4, model["group_order"]), "two lattice covolume computations")
        volume = Fraction(det, covolume)
        equal((det, covolume, volume), (model["det"], model["covol"], model["volume"]),
              model["name"] + " central volume")
        inverse = inverse_matrix(matrix)
        records = []
        for point in points:
            barycentric = matrix_vector(inverse, point)
            equal(sum(barycentric), 1, "barycentric sum")
            equal(matrix_vector(matrix, barycentric), point, "barycentric reconstruction")
            inside = all(coefficient >= 0 for coefficient in barycentric)
            records.append((point, barycentric, inside))
        inside_points = {point for point, _, inside in records if inside}
        equal(inside_points, set(vertices), model["name"] + " empty closed central tetrahedron")
        print(f"\n{model['name']}: h={h}, weights={weights}, junior points={len(points)}, interior={len(interior)}")
        print("  interior k = " + ", ".join(map(str, sorted(interior))))
        print(f"  abs(det)={det}; scaled lattice covolume={covolume}; normalized volume={volume}")
        print(f"  Exhaustive closed-tetrahedron intersection: {len(inside_points)} vertices; 0 other lattice points.")
        show_all = all_barycentric and model["name"] in ("sextic", "decic")
        print("  " + ("All allowed junior k and their barycentric coordinates:" if show_all
                       else "Contained k and their barycentric coordinates (in listed vertex order):"))
        for point, barycentric, inside in records:
            if inside or show_all:
                print(f"    k={str(point):17s} lambda={coordinates_text(barycentric):35s} "
                      + ("VERTEX" if inside else "outside"))
        if model["name"] == "double_octic":
            switching_point = (5, 1, 1, 1)
            equal(sum(switching_point), h, "octic rational switch height")
            require(any(k % w for k, w in zip(switching_point, weights)),
                    "octic switching point unexpectedly belongs to the lattice")
            print("  The rational Newton switch (5,1,1,1)/8 is NOT a lattice point (5 is not divisible by 4).")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--all-barycentric", action="store_true",
                        help="print all 50 sextic and all 49 decic junior points and exact barycentric coordinates")
    args = parser.parse_args()
    check_product_examples()
    check_bp_models()
    check_junior_simplices(args.all_barycentric)
    print("\nPASS: all stated numerical, group, Milnor-Euler, and central-simplex checks agree.")
    print("Scope: these computations do not verify fan gluing, projectivity, SNC, or HMS.")
    print("The empty simplices obstruct subdividing THESE central cones by junior rays;")
    print("they do not rule out a different crepant model or a different semistable construction.")


if __name__ == "__main__":
    main()
