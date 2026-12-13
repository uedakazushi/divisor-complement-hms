#!/usr/bin/env python3
"""第31節の三切断の有限検算。2026-12-13 / v0.43。

同梱の星状細分の表と標準ライブラリだけを使う。Picard 群の表示と
次元式を仮定した整数計算であり、族の大域的な議論や Floer 消滅は含まない。
"""
import sys
from functools import cache
from itertools import combinations, product
from math import gcd

sys.dont_write_bytecode = True
if __package__:
    from .verify_star_windows import STARS, determinant
else:
    from verify_star_windows import STARS, determinant


if not __debug__:
    raise RuntimeError("検算時には -O を外してください。")


PAIRS = tuple(combinations(range(1, 6), 2))


# 行と列は PAIRS の順。対角は不使用。
SECTIONS = [
    [0, 0, 0, 3, 0, 0, 3, 0, 4, 4],
    [3, 0, 0, 3, 0, 1, 7, 0, 3, 4],
    [3, 3, 0, 3, 4, 0, 7, 0, 7, 3],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [3, 3, 4, 13, 0, 0, 3, 0, 3, 4],
    [3, 7, 3, 13, 3, 0, 3, 0, 7, 3],
    [0, 1, 1, 3, 0, 0, 0, 0, 0, 0],
    [13, 3, 3, 13, 3, 3, 13, 0, 3, 3],
    [4, 0, 1, 3, 0, 1, 3, 0, 0, 0],
    [4, 4, 0, 3, 4, 0, 3, 0, 3, 0],
]


def enumerate_sections(s, t):
    offset = int(5 in s)-int(5 in t)
    coeff = tuple(int(j in t)+offset for j in range(1, 5))
    number = 0
    for i in sorted(s-{5}):
        bound = sum(coeff)-5*coeff[i-1]
        for n in product(range(bound+1), repeat=4):
            if sum(n) > bound or n[i-1] or any(n[j-1] == 0 for j in s if j < i):
                continue
            m = tuple(x-a for x, a in zip(n, coeff))
            if all(5*x >= sum(m) for x in m[i-1:]):
                number += 1
    return number-int(5 not in s)


def same_height(charts, e, reduce):
    for i, v in e.items():
        adj = {p for face in charts if len(face) == 2 and v in face
               for p in face if p != v}
        assert all(q in adj for q in e.values() if q != v)
        outer = {q for q in adj if not min(q)}
        assert all(not any(q[:i-1]) for q in outer)
        assert all(tuple(5*int(k == j) for k in range(1, 5)) in outer
                   for j in range(i, 5))

    def coeff(s, k):
        return int(k in s)-int(5 in s)

    for i, j in product(range(10), repeat=2):
        if i == j:
            continue
        a, b = set(PAIRS[i]), set(PAIRS[j])
        s, t = a-b, b-a
        assert enumerate_sections(s, t) == SECTIONS[i][j]
        value = sum(coeff(s, x)*coeff(s, y)*coeff(t, z)*coeff(t, w)*
                    reduce(tuple(sorted((e[x], e[y], e[z], e[w]))))
                    for x, y, z, w in product(e, repeat=4))
        assert 2-value == 2*(SECTIONS[i][j]+SECTIONS[j][i])
        if (i, j) == (0, 7):
            assert value == -24
    print("高さ零の90組の格子点を列挙し、交叉数と双対性から h¹ = 0 を確認")


def surface_degrees():
    """第29節の固定点局所化とは別に、指標の主因子関係で交叉を計算する。"""
    heights = {"5": 102, "41": 100, "32": 99, "23": 99, "14": 100,
               "311": 87, "122": 91, "221": 90, "212": 90, "131": 94, "113": 94,
               "2111": 44, "1211": 53, "1121": 62, "1112": 65}

    def ray(indices, digits):
        p = [0]*4
        for i, a in zip(indices, digits):
            p[i] = int(a)
        return tuple(p)

    # x_0=1 の錐のみ。積の各項は少なくとも一つの内部因子を含む。
    fan = {frozenset(ray([i], "5") for i in range(4))}
    for dim in (4, 3, 2):
        for indices in combinations(range(4), dim):
            for digits, center, _, _ in STARS[dim]:
                new = ray(indices, digits)
                old = {ray(indices, word) for word in center.split()}
                charts = [t for t in fan if old <= t]
                assert charts
                for t in charts:
                    fan.remove(t)
                    fan.update((t-{r}) | {new} for r in old)
    rays = sorted(set().union(*fan))
    assert len(rays) == 56 and len(fan) == 125
    charts = {}
    for t in fan:
        rows = sorted(t)
        assert abs(determinant(rows)) == 5
        for size in range(1, 5):
            for face in combinations(rows, size):
                charts[face] = rows

    @cache
    def reduce(index):
        face = tuple(sorted(set(index)))
        if face not in charts:
            return 0
        if len(face) == 4:
            return 1
        rows = charts[face]
        repeated = next(p for p in index if index.count(p) > 1)
        j = rows.index(repeated)
        rest = list(index)
        rest.remove(repeated)
        # 反復した ray に双対な指標で、異なる因子の数を一つ増やす。
        total = 0
        for q in rays:
            if q in face or tuple(sorted((*face, q))) not in charts:
                continue
            coeff = determinant(rows[:j]+[q]+rows[j+1:])
            total -= coeff*reduce(tuple(sorted((*rest, q))))
        answer, rem = divmod(total, determinant(rows))
        assert rem == 0
        return answer

    h = {p: heights["".join(str(x) for x in p if x)] for p in rays}
    e = {p.index(2)+1: p for p in rays if min(p)}
    m = [[sum(h[x]*h[y]*reduce(tuple(sorted((e[i], e[j], x, y))))
              for x, y in product(rays, repeat=2)) for j in range(1, 5)]
         for i in range(1, 5)]
    # E_5 は全ファイバーの主因子関係で置き換える。
    values = tuple(m[i-1][j-1] if j < 5 else -sum(m[i-1]) for i, j in PAIRS)
    assert values == (2576, 201, 1, 6976, 201, 1, 2576, 1, 201, 1)
    print("星状細分による十曲面の次数（辞書順）", values)
    same_height(charts, e, reduce)
    return values


def check_picard(degrees):
    # (a,b,c) → (a,b−a,c−a) は単模。除いた因子の関係は第一成分に集中する。
    def change(v):
        a, b, c = v
        return a, b-a, c-a

    assert change((1, 1, 1)) == (1, 0, 0)
    for j, expected in enumerate((0, 1, 2, 1)):
        wedges = tuple(combinations(range(3), j))
        det = tuple(sum(i in w for w in wedges) for i in range(3))
        assert det == (expected,)*3
    # P² で ∏(X−aZ), ∏(Y−bZ) の交点に第三切断
    # (X+dY) Z^(d−1)−u Z^d を制限する。積作用の行列式は
    # 格子点上の値 a+db−u の積で、d² 個の単根を持つ。
    for d in range(1, 9):
        roots = [a+d*b for a, b in product(range(d), repeat=2)]
        assert sorted(roots) == list(range(d*d))
    for base, d in product((1, 2, 3), range(1, 9)):
        # 基準偏極を base 倍。二つの切断を固定した Chow 因子の各次数。
        relations = [change(((base*d)**2*a,)*3) for a in degrees]
        assert all(b == c == 0 for _, b, c in relations)
        order = gcd(*(a for a, _, _ in relations))
        assert order == d*d*gcd(*(base*base*a for a in degrees))
        for r in range(2*order+1):
            degree, b, c = change((r,)*3)
            trivial = degree % order == b == c == 0
            assert trivial == (r in (0, order, 2*order))
            if trivial:
                assert r % (d*d) == 0
    print("基準偏極の三通りと冪指数 1～8 で det W の位数を確認")


def rank(columns):
    """疎な列の辞書を単位ピボットで整数消去する。"""
    pivots = {}
    for x in columns:
        while x:
            i = min(x)
            if i not in pivots:
                assert abs(x[i]) == 1
                pivots[i] = {k: a*x[i] for k, a in x.items()}
                break
            y = pivots[i]
            x = {k: a for k in x.keys() | y.keys()
                 if (a := x.get(k, 0)-x[i]*y.get(k, 0))}
    return len(pivots)


def koszul(d, quintic):
    # P³ と P⁴ 内の Fermat 五次。三切断 x_1^d, x_2^d, x_3^d は
    # それぞれ一点と五点を台とし、各点の長さは d³。
    # 五次式は x_4 に関しモニック。x_0 の指数は全次数から補う。
    width = 5 if quintic else 1
    previous = {}
    previous_rank = 0
    cohom = []
    for j in range(4):
        current = {}
        for wedge in combinations(range(3), j):
            for xyz in product(range(j*d+1), repeat=3):
                for t in range(min(width, j*d-sum(xyz)+1)):
                    key = wedge, xyz, t
                    col = {}
                    for i in range(3):
                        if i in wedge:
                            continue
                        new = list(xyz)
                        new[i] += d
                        out = tuple(sorted((*wedge, i))), tuple(new), t
                        col[out] = (-1)**sum(k < i for k in wedge)
                    current[key] = col
        for col in previous.values():
            square = {}
            for middle, a in col.items():
                for out, b in current[middle].items():
                    square[out] = square.get(out, 0)+a*b
            assert not any(square.values())
        current_rank = rank(current.values())
        cohom.append(len(current)-previous_rank-current_rank)
        previous, previous_rank = current, current_rank
    # 五次では H³(O) が一次元で、最終余核のみによる長さとの差は一。
    assert cohom == [0, 0, 0, width*d**3-int(quintic)]
    missing = [(xyz, t) for xyz in product(range(d), repeat=3) for t in range(width)
               if ((0, 1, 2), xyz, t) not in previous]
    assert missing == ([((d-1,)*3, 4)] if quintic else [])


def check_sizes():
    tests = set(product(PAIRS, PAIRS, range(1, 8)))
    short = {(i, j, n) for i, j, n in tests if n <= 3}
    kept = {(i, j, n) for i, j, n in short if n <= 2 or i == j}
    removed = short-kept
    assert (len(tests), len(short), len(kept), len(removed)) == (700, 300, 210, 90)
    assert all(i != j and n == 3 for i, j, n in removed)
    # 高さ零の次元は有限範囲の仮定値。行列式の可除性と比較する。
    count = 0
    for negative, zero, one, e in product(range(7), range(7), range(7), (0, 1)):
        if e > zero:
            continue
        dims = (negative, zero-e, one+1-e)
        bound = 1+negative+zero+one
        assert all(0 <= n <= bound for n in dims)
        assert (not any(dims)) == ((negative, zero, one, e) == (0, 1, 0, 1))
        for d in range(1, 7):
            if d*d > bound and all(n % (d*d) == 0 for n in dims):
                assert dims == (0, 0, 0) and (negative, zero, one, e) == (0, 1, 0, 1)
        count += 1
    print(f"高さの差の組は 700 → 300 = 210 + 90。次元式の整数例 {count} 通りを確認")


if __name__ == "__main__":
    check_picard(surface_degrees())
    for degree in range(1, 6):
        for is_quintic in (False, True):
            koszul(degree, is_quintic)
    print("射影三空間と五次三次元多様体で次数 1～5 の三切断を確認（重複を含む）")
    check_sizes()
