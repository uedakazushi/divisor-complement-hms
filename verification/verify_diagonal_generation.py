"""§3 の対角層・最大退化の生成判定に使う有限計算。

多項式恒等式、双対複体、線束の次数と Smith 標準形の模型を検算する。
導来圏での分解の存在、双対性、HMS 自体の証明ではない。
"""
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


if __name__ == "__main__":
    check_factorization()
    check_residues()
    check_degrees()
    check_jet()
    check_trace_bound()
