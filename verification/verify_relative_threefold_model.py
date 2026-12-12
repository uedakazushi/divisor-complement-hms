#!/usr/bin/env python3
"""Exact certificates for the relative threefold model (2026-12-12, v0.6).

Checks polynomial eliminations, the 19-component boundary lattice, its divisor
relation and discriminant form, rim residues, Euler lattice, Cox quiver and
anticanonical monomials. This does not prove primitive embedding, analytic
completeness, higher-product comparison, Floer generation, or HMS. These
statements/limitations have separate proofs or are open in the TeX note.
"""
from itertools import product
import json
from pathlib import Path
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    t, s, z = sp.symbols("t s z")
    pp = s**3 + s**2 - 18*s - 43
    pm = s**3 + s**2 + 18*s - 11
    assert sp.resultant(t**3-t-1, s*t-3*t**2-1, t) == pp
    assert sp.resultant(t**3+t-1, s*t-3*t**2+1, t) == pm
    assert sp.discriminant(pp, s) == -23**3
    assert sp.discriminant(pm, s) == -31**3
    assert sp.resultant(pp, pm, s) == 1255616
    r = z*(s-z)**3-27*(z+1)
    assert sp.expand(sp.discriminant(r, z)+3**9*pp*pm) == 0
    assert sp.expand(r.subs(s, -1)+(z+1)*(z**3+2*z**2+z+27)) == 0
    q = (s*t**2+2*t-1)**2-4*t**6
    assert sp.expand(sp.discriminant(q, t)-2**16*pp*pm) == 0
    a1, a3 = z*(s-z), z**2*(z+1)
    assert sp.expand(a3**3*(a1**3-27*a3)-z**8*(z+1)**3*r) == 0

    names = ["A", "B", "C", "L"]
    edges = []
    chains = [("A", "B", 2), ("A", "C", 2), ("B", "C", 2),
              ("A", "L", 3), ("B", "L", 3), ("C", "L", 3)]
    for p, q, n in chains:
        chain = [p]+[p+q+str(i) for i in range(1, n+1)]+[q]
        names.extend(chain[1:-1])
        edges.extend(zip(chain, chain[1:]))
    assert len(names) == 19 and len(edges) == 21
    gram = -2*sp.eye(19)
    for p, q in edges:
        i, j = names.index(p), names.index(q)
        gram[i, j] = gram[j, i] = 1
    relation = sp.Matrix([-1, -1, -1, 3]+[-1]*6+[0, 1, 2]*3)
    assert gram*relation == sp.zeros(19, 1)
    assert gram.rank() == 18
    snf = smith_normal_form(gram, domain=ZZ)
    assert [abs(snf[i, i]) for i in range(19)] == [1]*17+[9, 0]
    exceptional = gram[4:, 4:]
    schur = gram[:4, :4]-gram[:4, 4:]*exceptional.inv()*gram[4:, :4]
    expected = sp.Matrix([[1, 4, 4, 3], [4, 1, 4, 3],
                          [4, 4, 1, 3], [3, 3, 3, 3]])/12
    assert schur == expected
    assert schur.eigenvals() == {sp.Integer(1): 1, sp.Rational(-1, 4): 2,
                                 sp.Integer(0): 1}
    assert exceptional.det() == -1728
    assert schur[1:, 1:].det() == sp.Rational(1, 192)
    basis_gram = gram[1:, 1:]
    assert basis_gram.det() == -9
    v = sp.Matrix([-24, -12, 36, -14, -19, -4, -8, -20, -16,
                   9, 18, 27, -9, 6, 21, 0, 12, 24])
    assert basis_gram*v == 9*sp.eye(18)[:, 3]
    assert (v.T*basis_gram*v)[0]/81 == sp.Rational(-14, 9)
    h = sp.ones(19, 1)
    assert (h.T*gram*h)[0] == 4
    assert list(gram*h) == [1]*4+[0]*15

    # Pullback of a=0 gives C_a as an integral boundary class.
    ca = h.copy()
    for name, multiplicity in {"A": 3, "AB1": 2, "AB2": 1,
                               "AC1": 2, "AC2": 1,
                               "AL1": 3, "AL2": 2, "AL3": 1}.items():
        ca[names.index(name)] -= multiplicity
    expected_intersections = sp.zeros(19, 1)
    expected_intersections[names.index("AL1")] = 1
    assert gram*ca == expected_intersections
    assert (ca.T*gram*ca)[0] == -2
    assert (h.T*gram*ca)[0] == 1

    n = sp.Matrix([[4, 1], [1, -2]])
    change = sp.Matrix([[1, 1], [-1, 0]])
    n_alt = sp.Matrix([[0, 3], [3, 4]])
    assert change.T*n*change == n_alt
    assert n.det() == -9 and n.inv()[1, 1] == sp.Rational(-4, 9)
    units = [u for u in range(9) if sp.gcd(u, 9) == 1]
    assert {u*u % 9 for u in units} == {1, 4, 7}
    assert 8 not in {u*u % 9 for u in units}

    bundles = list(product(range(3), range(2)))
    def hom_dim(source, target):
        k, delta = target[0]-source[0], target[1]-source[1]
        return sum((k-q+1)*max(q+delta+1, 0) for q in range(k+1)) if k >= 0 else 0
    hom = sp.Matrix([[hom_dim(x, y) for y in bundles] for x in bundles])
    assert hom == sp.Matrix([[1, 2, 4, 7, 10, 16], [0, 1, 1, 4, 4, 10],
                            [0, 0, 1, 2, 4, 7], [0, 0, 0, 1, 1, 4],
                            [0, 0, 0, 0, 1, 2], [0, 0, 0, 0, 0, 1]])
    # Independent Cox monomial enumeration, including e of degree H-F.
    for source in bundles:
        for target in bundles:
            k, delta = target[0]-source[0], target[1]-source[1]
            count = 0
            if k >= 0:
                for e, y, zz in product(range(k+1), repeat=3):
                    if e+y+zz == k:
                        for u, vv in product(range(max(delta+e, 0)+1), repeat=2):
                            count += (u+vv-e == delta)
            assert count == hom_dim(source, target)
    assert sum(hom) == 84

    # Integral rim-torus certificate: the three omitted edges give a
    # unimodular H^1(graph,Z) basis, independently of the Gram calculation.
    valuations = {
        "A": (2, -1, -1), "B": (-1, 2, -1),
        "C": (-1, -1, -1), "L": (-1, -1, 3),
        "AB1": (1, 0, -1), "AB2": (0, 1, -1),
        "AC1": (1, -1, -1), "AC2": (0, -1, -1),
        "BC1": (-1, 1, -1), "BC2": (-1, 0, -1),
        "AL1": (2, -1, 0), "AL2": (1, -1, 1), "AL3": (0, -1, 2),
        "BL1": (-1, 2, 0), "BL2": (-1, 1, 1), "BL3": (-1, 0, 2),
        "CL1": (-1, -1, 0), "CL2": (-1, -1, 1), "CL3": (-1, -1, 2)}
    assert set(valuations) == set(names)
    chords = [("BC2", "C"), ("BL3", "L"), ("CL3", "L")]
    tree = [edge for edge in edges if edge not in chords]
    reached = {names[0]}
    while True:
        enlarged = reached | {v for edge in tree if reached.intersection(edge)
                              for v in edge}
        if enlarged == reached:
            break
        reached = enlarged
    assert len(tree) == len(names)-1 and reached == set(names)
    residues = sp.Matrix([
        [valuations[p][i]*valuations[q][2]-valuations[p][2]*valuations[q][i]
         for p, q in chords] for i in (0, 1)])
    assert residues == sp.Matrix([[0, -1, -1], [-1, 2, -1]])
    assert residues[:, :2].det() == -1
    assert residues*sp.Matrix([3, 1, -1]) == sp.zeros(2, 1)

    # Full integral congruence, rather than signature or determinant alone.
    euler = -(hom+hom.T)
    k0 = sp.Matrix([1, -4, 2, 4, -3, 0])
    k5 = sp.Matrix([0, -3, 4, 2, -4, 1])
    assert euler*k0 == euler*k5 == sp.zeros(6, 1)
    lattice_basis = sp.Matrix.hstack(k0, sp.eye(6)[:, 1:5], k5)
    assert abs(lattice_basis.det()) == 1
    euler4 = euler[1:5, 1:5]
    transform = sp.Matrix([[-2, 0, 3, 3], [1, -1, -2, -5],
                           [0, -1, -1, -5], [1, 1, 0, 4]])
    hyperbolic = sp.Matrix([[0, 1], [1, 0]])
    assert transform.det() == 1
    assert transform.T*euler4*transform == sp.diag(hyperbolic, n_alt)
    assert lattice_basis.T*euler*lattice_basis == sp.diag(sp.zeros(1), euler4, sp.zeros(1))
    euler_snf = smith_normal_form(euler, domain=ZZ)
    assert [abs(euler_snf[i, i]) for i in range(6)] == [1, 1, 1, 9, 0, 0]
    point = sp.Matrix([-1, 1, 2, -2, -1, 1])
    assert point == k5-k0
    H, F = sp.symbols("H F")
    point_ch = sum(point[i]*sum((a*H+b*F)**j/sp.factorial(j) for j in range(4))
                   for i, (a, b) in enumerate(bundles))
    point_ch = sp.Poly(sp.expand(point_ch), F).rem(sp.Poly(F**2, F)).as_expr()
    assert sp.expand(point_ch-H**2*F) == 0

    # Exhaust all paths of the finite acyclic quiver. Checking all contexts
    # of the fourteen relations proves the finite presentation certificate;
    # the TeX note also supplies a uniform normal-word proof.
    arrows = {}
    for i in (0, 2, 4):
        for x in ("u", "v"):
            arrows[f"{x}{i}"] = (i, i+1, x)
    for i in (1, 3):
        arrows[f"e{i}"] = (i, i+1, "e")
    for i in range(4):
        for x in ("y", "z"):
            arrows[f"{x}{i}"] = (i, i+2, x)
    assert len(arrows) == 16
    paths = []
    def extend(start, end, word):
        paths.append((start, end, word))
        for name, (source, target, _) in arrows.items():
            if source == end:
                extend(start, target, word+(name,))
    for start in range(6):
        extend(start, start, ())
    assert len(paths) == 164
    index = {(start, word): i for i, (start, _, word) in enumerate(paths)}
    parent = list(range(len(paths)))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    def union(i, j):
        parent[find(j)] = find(i)
    relations = []
    for i, x, t0 in product((0, 2), ("u", "v"), ("y", "z")):
        relations.append(((f"{x}{i}", f"{t0}{i+1}"),
                          (f"{t0}{i}", f"{x}{i+2}")))
    for i in (0, 2):
        relations.append(((f"u{i}", f"e{i+1}", f"v{i+2}"),
                          (f"v{i}", f"e{i+1}", f"u{i+2}")))
    for t0 in ("y", "z"):
        relations.append((("e1", f"{t0}2"), (f"{t0}1", "e3")))
    for i in (0, 1):
        relations.append(((f"y{i}", f"z{i+2}"), (f"z{i}", f"y{i+2}")))
    assert len(relations) == 14
    for i, (start, _, word) in enumerate(paths):
        for left, right in relations:
            for offset in range(len(word)-len(left)+1):
                if word[offset:offset+len(left)] == left:
                    replacement = word[:offset]+right+word[offset+len(left):]
                    union(i, index[(start, replacement)])
    monomial_classes = {}
    quotient_hom = sp.zeros(6)
    seen_roots = set()
    for i, (start, end, word) in enumerate(paths):
        variables = [arrows[name][2] for name in word]
        exponents = tuple(variables.count(x) for x in ("e", "u", "v", "y", "z"))
        key = (start, end, exponents)
        root = find(i)
        monomial_classes.setdefault(key, set()).add(root)
        if root not in seen_roots:
            quotient_hom[start, end] += 1
            seen_roots.add(root)
    assert all(len(roots) == 1 for roots in monomial_classes.values())
    assert len(monomial_classes) == len(seen_roots) == 84
    assert quotient_hom == hom

    # Anticanonical degree (3,1), with exponents ordered (e,u,v,y,z).
    anticanonical = [(q0, i, q0+1-i, j, 3-q0-j)
                    for q0 in range(4) for i in range(q0+2)
                    for j in range(4-q0)]
    assert len(set(anticanonical)) == 30
    assert all(e+y+zz == 3 and u+vv-e == 1
               for e, u, vv, y, zz in anticanonical)
    theta_terms = [(1, 1, 1, 1, 1), (0, 1, 0, 2, 1), (0, 1, 0, 1, 2)]
    assert all(monomial in anticanonical for monomial in theta_terms)
    report = {"boundary_components": 19, "boundary_nodes": 21,
              "boundary_rank": 18, "boundary_determinant": -9,
              "boundary_discriminant_form": "4/9 modulo 2Z",
              "fiber_euler": 24-(2*19-21),
              "torus_fiber_euler": 24-(2*21-24),
              "critical_values": 6, "tilting_endomorphism_dimension": 84,
              "rim_residue_matrix": [[0, -1, -1], [-1, 2, -1]],
              "rim_kernel": [3, 1, -1],
              "vanishing_lattice": "0 + U + [[0,3],[3,4]] (using geometric proof)",
              "boundary_euler_smith": [1, 1, 1, 9, 0, 0],
              "point_relation": list(map(int, point)),
              "quiver_arrows": 16, "quiver_relations": 14,
              "quiver_paths": 164, "quiver_quotient_dimension": 84,
              "anticanonical_dimension": 30,
              "section_coordinates": "(1,-tau,-tau), other 27 entries zero",
              "scope": "Exact algebra only; analytic and categorical claims use written proofs, not finite calculations."}
    Path("relative_threefold_model_exact.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print("Relative threefold exact certificates: PASS")


if __name__ == "__main__":
    main()
