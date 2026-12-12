#!/usr/bin/env python3
"""Exact checks for the v19 integral bar / negative-cyclic comparison.

Finite tests corroborate the coefficient identities in the proof; they do not
replace the universal proof. Only Python's standard library is used.
"""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import argparse
import json
import random


def clean(v):
    return {k: x for k, x in v.items() if x}


def add(*vectors):
    out = defaultdict(int)
    for v in vectors:
        for k, x in v.items():
            out[k] += x
    return clean(out)


def scale(a, v):
    return {k: a*x for k, x in v.items() if a*x}


def linear(f, v):
    out = defaultdict(int)
    for k, x in v.items():
        for j, a in f(k).items():
            out[j] += x*a
    return clean(out)


def mul(A, B):
    """Polynomial matrix product, entries (u_power, output, input)."""
    out = defaultdict(int)
    for (p, i, j), a in A.items():
        for (q, k, l), b in B.items():
            if j == k:
                out[p+q, i, l] += a*b
    return clean(out)


def identity(n):
    return {(0, i, i): 1 for i in range(n)}


def inverse_unipotent(F, n):
    I = identity(n)
    T = add(F, scale(-1, I))
    ans, power = dict(I), dict(I)
    for k in range(1, n+1):
        power = mul(power, T)
        if not power:
            break
        ans = add(ans, scale((-1)**k, power))
    else:
        raise AssertionError("not nilpotent")
    assert mul(F, ans) == I == mul(ans, F)
    return ans


class Model:
    def __init__(self, degrees, D):
        self.degrees = tuple(degrees)
        self.D = clean(D)
        self.n = len(degrees)
        assert not mul(D, D)
        for (s, out, inp), a in D.items():
            assert s >= 1 and degrees[out] == degrees[inp]+1-2*s
        self.delta = defaultdict(list)
        for (s, out, inp), a in D.items():
            self.delta[s, inp].append((out, a))

    def d(self, key):
        eps, r, inp = key
        ans = defaultdict(int)
        if not eps and r:
            ans[1, r-1, inp] -= 1
        for s in range(1, r+1):
            for out, a in self.delta[s, inp]:
                ans[eps, r-s, out] += (-1 if eps else 1)*a
        return clean(ans)

    @staticmethod
    def B(key):
        eps, r, inp = key
        return {} if eps else {(1, r, inp): 1}

    @staticmethod
    def h(key):
        eps, r, inp = key
        return {(0, r+1, inp): -1} if eps else {}

    def p(self, key):
        eps, r, inp = key
        if not eps:
            return {inp: 1} if r == 0 else {}
        return dict(self.delta[r+1, inp])

    @staticmethod
    def i(inp):
        return {(0, 0, inp): 1}

    def cyclic_d(self, key, N):
        u, eps, r, inp = key
        ans = {(u, *k): a for k, a in self.d((eps, r, inp)).items()}
        if u+1 < N:
            ans = add(ans, {(u+1, *k): a for k, a in self.B((eps, r, inp)).items()})
        return ans

    def J(self, key, N):
        u, inp = key
        return {(u+r, 0, r, inp): 1 for r in range(N-u)}

    def Pi(self, key, N):
        u, eps, r, inp = key
        if not eps:
            return {(u, inp): 1} if r == 0 else {}
        ans = defaultdict(int)
        for t in range(N-u):
            for out, a in self.delta[r+t+1, inp]:
                ans[u+t, out] += a
        return clean(ans)

    @staticmethod
    def K(key, N):
        u, eps, r, inp = key
        if not eps:
            return {}
        return {(u+t, 0, r+t+1, inp): -1 for t in range(N-u)}

    def minimal_d(self, key, N):
        u, inp = key
        return {(u+s, out): a for (s, out, src), a in self.D.items()
                if src == inp and u+s < N}


def assert_eq(A, B, context):
    assert A == B, (context, A, B)


def verify_model(M, counts):
    for r in range(10):
        for eps in (0, 1):
            for inp in range(M.n):
                key = (eps, r, inp)
                assert not linear(M.d, M.d(key)), ("dQ2", key)
                assert not linear(M.p, M.d(key)), ("pd", key)
                lhs = add(linear(M.d, M.h(key)), linear(M.h, M.d(key)))
                rhs = add({key: 1}, scale(-1, linear(M.i, M.p(key))))
                assert_eq(lhs, rhs, ("ordinary SDR", key))
                assert not linear(M.h, M.h(key))
                assert not linear(M.p, M.h(key))
                counts["ordinary_bar_basis_checks"] += 1
    N = 7
    d = lambda k: M.cyclic_d(k, N)
    J = lambda k: M.J(k, N)
    Pi = lambda k: M.Pi(k, N)
    K = lambda k: M.K(k, N)
    dm = lambda k: M.minimal_d(k, N)
    for inp in range(M.n):
        key = (0, inp)
        assert_eq(linear(d, J(key)), linear(J, dm(key)), ("unit chain", inp))
        assert_eq(linear(Pi, J(key)), {key: 1}, ("PiJ", inp))
        counts["negative_cyclic_unit_generators"] += 1
    for r in range(6):
        for eps in (0, 1):
            for inp in range(M.n):
                key = (0, eps, r, inp)
                assert_eq(linear(Pi, d(key)), linear(dm, Pi(key)), ("Pi chain", key))
                lhs = add(linear(d, K(key)), linear(K, d(key)))
                rhs = add({key: 1}, scale(-1, linear(J, Pi(key))))
                assert_eq(lhs, rhs, ("cyclic SDR mod u7", key))
                counts["negative_cyclic_sdr_basis_checks"] += 1
    w = max(M.degrees)-min(M.degrees)
    assert all(s <= (w+1)//2 for s, _, _ in M.D)
    counts["finite_jet_bounds"] += 1


def verify_hom_signs(M, rng, counts):
    """Compare graded Λ Hom differential with cyclic coefficient differential."""
    for j in range(-2, 3):
        phi = {}
        for r in range(7):
            for inp, deg in enumerate(M.degrees):
                target_deg = deg-2*r+j
                candidates = [(eps, t, k)
                              for eps in (0, 1) for t in range(15)
                              for k, kd in enumerate(M.degrees)
                              if kd-2*t-eps == target_deg]
                if candidates:
                    phi[r, inp] = add(*[{rng.choice(candidates): rng.choice((-2, -1, 1, 2))}
                                       for _ in range(2)])

        def apply_phi(key):
            eps, r, inp = key
            value = phi.get((r, inp), {})
            return scale((-1)**j, linear(M.B, value)) if eps else value

        for r in range(7):
            for inp in range(M.n):
                current = phi.get((r, inp), {})
                lhs = add(linear(M.d, current),
                          scale(-(-1)**j, linear(apply_phi, M.d((0, r, inp)))))
                rhs = add(linear(M.d, current),
                          linear(M.B, phi.get((r-1, inp), {})))
                for s in range(1, r+1):
                    for out, a in M.delta[s, inp]:
                        rhs = add(rhs, scale(-(-1)**j*a, phi.get((r-s, out), {})))
                assert_eq(lhs, rhs, ("graded Hom sign", j, r, inp))
                counts["hom_differential_coefficient_checks"] += 1


def verify_lift(M0, M1, F, counts):
    assert_eq(mul(M1.D, F), mul(F, M0.D), "polynomial chain map")
    def qF(key):
        eps, r, inp = key
        return {(eps, r-t, out): a for (t, out, src), a in F.items()
                if src == inp and t <= r}
    for r in range(10):
        for eps in (0, 1):
            for inp in range(M0.n):
                key = (eps, r, inp)
                assert_eq(linear(M1.d, qF(key)), linear(qF, M0.d(key)), ("QF chain", key))
                counts["bar_lift_coefficient_checks"] += 1


def run():
    rng = random.Random(190421)
    counts = defaultdict(int)
    # Both parities occur in δ1, so gauging yields nonzero individual
    # δi δj terms whose sums cancel. This exercises the full MC relation.
    degrees = tuple(range(9))
    D0 = {(1, 0, 1): 1, (1, 3, 4): 2, (1, 6, 7): -1}
    M0 = Model(degrees, D0)
    nontrivial_mc = 0
    for trial in range(24):
        F = identity(9)
        for s in (1, 2):
            for inp in range(2*s, 9):
                a = rng.randint(-2, 2)
                if a:
                    F[s, inp-2*s, inp] = a
        Finv = inverse_unipotent(F, 9)
        M = Model(degrees, mul(mul(F, D0), Finv))
        for s in range(1, 5):
            Ds = {k: a for k, a in M.D.items() if k[0] == s}
            for t in range(1, 5):
                Dt = {k: a for k, a in M.D.items() if k[0] == t}
                nontrivial_mc += bool(mul(Ds, Dt))
        verify_model(M, counts)
        verify_hom_signs(M, rng, counts)
        verify_lift(M0, M, F, counts)
        counts["general_bounded_models"] += 1
    assert nontrivial_mc > 0
    for trial in range(24):
        a = rng.randint(1, 12)
        b, c, e = (rng.randint(-9, 9) for _ in range(3))
        M = Model((0, 2, 3, 5), {(1, 1, 2): a, (2, 0, 2): b,
                                 (2, 1, 3): c, (3, 0, 3): e})
        verify_model(M, counts)
        verify_hom_signs(M, rng, counts)
        counts["four_degree_models"] += 1
    return {
        "status": "PASS",
        "coefficient_ring": "Z (exact integer arithmetic)",
        "random_seed": 190421,
        "counts": dict(counts),
        "nonzero_individual_MC_products": nontrivial_mc,
        "bar_lengths_tested": "0 through 9",
        "cyclic_sdr_check": "all coefficients modulo u^7, input bar lengths 0 through 5",
        "hom_degrees_tested": [-2, -1, 0, 1, 2],
        "scope": "Finite exact checks support the universal algebraic proof; not a substitute for it.",
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("mixed_classification_exact.json"))
    args = parser.parse_args()
    result = run()
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
