"""絶対圏の順序付き比較の次数と向きの代数的条件を検算する。

標点付き曲線の正則性、符号の幾何的な同定、仮想個数は検算しない。
"""
from itertools import product
from fractions import Fraction
from math import comb

from verify_coordinate_word import EMPTY, E0, SUBSETS, coefficient, in_lattice


def test_word(d):
    h = d[0]
    volume = (1,)*5
    back = (0, 1, 1, 1, 1)
    w = tuple(h//di for di in d)
    pairs = []
    for i in range(h+1):
        for j in range(i+1, h+1):
            s = j-i
            v = [label for label in SUBSETS
                 if in_lattice((label[0]-s,) + label[1:], d)]
            expected = {1: [E0], h-1: [back], h: [EMPTY, volume]}
            assert v == expected.get(s, [])
            pairs.append((i, j, v))
    assert len(pairs) == comb(h+1, 2)
    # 始点と終点を異なるコピーとする。代表的な次数の振り分けを
    # 全対象の shift で変え、全ての前向き部分列を検査する。
    tests = 0
    for shifts in product(range(-1, 2), repeat=h):
        change = shifts + shifts[:1]
        degrees = [int(i < h-2)+change[i+1]-change[i] for i in range(h)]
        assert sum(degrees) == h-2
        for i, j, labels in pairs:
            s = j-i
            total = sum(degrees[i:j])
            target = []
            if s == 1:
                target = [degrees[i]]
            if s == h-1:
                missing = degrees[-1] if i == 0 else degrees[0]
                target = [3-missing]
                assert total+2-s == 1-missing and total+1-s == -missing
            if s == h:
                target = [0, 3]
            assert len(target) == len(labels)
            assert (total+2-s in target) == (s == h)
            assert (total+1-s in target) == (s == 1)
            tests += 1
    for order in (0, 1):
        for out in (EMPTY, volume):
            predicted = E0 if order == 1 and out == EMPTY else None
            assert coefficient(d, h, (h, 0, 0, 0, 0), out, order) == predicted
    # 単独球面上の泡の最小のベクトル w と e0 の比較。
    assert any(a < b for a, b in zip(E0, w)) and w[0] == E0[0]
    print(f"h={h}: {len(pairs)} ordered pairs, {tests} degree tests")


def test_weights():
    # 作用補正が、中間に自己射を含む場合も辺ごとに相殺されること。
    for k in range(2, 9):
        c = [Fraction((-1)**i*(2*i+1), 11) for i in range(k)]
        lam = Fraction(5, 3)
        out = Fraction(1, 2)
        for start in range(k):
            for stop in range(start+1, k+1):
                inside = sum(c[start:stop])
                for middle, a, b in product([0, Fraction(4, 7)], range(3), range(3)):
                    cost1 = lam*a + inside-middle
                    cost2 = lam*b + sum(c)-inside+middle-out
                    assert cost1+cost2 == lam*(a+b) + sum(c)-out
    print("action shifts cancel on two-vertex trees")


def test_signs():
    # 一項を正規化した符号について、全ての二頂点木の比が等しい条件を解く。
    for bound in (5, 8, 12):
        solutions = []
        for rest in product((-1, 1), repeat=bound-1):
            s = (None, 1) + rest
            if all(len({s[j]*s[k-j+1] for j in range(1, k+1)}) == 1
                   for k in range(2, bound+1)):
                solutions.append(rest)
        assert set(solutions) == {tuple(s**j for j in range(1, bound))
                                  for s in (-1, 1)}
    print("normalized signs through arity 12: exactly two scalar gauges")


if __name__ == "__main__":
    test_word((5,)*5)
    test_word((8, 2, 8, 8, 8))
    test_weights()
    test_signs()
