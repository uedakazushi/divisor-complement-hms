"""非恒等な指標の固定部分、Euler数、整数格子の有限検算。

細分の固定錐と根の指標を別々に数える。格子については旧球面の整数行列、
巡回群の係数変更、完全列からの階数と余核を検査する。全被覆における
球面の交点の計算や、指標を保つ圏同値の検証は含まない。
"""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, gcd

if __package__:
    from .verify_period_subdivision import LABELS, alcoves, weights
else:
    from verify_period_subdivision import LABELS, alcoves, weights


def unit_elimination(matrix):
    """±1 のピボットを全て取り出し、残る整数行列を返す。"""
    rows = [{j: x for j, x in enumerate(row) if x} for row in matrix]
    rank = 0
    while any(rows):
        best = min(((len(row), i, j) for i, row in enumerate(rows)
                    for j, v in row.items() if abs(v) == 1), default=None)
        if best is None:
            break
        _, i, j = best
        pivot = rows.pop(i)
        for row in rows:
            if j in row:
                m = row[j]*pivot[j]
                for k, x in pivot.items():
                    row[k] = row.get(k, 0)-m*x
                    if not row[k]:
                        del row[k]
        rank += 1
    return rank, rows


def old_generators():
    """補題19.6の安定化群と辺の和の関係を整数係数で確認する。"""
    vertices, residues = range(4), range(5)
    group = {w for w in product(residues, repeat=4) if sum(w) % 5 == 0}
    assert len(group) == 125

    def element(i, a):
        return tuple((a*(1+int(k == i))) % 5 for k in vertices)

    edges = list(combinations(vertices, 2))
    for i, j in edges:
        k, l = sorted(set(vertices)-{i, j})
        stabilizer = {w for w in group if w[k] == w[l]}
        direct = set()
        for a, b in product(residues, repeat=2):
            w = tuple((x+y) % 5 for x, y in zip(element(i, a), element(j, b)))
            assert ((w[i]-w[k]) % 5, (w[j]-w[k]) % 5) == (a, b)
            direct.add(w)
        assert len(stabilizer) == 25 and direct == stabilizer
    columns = [(i, j, a, b) for i, j in edges for a, b in product(residues, repeat=2)]
    relations = []
    for i, a in product(vertices, residues):
        def edge_sum(j):
            return [int((i == x and j == y and a == b) or
                        (i == y and j == x and a == c)) for x, y, b, c in columns]
        reference, *others = sorted(set(vertices)-{i})
        for j in others:
            relations.append([x-y for x, y in zip(edge_sum(j), edge_sum(reference))])
    rank, rest = unit_elimination(relations)
    assert rank == 37 and not any(rest)
    # 辺を法とした頂点和の関係は三つの異なる係数1で消去できる。
    assert len(group)+1+len(columns)-rank+4*5-3 == 256
    print(f"old K0 bound: {len(columns)} edge classes, {rank} unit pivots, 256 generators")


def old_rank():
    # 直線箙 A_4 の道代数の四重積と、その次数三の双対。
    v = list(product(range(4), repeat=4))
    paths = [[int(all(a <= b for a, b in zip(x, y))) for y in v] for x in v]
    gram = [[u-v for u, v in zip(row, col)] for row, col in zip(paths, zip(*paths))]
    rank, rest = unit_elimination(gram)
    assert not any(rest) and len(rest) == 52 and rank == 204
    return rank


@cache
def cyclotomic(n):
    # 係数は定数項から順に置く。x^n-1 を真の約数に対する円分多項式で割る。
    a = [-1]+[0]*(n-1)+[1]
    for m in range(1, n):
        if n % m:
            continue
        divisor = cyclotomic(m)
        q = []
        while len(a) >= len(divisor):
            q.append(a[-1])
            for i, c in enumerate(reversed(divisor), 1):
                a[-i] -= c*q[-1]
            assert a.pop() == 0
        assert not any(a)
        a = q[::-1]
    return a


@cache
def residue_size(n):
    f = cyclotomic(n)
    r = len(f)-1
    # 1−g を整基底 1,g,...,g^{r-1} 上の行列で調べる。
    matrix = [[int(i == j)-int(i == j+1)+(f[i] if j == r-1 else 0)
               for j in range(r)] for i in range(r)]
    rank, rest = unit_elimination(matrix)
    assert rank >= r-1
    size = 1 if rank == r else abs(next(iter(rest[0].values())))
    p = next(a for a in range(2, n+1) if n % a == 0)
    m = n
    while m % p == 0:
        m //= p
    assert size == sum(f) == (p if m == 1 else 1)
    return size


def fixed_faces(d):
    # 旧四面体上で、法方向の重みが非零の頂点全体がその錐での最小固定面。
    result = [set() for _ in range(d)]
    for support in combinations(LABELS, 4):
        for cell, base, order in alcoves(d, support):
            w = weights(d, support, cell, base, order)
            for k in range(1, d):
                face = frozenset(v for v, a in zip(cell, w) if k*a % d)
                assert face
                result[k].add(face)
    if d == 2:
        vertices = {tuple(2*int(i == j) for i in LABELS) for j in LABELS}
        triangles = {frozenset(tuple(int(i in pair) for i in LABELS)
                               for pair in combinations(triple, 2))
                     for triple in combinations(LABELS, 3)}
        assert result[1] == {frozenset([v]) for v in vertices} | triangles
    return result


def check_fixed(d):
    fixed = fixed_faces(d)
    # 旧開交叉の Euler 数から閉交叉の和を求め、積を固定した根の指標を直接数える。
    c = [0, 200, 50, 0, 5]
    b = [sum(comb(s, r)*c[s] for s in range(r, 5)) for r in range(5)]
    assert b[1:] == [320, 80, 20, 5]
    chars = [Counter(sum(a) % d for a in product(range(1, d), repeat=r)) for r in range(5)]
    e = 200+50*d+5*d**3
    for k in range(1, d):
        root = chart = 0
        for r in range(1, 5):
            assert d*chars[r][k] == (d-1)**r-(-1)**r
            root += b[r]*chars[r][k]
            # 正次元のトーラスは Euler 数零なので、各旧面上の頂次胞だけを使う。
            for support in combinations(LABELS, r):
                cells = [frozenset(cell) for cell, _, _ in alcoves(d, support)]
                for cell in cells:
                    assert sum(frozenset(f) in fixed[k] for n in range(1, r+1)
                               for f in combinations(cell, n)) == 1
                assert len(cells) == d**(r-1)
            chart += c[r]*len(cells)
        assert chart == root == e
    return e


def check_roots(d):
    # u_i=α_i−β_i の順列を除く全範囲。D_j の最小係数と最大係数の
    # 隣接差が次数零・三の中心への寄与となる。未還元の j=−1 も使う。
    count = 0
    for u in combinations_with_replacement(range(1-d, d), 5):
        if max(u)-min(u) > d:
            continue
        lower, upper = [], []
        for j in range(-1, d):
            row = [(j-x)//d for x in u]
            assert max(row)-min(row) <= 1
            lower.append(min(row))
            upper.append(max(row))
        for exponents, target in ((lower, max(u)), (upper, min(u))):
            delta = [y-x for x, y in zip(exponents, exponents[1:])]
            assert delta == [int(j == target % d) for j in range(d)]
        # 成分ごとに u_i を表す二つの指数の選び方は d−|u_i| 通り。
        mult = factorial(5)
        for m in Counter(u).values():
            mult //= factorial(m)
        for x in u:
            mult *= d-abs(x)
        count += mult
    if d == 2:
        assert count == 2**10
        pairs = [set(a) for a in combinations(LABELS, 2)]
        for a, b in product([set(), *pairs], repeat=2):
            trace = (-1)**int(bool(a-b))-(-1)**int(bool(b-a))
            assert trace == 2*(int(bool(b))-int(bool(a)))
    return count


if __name__ == "__main__":
    old_generators()
    old = old_rank()
    print(f"old Euler matrix: {old} unit pivots, nullity {256-old}")
    for degree in range(2, 9):
        rank = check_fixed(degree)
        roots = check_roots(degree)
        # 境界の H_2 から H_2(U) と普遍係数定理の Ext^1 の各一項を除く。
        boundary = 5*degree**3+50*degree-2
        assert boundary-2 == rank-old
        sizes = {degree//gcd(degree, k): residue_size(degree//gcd(degree, k))
                 for k in range(1, degree)}
        if degree == 2:
            assert (old//2, (rank-old)//2, sizes[2]) == (102, 68, 2)
        print(f"d={degree}: fixed Euler {rank}, root pairs {roots}, "
              f"|O/(1-g)| by order {sizes}, cokernel copies {rank-old}")
