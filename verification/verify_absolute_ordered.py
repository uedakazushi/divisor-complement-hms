"""絶対圏の順序付き比較の次数と向きの代数的条件を検算する。

標点付き曲線の正則性、符号の幾何的な同定、仮想個数は検算しない。
"""
from itertools import product
from fractions import Fraction
from math import comb, prod

from verify_coordinate_word import EMPTY, E0, FERMAT_DATA, SUBSETS, coefficient, in_lattice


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
    for k in range(2, 11):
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


def ono(d):
    # AFOOO (21.3), Ono (3.4). Each input is a zero-form.
    return (1 + sum(i+1+sum(d[:i]) for i in range(len(d)))) % 2


def koszul(before, after):
    # Each factor is a unique (label, parity) pair.
    assert len(set(before)) == len(before) and set(before) == set(after)
    pos = {x: i for i, x in enumerate(after)}
    return sum(x[1]*y[1] for i, x in enumerate(before)
               for y in before[i+1:] if pos[x] > pos[y]) % 2


def test_orientation():
    count = trees = 0
    for k in range(1, 11):
        for d in product((0, 1), repeat=k):
            # Sheridan (B-36)--(B-38), including the formal strip quotient.
            scale, translate = ('s', 1), ('t', 1)
            o = [('x'+str(i), x) for i, x in enumerate(d)]
            dual = [('p'+str(i), 1) for i in range(k)]
            before = [scale] + [x for pair in zip(o, dual) for x in pair] + [translate]
            after = [scale] + dual[:0:-1] + o + [dual[0], translate]
            moved = koszul(before, after)
            assert moved == (comb(k, 2)+sum((k-i-1)*x for i, x in enumerate(d))) % 2
            all_duals = [translate]+dual[::-1]+[scale]+o
            assert koszul(before, all_duals) == 1-moved
            out = sum(d)+2-k
            assert (ono(d)+moved+k+1) % 2 == 0
            assert (ono(d)+1+moved+sum(d)+out) % 2 == 0
            count += 1
            for s in range(1, k+1):
                r = k+1-s
                for j in range(1, r+1):
                    a, b, z = d[:j-1], d[j-1:j+s-1], d[j-1+s:]
                    g = sum(b)+2-s
                    c = a+(g,)+z
                    e = sum(c)+2-r
                    assert e == sum(d)+3-k
                    # Full formula of Ono Prop. 4.1 at transverse points.
                    kap = ((s-1)*(r-j)+(r-1+sum(a))*(g-sum(b))
                           + e-sum(a)+g+sum(z)+r)
                    assert (kap-((s-1)*(r-j)+(r-1)*s+sum(a)*s)) % 2 == 0
                    assert (kap+ono(c)+ono(b)+sum(a)-len(a)-ono(d)) % 2 == 0
                    trees += 1
    print(f"cap and domain orders: {count} parities, {trees} insertions")


def test_normalization(h):
    # A comparison on a proper subword must be linear by the degrees
    # checked in test_word. Test all ordered partitions in the h-ary equation.
    degrees = [int(i < h-2) for i in range(h)]
    allowed = []
    for mask in range(1 << (h-1)):
        cuts = [0]+[j for j in range(1, h) if (mask >> (j-1)) & 1]+[h]
        possible = True
        for i, j in zip(cuts, cuts[1:]):
            target = {1: [degrees[i]], h: [0, 3],
                      h-1: [3-degrees[-1 if i == 0 else 0]]}
            if sum(degrees[i:j])+1-(j-i) not in target.get(j-i, []):
                possible = False
        if possible:
            allowed.append(cuts)
    assert allowed == [list(range(h+1))]
    x = [Fraction(i+3, i+2) for i in range(h)]
    y = Fraction(5, 7)
    for factors in product((Fraction(-2), Fraction(3, 5)), repeat=h+1):
        new_x = [z*b/a for z, a, b in zip(x, factors, factors[1:])]
        new_y = y*factors[-1]/factors[0]
        assert prod(new_x)/new_y == prod(x)/y
    # Coordinates through order two, keeping the first coefficient fixed.
    for u, v, wanted in product((-3, 1, 2), range(-3, 4), range(-5, 6)):
        c = Fraction(wanted-v, u)
        assert v+c*u == wanted
    print(f"h={h}: {1 << (h-1)} partitions, {2**(h+1)} object rescalings, "
          "quadratic coefficient freely adjustable")


def test_signs():
    # 一項を正規化した符号について、全ての二頂点木の比が等しい条件を解く。
    for bound in (5, 6, 8, 10, 12):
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
    for powers, _, _ in FERMAT_DATA:
        test_word(powers)
        test_normalization(powers[0])
    test_weights()
    test_orientation()
    test_signs()
