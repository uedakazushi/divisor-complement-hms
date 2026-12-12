#!/usr/bin/env python3
"""Exact certificates for the relative threefold model (2026-12-12, v0.5).

Checks polynomial eliminations, the 19-component boundary lattice, its divisor
relation and discriminant form, and the six-line-bundle Hom matrix. This does
not prove primitive embedding, mixed Hodge extensions, Floer generation, HMS,
or Weinstein equivalence; those statements/limitations are in the TeX note.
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
    report = {"boundary_components": 19, "boundary_nodes": 21,
              "boundary_rank": 18, "boundary_determinant": -9,
              "boundary_discriminant_form": "4/9 modulo 2Z",
              "fiber_euler": 24-(2*19-21),
              "torus_fiber_euler": 24-(2*21-24),
              "critical_values": 6, "tilting_endomorphism_dimension": 84,
              "scope": "Exact algebra only; primitive embedding and topology use the written proofs."}
    Path("relative_threefold_model_exact.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print("Relative threefold exact certificates: PASS")


if __name__ == "__main__":
    main()
