"""対角層・最大退化の生成判定と二項積の Hochschild 鎖に使う有限計算。

多項式恒等式、双対複体、線束の次数と Smith 標準形の模型を検算する。
導来圏での分解の存在、双対性、HMS 自体の証明ではない。
"""
from functools import cache
from itertools import combinations, product
from math import lcm, prod

from sympy import Matrix, expand, eye, symbols, zeros


def check_factorization():
    # 外積代数の基底を部分集合で表し、対角イデアルの Koszul 微分を使う。
    x, y = symbols("x1:5"), symbols("y1:5")
    even, odd = ([m for m in range(16) if m.bit_count() % 2 == p] for p in (0, 1))
    for r in range(1, 5):
        t = prod(x[:r])
        g = t - prod(y[:r])
        d = zeros(16)
        for i in range(4):
            # x1...xr - y1...yr の望遠和の係数
            divided = prod(y[:i]) * prod(x[i+1:r]) if i < r else 0
            for m in range(16):
                sign = (-1)**((m % (1 << i)).bit_count())
                weight = x[i] - y[i] if m & (1 << i) else divided
                d[m ^ (1 << i), m] = sign * weight
        a, c = d.extract(even, odd), d.extract(odd, even)
        for u, v in ((a, c), (c, a)):
            assert (u*v).applyfunc(expand) == g*eye(8)
            # coker(u) 上で t 倍が v と x1 u' を経由する。
            deriv = x[0] * (u.diff(x[0])*v + u*v.diff(x[0]))
            assert deriv.applyfunc(expand) == t*eye(8)
    print("Koszul 行列分解と偏微分の恒等式 OK (r = 1, 2, 3, 4)")


def check_residues():
    # F_2 の扇と二つの P^1 の扇の積。向きは頂点番号順とする。
    rays = [(1, 0, 0, 0), (0, 1, 0, 0), (-1, 2, 0, 0), (0, -1, 0, 0),
            (0, 0, 1, 0), (0, 0, -1, 0), (0, 0, 0, 1), (0, 0, 0, -1)]
    facets = [tuple(sorted((i, (i+1) % 4, j, k)))
              for i, j, k in product(range(4), (4, 5), (6, 7))]
    faces = [sorted({s for f in facets for s in combinations(f, k)})
             for k in range(1, 5)]
    counts = [len(f) for f in faces]
    assert counts == [8, 24, 32, 16]
    boundary = []
    for k in range(1, 4):
        b = zeros(counts[k-1], counts[k])
        for j, simplex in enumerate(faces[k]):
            for i in range(k+1):
                b[faces[k-1].index(simplex[:i] + simplex[i+1:]), j] = (-1)**i
        if boundary:
            assert (boundary[-1]*b).is_zero_matrix
        boundary.append(b)
    ranks = [b.rank() for b in boundary]
    assert ranks == [7, 17, 15]
    betti = [n - a - b for n, a, b in zip(counts, [0]+ranks, ranks+[0])]
    assert betti == [1, 0, 0, 1]

    # dlog t ∧ Ω が標準四形式なら Ω に第 2,3,4 成分の外積を使える。
    diff = Matrix([eye(4).row(i) - eye(4).row(i+1) for i in range(3)])
    assert diff * Matrix.ones(4, 1) == zeros(3, 1)
    assert diff[:, 1:].det() == -1
    residue = Matrix([Matrix([rays[i] for i in f]).det() for f in faces[3]])
    assert set(residue) == {-1, 1}
    assert boundary[-1] * residue == zeros(counts[2], 1)
    assert residue.dot(residue) == 16
    print(f"双対複体 f={counts}, 境界階数={ranks}, Betti={betti}, 留数の二乗和=16")


def check_degrees():
    # H=(1,1), F=(1,0) となる一般 fiberの H, H+F, 3H−2F。
    six = {(s*(a+b), s*a, -s) for a, b in ((1, 0), (1, 1), (3, -2))
           for s in (-1, 1)}
    assert len(six) == 6
    # 四番目の因子で二種類に捻り、垂直な V の冪は一般 fiber で自明になる。
    bundles = [(d+(u,), j) for d, u, j in product(six, (0, 1), range(4))]
    assert len(set(bundles)) == 48
    for degree, _ in bundles:
        for twist in (0, -2):
            assert -1 in [twist - a for a in degree]
    # 四重二次の切断数、スカラーと ambient の無限小自己同型を引いた値。
    assert 3**4 - 1 - 4*3 == 68
    print("一般 fiber の 12 次数、垂直捻りを含む 48 項の消滅条件と次元下界 68 OK")


def check_jet():
    # d^0 = t^e の一成分では t^j が mod t^n で閉 ⇔ j+e ≥ n。
    # n=e+3 では t^3 が見かけ上閉だが、R 上の核は零。
    for e in range(1, 17):
        for n in range(1, e+9):
            closed = [j for j in range(n) if j+e >= n]
            assert min(closed) == max(0, n-e)
            if n >= e+4:
                assert all(j >= 4 for j in closed)
            if n == e+3:
                assert 3 in closed
            if n >= e+1:
                assert 0 not in closed
    print("Smith 一成分の有限次数模型 OK (1 ≤ e ≤ 16、境界 n=e+3, e+4 を含む)")


def check_trace_bound():
    # 左加群の各射影に S を反復し、区間と shift を追う。
    for a in range(2, 25):
        n = a-1
        for r in range(1, a+1):
            low = []
            for i in range(1, n+1):
                x, y, degree = i, n, 0
                for _ in range(r):
                    if y == n:
                        x, y = 1, x
                    else:
                        x, y, degree = x+1, y+1, degree+1
                if r == a:
                    assert (x, y, degree) == (i, n, a-2)
                elif i+r-1 <= n:
                    assert (x, y, degree) == (r, i+r-1, r-1)
                else:
                    assert (x, y, degree) == (i+r-n-1, r-1, r-2)
                    if x <= i <= y:
                        assert x <= i-1 and i >= 2
                        low.append(i)
            if r < a:
                assert low == list(range(n-r+2, r))
    def trace_offset(powers, ell):
        lower = 0
        for a in powers:
            quotient, remainder = divmod(ell, a)
            lower += quotient*(a-2) + max(remainder-1, 0)
        return lower - 2*ell

    for powers, size, length in (((5, 5, 5, 5), 16, 51), ((3, 6, 6, 6), 19, 60),
                                 ((8, 8, 8), 25, 78), ((5, 10, 10), 31, 96)):
        # 一頂点の C_1 因子は b_2(l) = 0 で寄与しない。
        # l = m h + r とし、混合型でも各剰余類で f(l) は m の一次式。
        h = lcm(*powers)
        slope = sum((h//a)*(a-2) for a in powers)-2*h
        assert slope == 2
        possible = []
        for r in range(h):
            offset = trace_offset(powers, r)
            assert trace_offset(powers, h+r) == offset+slope
            limit = max(0, (4-offset)//slope + 1)
            for m in range(limit):
                ell = h*m+r
                assert trace_offset(powers, ell) == m*slope+offset <= 4
                possible.append(ell)
            assert trace_offset(powers, h*limit+r) > 4
        assert max(possible) == size
        assert 3*max(possible)+3 == length
        print(f"h={h}, f(l) ≤ 4 の最大 l={size}, 長さ上界 N={length}")
        # Proposition 9.14. Dualizing HH^{d,2-d} gives d+1 = 3 ell.
        # Only residues with f(ell) <= 0 contribute. Higher periods
        # have strictly greater f, hence are excluded as above.
        small = sorted(j for j in possible if j > 0 and trace_offset(powers, j) <= 0)
        assert small == {5: [1, 2, 6], 6: [1, 2, 7],
                         8: [1, 2, 3, 9], 10: [1, 2, 3, 11]}[h]
        bound = 3*max(small)-1
        assert bound == 3*h+2 == {5: 17, 6: 20, 8: 26, 10: 32}[h]
        print(f"h={h}, f(l) ≤ 0: {small}, arity bound L={bound}")
    # Non-suspended cochain with internal parity s. Move the last
    # letter cyclically, or first absorb the first input on the left.
    for s, first, second, rest, last in product(range(2), repeat=5):
        assert (s*first + s*second - s*(first+second)) % 2 == 0
        end = s*first + last*(first+second+rest+s)
        rotated = last*(first+second+rest) + s*(last+first)
        assert (end-rotated) % 2 == 0
    print("trace duality: 32 parity tests")
    # 先頭が M の部分複体、先頭が C の商の両方で、消す C の
    # 間隔番号と前の区切り数が一致する。最後の巡回項も含む。
    for l in range(1, 6):
        for extra in (0, 1):
            k = l+extra
            for runs in product(range(4), repeat=k):
                twist = sum(p*j for p, j in enumerate(runs))
                for p, j in enumerate(runs):
                    if not j:
                        continue
                    after = sum(i*(v-(i == p)) for i, v in enumerate(runs))
                    prefix = sum(runs[:p])
                    for u in range(j+1):
                        assert (prefix+p+u+after-twist) % 2 == (prefix+u) % 2
    print("区間表現と trace の低次数、bar 符号、長さ上界 51, 60, 78, 96 OK")


def factor_cycle(n, start, radical_square_zero):
    """各 M の実際の始点・終点と、直後にこの因子で進む矢の本数。"""
    assert 1 <= start <= n
    if n == 1:
        block = [(1, 1, 0)]*2
    elif radical_square_zero:
        block = ([(j+1, j, 0) for j in range(start-1, 0, -1)]
                 + [(1, 1, n-1), (n, n, 0)]
                 + [(j+1, j, 0) for j in range(n-1, start-1, -1)])
    else:
        assert start == 1
        block = [(j, j, 1) for j in range(1, n)] + [(n, n, 0), (n, 1, 0)]
    assert len(block) == n+1
    for (_, target, count), (source, _, _) in zip(block, block[1:]+block[:1]):
        assert target+count == source
    return block


def shuffles(counts):
    """同じ方向の矢の順を保った全 shuffle と、方向順からの置換符号。"""
    if not any(counts):
        yield (), 1
    for i, count in enumerate(counts):
        if count:
            remaining = counts[:i]+(count-1,)+counts[i+1:]
            for tail, sign in shuffles(remaining):
                yield (i,)+tail, sign*(-1)**sum(counts[:i])


def check_top_cycle(powers, starts, radical_square_zero, expected):
    """最上位の鎖を実際に展開し、非懸垂の b_2 の各項を整数上で足す。

    双対因子の間は可換な格子の基底で計算する。検算対象は鎖の非零性と
    閉性であり、境界でないことや高次積との pairing ではない。
    """
    h = lcm(*powers)
    d = 3*h+2
    assert len(powers) == len(starts)
    cycles = [factor_cycle(a-1, i, radical_square_zero)*(h//a)
              for a, i in zip(powers, starts)]

    def path(x, y):
        return all(1 <= i <= j < a and (not radical_square_zero or j-i <= 1)
                   for i, j, a in zip(x, y, powers))

    # 基底 (内部次数, 始点, 終点) を 1 byte の記号にして長い語を圧縮する。
    # 道は順に書き、双対道は逆向きにたどる。
    symbols_used = {}
    basis = []

    def letter(degree, x, y):
        assert path(x, y) if degree == 0 else path(y, x)
        key = degree, x, y
        if key not in symbols_used:
            symbols_used[key] = len(basis)
            basis.append(key)
        return symbols_used[key]

    @cache
    def multiply(left, right):
        u, x, y = basis[left]
        v, z, t = basis[right]
        assert y == z
        if u+v == 6:
            return None
        if u+v == 3:
            # 残る双対道の存在条件。もとの道は各 Hom の唯一の基底。
            return letter(3, x, t) if path(t, x) else None
        if path(x, t):
            assert sum(j-i for i, j in zip(x, t)) == 2
            assert sum(i != j for i, j in zip(x, t)) == 2
            return letter(0, x, t)
        assert radical_square_zero and sum(i != j for i, j in zip(x, t)) == 1
        return None

    leading = bytes([letter(3, starts, starts)])
    gaps = []
    for position in zip(*cycles):
        source, target, counts = zip(*position)
        gap = []
        for order, sign in shuffles(counts):
            # 同一方向内の順序は固定。符号を反転数から独立にも検査する。
            inv = sum(i > j for k, i in enumerate(order) for j in order[k+1:])
            assert sign == (-1)**inv
            word = [letter(3, source, target)]
            x = target
            for i in order:
                y = x[:i]+(x[i]+1,)+x[i+1:]
                word.append(letter(0, x, y))
                x = y
            gap.append((bytes(word), sign))
        gaps.append(gap)
    assert len(gaps) == h

    support = set()
    boundary = {}
    faces = 0
    for terms in product(*gaps):
        pieces, signs = zip(*terms)
        word = leading+b''.join(pieces)
        assert len(word) == d+1 and word not in support
        support.add(word)
        internal = sum(basis[c][0] for c in word)
        assert internal == 3*h+3
        sign = prod(signs)
        for j in range(d+1):
            k = (j+1) % (d+1)
            value = multiply(word[j], word[k])
            if basis[word[j]][0] or basis[word[k]][0]:
                # 先頭の双対頂点と最後の文字の巡回積も含む。
                assert value is None
            if value is None:
                continue
            assert j < d
            face = word[:j]+bytes([value])+word[j+2:]
            boundary[face] = boundary.get(face, 0) + sign*(-1)**j
            faces += 1
    assert len(support) == expected
    if radical_square_zero:
        assert expected == 1
        full, = support
        letters = [basis[c] for c in full[1:]]
        vertices = [starts]+[y for _, _, y in letters]
        assert vertices[-1] == starts and len(set(vertices)) == d
        assert all(vertices[i] == x for i, (_, x, _) in enumerate(letters))
        allowed = []
        for k in range(1, d+1):
            if k % 3 == 0:
                continue
            shift = (2 if k % 3 == 2 else 1)-k
            for i in range(d-k+1):
                deg = sum(a for a, _, _ in letters[i:i+k])+shift
                x, y = vertices[i], vertices[i+k]
                if (deg == 0 and path(x, y)) or (deg == 3 and path(y, x)):
                    allowed.append((i, k, deg))
        assert allowed == [(i, 1, a) for i, (a, _, _) in enumerate(letters)]+[(0, d, 0)]
        print(f"h={h}, Q, {d} 頂点, 長さ 2–{d-1} の許容窓なし")

    active = sum(a > 2 for a in powers)  # 一頂点因子には矢がない。
    assert faces == (0 if radical_square_zero else expected*(h-2)*(active-1))
    assert faces == 2*len(boundary) and not any(boundary.values())
    print(f"h={h}, d={d}, 内部次数={3*h+3}, {len(support)} 語, "
          f"b_2=0（{faces} 非零項、{len(boundary)} 組の相殺）")


if __name__ == "__main__":
    check_factorization()
    check_residues()
    check_degrees()
    check_jet()
    check_trace_bound()
    check_top_cycle((5, 5, 5, 5), (1, 1, 1, 1), False, 13824)
    check_top_cycle((2, 8, 8, 8), (1, 1, 1, 1), False, 46656)
    check_top_cycle((5, 5, 5, 5), (1, 2, 3, 4), True, 1)
    check_top_cycle((3, 6, 6, 6), (1, 2, 3, 5), True, 1)
    check_top_cycle((2, 8, 8, 8), (1, 1, 2, 3), True, 1)
    check_top_cycle((2, 5, 10, 10), (1, 1, 2, 3), True, 1)
