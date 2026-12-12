"""根線束の二周期列を、旧成分の局所単項式ごとに整数で検算する。

d=2,...,5、成分数 r=1,...,4。指数は F_j の局所枠を基準とする。
正の偶数次では tΔΣ により Q 側の全指数が一つずつ上がることに注意。
"""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement, product
from math import comb, factorial


def coordinate(d, j, alpha, beta):
    """一成分で指数が零のときの P, Q の許容添字と、独立に作った円弧。"""
    f, radius = divmod(j+beta-alpha, d)
    vertices = edges = 0
    for a in range(d):
        u, b = divmod(a-alpha, d)
        # j-a, j-a-1 は整数のまま使い、負になったときの t の因子も含める。
        p = u+(j-a+beta)//d
        q = u+(j-a-1+beta)//d
        assert p == f-(b > radius) and q == f-(b >= radius)
        assert q <= min(p, (a+1-alpha)//d+(j-a-1+beta)//d)
        vertices |= (p == f) << a
        edges |= (q == f) << a
    # 円周を半単位で刻む。閉弧の整数端点と各辺の内部をともに含める。
    arc = sum(1 << ((2*alpha+k) % (2*d)) for k in range(2*radius+1))
    return vertices, edges, arc


def rank(columns):
    """整数列基本変形。用いるピボットが ±1 であることも調べる。"""
    pivots = {}
    for col in columns:
        for i in range(len(col)):
            x = col[i]
            if not x:
                continue
            if i not in pivots:
                assert abs(x) == 1
                pivots[i] = tuple(x*y for y in col)
                break
            col = tuple(a-x*b for a, b in zip(col, pivots[i]))
    return len(pivots)


def indices(d, mask):
    return [i for i in range(d) if mask >> i & 1]


def boundary(d, vertices, edges):
    # (∂q)_a = q_a - q_{a-1}。d=2 の場合も両方向の辺を区別する。
    cols = []
    for a in edges:
        b = (a+1) % d
        assert a in vertices and b in vertices
        cols.append(tuple((i == a)-(i == b) for i in vertices))
    return cols


def zero_composite(left, right):
    assert all(len(col) == len(left) for col in right)
    return all(not any(sum(x*y for x, y in zip(row, col)) for row in zip(*left))
               for col in right)


@cache
def cohomology(d, p, q, arc):
    vertices, edges = indices(d, p), indices(d, q)
    assert indices(2*d, arc) == sorted([2*a for a in vertices]+[2*a+1 for a in edges])
    sigma = [(1,) for _ in vertices]
    partial = boundary(d, vertices, edges)
    # P(m) → Q(m+1) は全成分 1 の行列。指数が全て正なら P,Q は全添字を持つ。
    periodic = [(1,)*d for _ in vertices]
    full = boundary(d, range(d), range(d))
    assert zero_composite(sigma, partial)
    assert zero_composite(periodic, partial)
    assert zero_composite(full, periodic)
    # Q の指数に零が残る次数には前段から t 倍で到達できず、∂ の核もない。
    if arc != (1 << (2*d))-1:
        assert rank(partial) == len(edges)
    even = 1-rank(sigma)
    odd = len(vertices)-rank(sigma)-rank(partial)
    assert even == d-rank(full)-rank(periodic)
    assert odd == len(vertices)-rank(periodic)-rank(partial)
    # 半単位の巡回列で 0→1 の切替数を数える。円全体だけは一成分として扱う。
    starts = sum((arc >> i & 1) and not (arc >> ((i-1) % (2*d)) & 1)
                 for i in range(2*d))
    components = max(starts, int(bool(arc)))
    assert even == int(not arc) and odd == max(0, components-1)
    return even, odd


def check_double(j, active, even, odd):
    # active は F_j に対し指数零の成分だけ。W,Z,X,Y はそれぞれが現れる条件。
    w, z = (1, 1) in active, (0, 0) in active
    x, y = (1, 0) in active, (0, 1) in active
    if j:
        w, z, x, y = x, y, w, z
    assert even == int(w and z)
    # 偶指標では奇数次に -W-Z の捻りがあるため、W,Z 上で指数が正となる。
    # 台は X と Y の交叉。奇指標では二組を入れ替える。
    assert odd == int(x and y and not (w or z))


def check_double_support(j, letters):
    # 各交叉でどれか一つでも寄与する単項式があるかを調べ、台を検算する。
    for r in range(1, 5):
        for chart in product(letters, repeat=r):
            even = odd = False
            for subset in range(1 << r):
                p = q = 3
                arc = 15
                for i in indices(r, subset):
                    v, e, a = letters[chart[i]]
                    p &= v
                    q &= e
                    arc &= a
                h, k = cohomology(2, p, q, arc)
                even |= bool(h)
                odd |= bool(k)
            wz = {(1, 1), (0, 0)} <= set(chart)
            xy = {(1, 0), (0, 1)} <= set(chart)
            assert (even, odd) == ((wz, xy) if j == 0 else (xy, wz))


def check(d):
    counts = Counter()
    for j in range(d):
        letters = {(a, b): coordinate(d, j, a, b) for a, b in product(range(d), repeat=2)}
        if d == 2:
            check_double_support(j, letters)
        # 成分の置換で同じ計算になる。指数が正の成分は制約を課さない。
        # 零の成分に現れる (α_i,β_i) の多重集合を全て調べ、重複数を戻す。
        for k in range(5):
            choices = sum(comb(r, k)*(d*d)**(r-k) for r in range(max(k, 1), 5))
            for active in combinations_with_replacement(letters, k):
                p = q = (1 << d)-1
                arc = (1 << (2*d))-1
                orderings = factorial(k)
                for letter, multiplicity in Counter(active).items():
                    v, e, a = letters[letter]
                    p &= v
                    q &= e
                    arc &= a
                    orderings //= factorial(multiplicity)
                even, odd = cohomology(d, p, q, arc)
                if d == 2:
                    check_double(j, active, even, odd)
                counts[even, odd] += choices*orderings
    assert sum(counts.values()) == d*sum((2*d*d)**r for r in range(1, 5))
    assert max(o for e, o in counts) == min(d, 4)-1
    print(f"d={d}: {sum(counts.values())} cases, (even, odd) ranks {dict(sorted(counts.items()))}")


def check_twists():
    """四切断による帰納の添字、冪に分けたときの交代和を検算する。"""
    for n in range(7, 33):
        known = set()
        for i in range(n+1):
            if i < n-3:
                assert all(i < j <= n for j in range(n-3, n+1))
            else:
                assert set(range(i-4, i)) <= known and i-4 >= 0
            known.add(i)
    for n in range(3, 33):
        assert 2+n-4 > 0  # 四つの負の捻りで b=2 の境界
    for m in range(1, 11):
        lhs = Counter()
        for indices4 in product(range(m), repeat=4):
            for k in range(5):
                lhs[sum(indices4)+k] += (-1)**k * comb(4, k)
        assert lhs == Counter({m*k: (-1)**k * comb(4, k) for k in range(5)})
    print("Four-section induction n=7..32, negative twists n=3..32, powers m=1..10")


if __name__ == "__main__":
    check_twists()
    for degree in range(2, 6):
        check(degree)
