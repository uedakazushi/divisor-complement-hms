#!/usr/bin/env python3
"""第28節の有限計算（v0.40）。標準ライブラリのみを使用する。

法 q の三頂点代数の積から Hom の各行の微分を作る。整数行列の
階数は Q 上で計算する。幾何的な圏の同定や球面間の消滅は検査しない。
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod
from typing import NamedTuple


if not __debug__:
    raise RuntimeError("検算時には -O を外してください。")


def sign(n):
    return -1 if n % 2 else 1


def rank(rows):
    """疎な整数行の辞書を、除算なしの行消去で階数に変換する。"""
    pivots = {}
    for row in rows:
        x = {i: a for i, a in row.items() if a}
        while x:
            i = min(x)
            if i not in pivots:
                pivots[i] = x
                break
            y = pivots[i]
            x = {j: a for j in x.keys() | y.keys()
                 if (a := y[i]*x.get(j, 0) - x[i]*y.get(j, 0))}
    return len(pivots)


def dimensions(basis, d):
    """d[p] は p → p+1 の疎行列。行と列の添字は基底そのもの。"""
    for p in d:
        for row in d[p].values():
            square = Counter()
            for middle, a in row.items():
                for j, b in d[p-1][middle].items():
                    square[j] += a*b
            assert not any(square.values())
    degrees = range(min(basis), max(basis)+1)
    dims = tuple(len(basis[p]) for p in degrees)
    ranks = [rank(d[p].values()) for p in degrees[:-1]]
    cohom = tuple(n-a-b for n, a, b in zip(dims, [0]+ranks, ranks+[0]))
    assert min(cohom) >= 0
    assert sum(sign(p)*(a-b) for p, a, b in zip(degrees, dims, cohom)) == 0
    return dims, tuple(ranks), cohom


A, K, B = range(3)


def multiply(i, j, k, q, r):
    """i→j→k の積の係数。次数 3 の基底 m_ij は p_ji の双対。"""
    if q == r == 3:
        return 0
    if q == 3:  # m_ij p_jk を p_ki で評価
        i, j, k = j, k, i
    elif r == 3:  # p_ij m_jk を p_ki で評価
        i, j, k = k, i, j
    return int(abs(i-j)+abs(j-k) == abs(i-k))


class Complex(NamedTuple):
    terms: tuple  # (複体での次数, 頂点)
    arrows: tuple  # (始項の番号, 終項の番号, 係数)


def point(vertex):
    return Complex(((0, vertex),), ())


def z_complex(a, b, c, d):
    # a,b は A 経由の往復、c,d は B 経由の往復。
    assert a*b*c*d
    return Complex(((-2, K), (-1, A), (-1, B), (0, K)),
                   ((0, 1, a), (1, 3, b), (0, 2, c), (2, 3, d)))


def hom_row(source, target, q):
    """内部次数 q の行。テンソル積の規約で d(f)=δ_T f−(−1)^p f δ_S。

    全次数 p+q による符号と、内部次数 q の射が δ_S の複体次数 1
    を通る符号 (−1)^q を合わせて (−1)^p となる。
    """
    basis = defaultdict(list)
    for i, (s, _) in enumerate(source.terms):
        for j, (t, _) in enumerate(target.terms):
            basis[t-s].append((i, j))
    d = {p-1: {g: {} for g in row} for p, row in basis.items()}
    for p, row in basis.items():
        for i, j in row:
            x, y = source.terms[i][1], target.terms[j][1]
            for u, v, c in target.arrows:
                if j == u and multiply(x, y, target.terms[v][1], q, 0):
                    d[p][i, v][i, j] = c
            for u, v, c in source.arrows:
                if i == v and multiply(source.terms[u][1], x, y, 0, q):
                    d[p][u, j][i, j] = -sign(p)*c
    return basis, d


def check_pairing(source, target, q):
    """反対向きの行も作り、双対性を符号込みで微分と照合する。"""
    basis, d = hom_row(source, target, q)
    dual_basis, dual_d = hom_row(target, source, 3-q)
    for p, row in basis.items():
        assert set(dual_basis[-p]) == {(j, i) for i, j in row}
        for i, j in row:
            # f:i→j と逆向きの双対射 g に対する str(g f)。
            trace = sign(source.terms[i][0] + p*(3-q))
            for (u, v), image in d.get(p, {}).items():
                next_trace = sign(source.terms[u][0] + (p+1)*(3-q))
                assert (trace*dual_d[-p-1][j, i].get((v, u), 0)
                        + sign(2-p-q)*next_trace*image.get((i, j), 0)) == 0
    return dimensions(basis, d)


def check_graph():
    for i, j, k, l in product(range(3), repeat=4):
        for q, r, s in product((0, 3), repeat=3):
            left = multiply(i, j, k, q, r) and multiply(i, k, l, q+r, s)
            right = multiply(j, k, l, r, s) and multiply(i, j, l, q, r+s)
            assert left == right
    coefficients = [(1, 1, 1, 1), (1, -1, 1, 1), (2, 3, -1, -6),
                    (-2, 3, 1, 6), (2, 3, 5, 7), (-7, 6, 5, -49)]
    pairs = Counter()
    for a, b, c, d in coefficients:
        z = z_complex(a, b, c, d)
        for v in (A, B):
            for q in (0, 3):
                assert check_pairing(point(v), z, q) == ((1, 2, 1), (1, 1), (0, 0, 0))
        row0 = check_pairing(point(K), z, 0)
        row3 = check_pairing(point(K), z, 3)
        assert row0 == ((1, 2, 1), (1, 0), (0, 1, 1))
        assert row3 == ((1, 2, 1), (0, 1), (1, 1, 0))
        assert row0[2]+row3[2] == (0, 1, 1, 1, 1, 0)  # 総次数 −2..3
        for e, f, g, h in coefficients:
            other = z_complex(e, f, g, h)
            same = int(a*b*g*h == c*d*e*f)
            pairs[same] += 1
            row0 = check_pairing(z, other, 0)
            row3 = check_pairing(z, other, 3)
            assert row0 == ((1, 4, 6, 4, 1), (1, 2, 4-same, 0), (0, 1, same, same, 1))
            assert row3 == tuple(row[::-1] for row in row0)
            total = tuple(x+y for x, y in zip(row0[2]+(0,)*3, (0,)*3+row3[2]))
            assert total == (0, 1, same, 1+same, 1+same, same, 1, 0)  # −2..5
            assert sum(sign(p)*v for p, v in enumerate(total, -2)) == 0
    assert pairs[0] and pairs[1] > len(coefficients)
    print("Hom(K,Z): 1 in degrees -1..2; End(Z) E2: (1,1,2,2,1,1) in -1..4; "
          f"mixed ratios: {pairs[1]} equal, {pairs[0]} different")


def check_euler():
    # χ(A_j,L)=(1,−1)、Hom(L,B_L) の次数は 0,4。三次元双対性で符号反転。
    chi_a, chi_b = (-n for n in (1, -1))
    chi_k = chi_a + sum(sign(r) for r in (0, 4))
    chi_z = sum(sign(r)*n for r, n in [(-2, chi_k), (-1, chi_a+chi_b), (0, chi_k)])
    assert chi_z == 2
    # D^r は m:P^(r−1)→P^(r+1) の余核と m:P^r→P^(r+2) の核の拡大。
    # P の両端は D で決まる。χ から中央の次元を出し、m の可能な階数を照合。
    p = Counter({0: 1, 1: 2-chi_z, 2: 1})
    candidates = []
    for m0 in range(min(p[0], p[2])+1):
        m = Counter({0: m0})
        d = [p[r+1]-m[r-1]+p[r]-m[r] for r in range(-2, 4)]
        if d == [0, 1, 1, 1, 1, 0]:
            candidates.append(m0)
    assert candidates == [0] and p[1] == 0
    # q^+ と q^- は互いに素な自己交叉 −2 の二球面。
    assert -2*chi_z == -2-2
    print("self pairing: chi(L,Z) = 2, P in degrees 0 and 2, meridian rank 0")


def check_koszul():
    """三切断の四項を滑らかな五次の H=O(1) で検算する。

    高さ l からの内部次数 0 の行は Λ^j C^3 ⊗ S_(j−l)。
    次数 3 以下では五次式の関係はなく、最初の三座標を切断に使う。
    """
    top = []
    for l in range(4):
        basis = {}
        for j in range(4):
            monomials = combinations_with_replacement(range(5), j-l) if j >= l else ()
            basis[j] = list(product(combinations(range(3), j), monomials))
        d = {}
        for j in range(4):
            d[j-1] = {}
            for wedge, monomial in basis[j]:
                row = {}
                for k, i in enumerate(wedge):
                    if i in monomial:
                        reduced = list(monomial)
                        reduced.remove(i)
                        f = (wedge[:k]+wedge[k+1:], tuple(reduced))
                        assert f in basis[j-1]
                        row[f] = sign(k)
                d[j-1][wedge, monomial] = row
        _, _, cohom = dimensions(basis, d)
        assert cohom == (0, 0, 0, 4-l)
        top.append(cohom[3])
    # 内部次数 3 の行は 3−l での内部次数 0 の行の反転双対。
    assert [a+b for a, b in zip(top, reversed(top))] == [5]*4
    print("three-section Koszul rows: (4,3,2,1) + (1,2,3,4) in total degree 3")


def determinant(matrix):
    """整数行列式。前段のピボットによる割り切れ方も検査する。"""
    a = [list(row) for row in matrix]
    n, previous, parity = len(a), 1, 1
    for k in range(n-1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            parity *= -1
        for i, j in product(range(k+1, n), repeat=2):
            value = a[k][k]*a[i][j]-a[i][k]*a[k][j]
            a[i][j], remainder = divmod(value, previous)
            assert remainder == 0
        previous = a[k][k]
    return parity*a[-1][-1]


def inertia(matrix):
    """対称行列を有理数上で合同変換し、正・負・零の個数を数える。"""
    a = [list(map(Fraction, row)) for row in matrix]
    assert a == list(map(list, zip(*a)))
    pos = neg = 0
    while a:
        indices = range(len(a))
        pivot = next((i for i in indices if a[i][i]), None)
        if pivot is None:
            pair = next(((i, j) for i, j in combinations(indices, 2) if a[i][j]), None)
            if pair is None:
                break
            # 対角が全て零なら、e_i を e_i+e_j に取り替える。
            pivot, j = pair
            for i in indices:
                a[pivot][i] += a[j][i]
            for i in indices:
                a[i][pivot] += a[i][j]
        t = a[pivot][pivot]
        pos += t > 0
        neg += t < 0
        keep = [i for i in indices if i != pivot]
        a = [[a[i][j]-a[i][pivot]*a[pivot][j]/t for j in keep] for i in keep]
    return pos, neg, len(a)


def difference(j, k, fn):
    """⟨(T−1)^j v, (T−1)^k w⟩ を fn(n)=⟨v,T^n w⟩ から計算。"""
    return sum(sign(j+k-r-s)*comb(j, r)*comb(k, s)*fn(s-r)
               for r, s in product(range(j+1), range(k+1)))


def check_differences(gram):
    # fn の 1,n,n² の係数ごとに符号と三階差分を検算する。
    for j, k in product(range(4), repeat=2):
        coeff = tuple(difference(j, k, lambda n: n**d) for d in range(3))
        if j+k > 2:
            assert coeff == (0, 0, 0)
        elif j+k == 2:
            assert coeff == (0, 0, 2*sign(j))
        elif j+k == 1:
            assert coeff == (0, sign(j), 1)
        else:
            assert coeff == (1, 0, 0)
    # −2p(n)=−n²G−2nL−2C。対称 C、反対称 L の非零の例を使う。
    indices = list(product(range(3), range(10)))
    raw, changed = [], []
    for j, i in indices:
        row, diff = [], []
        for k, l in indices:
            def pairing(n):
                return -n*n*gram[i][l] - 2*n*(i-l) - 2*(i+l+1)

            row.append(pairing(k-j))
            entry = difference(j, k, pairing)
            if j+k > 2:
                assert entry == 0
            elif j+k == 2:
                assert entry == -2*sign(j)*gram[i][l]
            diff.append(entry)
        raw.append(row)
        changed.append(diff)
    assert determinant(raw) == determinant(changed) == (2**10*determinant(gram))**3
    assert inertia(raw) == inertia(changed) == (20, 10, 0)


def check_pairs():
    edges = list(combinations(range(5), 2))
    tests = set(product(edges, edges, range(1, 8)))
    short = {(i, j, n) for i, j, n in tests if n <= 3}
    both = {(i, j, n) for i, j, n in short if n <= 2 or i == j}
    assert (len(tests), len(short), len(both), len(short-both)) == (700, 300, 210, 90)
    a = [[int(len(set(i) & set(j)) == 1) for j in edges] for i in edges]
    # B_IJ と C_IJ の二次元成分は、両方の切断を横切る辺を分割する。
    for i, j in product(range(10), repeat=2):
        left, right = set(edges[i]), set(edges[j])
        r, u = set(range(5))-left-right, left & right
        s, t = left-right, right-left
        for l, (x, y) in enumerate(edges):
            b = int((x in r and y in u) or (x in u and y in r))
            c = int((x in s and y in t) or (x in t and y in s))
            assert a[i][l]*a[j][l] == b+c
    assert determinant(a) == 6 * 1**4 * (-2)**5 == -192
    for eigenvalue, dimension in ((6, 1), (1, 4), (-2, 5)):
        rows = [{j: v-eigenvalue*(i == j) for j, v in enumerate(row)}
                for i, row in enumerate(a)]
        assert 10-rank(rows) == dimension
    # A diag(h) Aᵀ は全ての正の重みで正定値。二例で慣性指数も確認。
    for weights in ((1,)*10, tuple(range(1, 11))):
        gram = [[sum(w*x*y for w, x, y in zip(weights, u, v)) for v in a] for u in a]
        assert rank(dict(enumerate(row)) for row in gram) == 10
        assert determinant(gram) == 192**2 * prod(weights)
        assert inertia(gram) == (10, 0, 0)
        check_differences(gram)
    print("height tests: 700 -> 300 = 210 + 90; det A = -192; positive Gram rank 10; "
          "three-height inertia (20,10,0)")


if __name__ == "__main__":
    check_graph()
    check_euler()
    check_koszul()
    check_pairs()
