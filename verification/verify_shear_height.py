#!/usr/bin/env python3
"""第30節の整数交代形式と高さ零の補正の有限検算（v0.42）。

標準ライブラリのみを使う。節点から来る二つの消滅類の法二の対応を
入力として、合同の各桁から整数上の補正までを格子の例で追う。
幾何的なモノドロミー群の決定や Floer 次数の集中は検算の対象外。
"""
from fractions import Fraction as Q
from itertools import combinations, product


if not __debug__:
    raise RuntimeError("検算時には -O を外してください。")


LABELS = tuple(combinations(range(1, 6), 2))
TEN = range(10)
IJ = tuple(product(TEN, repeat=2))
PAIRS = tuple(combinations(TEN, 2))
J = tuple(LABELS.index(pair) for pair in ((1, 2), (1, 3), (1, 4), (2, 5)))
REST = tuple(i for i in TEN if i not in J)


def eliminate(matrix, inverse=False):
    """有理数上の階数と行列式。正則なときは逆行列も求められる。"""
    n = len(matrix)
    rows = [list(map(Q, row)) for row in matrix]
    if inverse:
        for i, row in enumerate(rows):
            row.extend(int(i == j) for j in range(n))
    rank, det = 0, 1
    for j in range(n):
        pivot = next((i for i in range(rank, n) if rows[i][j]), None)
        if pivot is None:
            det = 0
            continue
        if pivot != rank:
            rows[rank], rows[pivot] = rows[pivot], rows[rank]
            det *= -1
        t = rows[rank][j]
        det *= t
        rows[rank] = [a/t for a in rows[rank]]
        for i in range(n):
            if i != rank and rows[i][j]:
                rows[i] = [x-rows[i][j]*y for x, y in zip(rows[i], rows[rank])]
        rank += 1
    if inverse:
        assert rank == n
        return det, [row[n:] for row in rows]
    return rank, det


def multiply(a, b):
    columns = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in columns] for row in a]


def check_fixed_points(b):
    # 三重交叉の点の係数は 1/16。旧対象の定数階数に対しては寄与が消える。
    assert 16*Q(1, 16)-5*Q(1, 5) == 0
    matrix = []
    for label in LABELS:
        def rank(subset):
            return (-1)**len(set(label) & set(subset))

        values = []
        for edge in LABELS:
            triple = set(range(1, 6))-set(edge)
            z = 16*Q(1, 16)*rank(triple)-Q(sum(rank([k]) for k in range(1, 6)), 5)
            assert z == Q(4, 5)-2*(len(set(label) & set(edge)) == 1)
            values.append(z)
        matrix.append(values)
    for root, multiplicity in ((-4, 1), (-2, 4), (4, 5)):
        shifted = [[matrix[i][j]-root*(i == j) for j in TEN] for i in TEN]
        assert 10-eliminate(shifted)[0] == multiplicity
    det, inverse = eliminate(matrix, inverse=True)
    assert det == (-4)*(-2)**4*4**5 == -65536
    for eps in (1, -1):
        z = multiply(inverse, [[Q(eps*x, 4) for x in row] for row in b])
        cross = multiply(matrix, z)
        assert all(cross[i][j]-cross[j][i] == Q(eps*b[i][j], 2) for i, j in IJ)
    print("fixed points: spectrum -4 (1), -2 (4), 4 (5); det = -65536")


def linear(*terms):
    result = {}
    for coefficient, vector in terms:
        for i, x in vector.items():
            result[i] = result.get(i, 0) + coefficient*x
    return {i: x for i, x in result.items() if x}


def sp(x, y):
    return sum((-a if i % 2 else a)*y.get(i ^ 1, 0) for i, a in x.items())


def hyperbolic(x, y):
    return sum(a*y.get(i ^ 1, 0) for i, a in x.items())


def gram(xs):
    return [[sp(x, y) for y in xs] for x in xs]


def transvection(v, x, exponent):
    return linear((1, v), (exponent*sp(v, x), x))


def shear(v, x, r, coefficient):
    return linear((1, v), (coefficient*sp(v, r), x), (coefficient*sp(v, x), r))


# 計算に使う直和因子だけを取る。最初の四対は R^∨ と R、
# 次の十六対は M/(M∩R)、最後の一対は旧非退化部分。
BASIS = tuple({i: 1} for i in range(42))
DUAL, RAD = BASIS[:8:2], BASIS[1:8:2]
U, W = BASIS[8:40:2], BASIS[9:40:2]
OLD, OLD_DUAL = BASIS[40:]


def run_word(v, word):
    for x, n in word:  # 記載順に作用
        v = transvection(v, x, n)
    return v


def u_word(x, r, exponent=1):
    assert sp(x, r) == 0
    return [(x, -2*exponent), (linear((1, x), (2, r)), 2*exponent)]


def central_word(r, exponent):
    """T_r の 16 乗と U_x U_y U_{x+y}^{−1}=T_r^{−8} を使う。"""
    assert exponent % 8 == 0
    x, y = U[0], W[0]
    k, rem = divmod(exponent, 16)
    word = [(x, -4*k), (linear((1, x), (-2, r)), 2*k), (linear((1, x), (2, r)), 2*k)]
    if rem:
        # 余りは +8。上式の逆を記載順に作用させる。
        word += u_word(x, r, -1)+u_word(y, r, -1)+u_word(linear((1, x), (1, y)), r)
    return word


def check_squares():
    x = linear((1, U[0]), (Q(5, 3), W[2]), (-3, RAD[0]))
    y = W[0]
    r = linear((1, RAD[1]), (Q(-2, 7), RAD[2]))
    a, b = linear((1, x), (2, r)), linear((1, x), (-2, r))
    assert sp(x, y) == 1
    minus_eight = u_word(linear((1, x), (1, y)), r, -1)+u_word(y, r)+u_word(x, r)
    for v in BASIS:
        assert run_word(v, [(b, -2), (a, 2)]) == shear(v, x, r, 8)
        assert run_word(v, [(x, -4), (b, 2), (a, 2)]) == transvection(v, r, 16)
        assert run_word(v, u_word(x, r)) == transvection(shear(v, x, r, 4), r, 8)
        assert run_word(v, minus_eight) == transvection(v, r, -8)
        assert run_word(v, u_word(x, r)+minus_eight) == shear(v, x, r, 4)


def assemble(x, r):
    """1+4S_{x,r} を偶数冪の語で作る。根基成分も二方向の差で表す。"""
    terms = []
    for i, a in x.items():
        assert 8 <= i < 40 or BASIS[i] in RAD
        if i < 8:
            terms.extend([(a, linear((1, U[0]), (1, BASIS[i]))), (-a, U[0])])
        else:
            terms.append((a, BASIS[i]))
    assert linear(*terms) == x
    word = []
    for a, y in terms:
        word += u_word(y, r, a)
    # 各 U の中心項と、積を取るときの順序に依存する中心項。
    extra = 8*sum(a for a, _ in terms)
    extra += 16*sum(a*b*sp(y, z) for (a, y), (b, z) in combinations(terms, 2))
    assert all(n % 2 == 0 for _, n in word)
    return word, extra


def check_assembly():
    check_squares()
    x = linear((3, U[1]), (-2, W[1]), (7, RAD[2]))
    r = RAD[0]
    word, error = assemble(x, r)
    assert error == 8-96
    for v in BASIS:
        assert run_word(v, word) == transvection(shear(v, x, r, 4), r, error)
        assert run_word(v, word+central_word(r, -error)) == shear(v, x, r, 4)
    print("transvections: rational identities and nonzero central correction verified")


def selectors():
    # 二次切断側では最初の 11U への射影だけで足りる。
    # w_i の e_j 係数に非対称な例を入れても、第十一対の利用で寄与は零。
    e, f = BASIS[:22:2], BASIS[1:22:2]
    projected = [linear((2, f[i]), *((2*(3*i-j+1), e[j]) for j in TEN)) for i in TEN]
    directions = {}
    for i, j in PAIRS:
        a = linear((1, e[i]), (1, e[j]), (1, e[10]), (-1, f[10]))
        assert hyperbolic(a, a) == -2 and hyperbolic(a, e[10]) == -1
        t = [Q(hyperbolic(w, a), 2) for w in projected]
        assert t == [int(k in (i, j)) for k in TEN]
        assert [t[k]*t[l] for k, l in PAIRS] == [int(pair == (i, j)) for pair in PAIRS]
        # 三次元側では同じ法二の指定を満たす方向の例を取る。
        directions[i, j] = linear((1, W[i]), (1, W[j]), (2, W[(i+2*j) % 10]),
                                  (2, U[10+i % 2]), (2, W[10+j % 2]), (2, RAD[(i+j) % 4]))
    assert len(directions) == 45 and any(sp(x, y) for x, y in combinations(directions.values(), 2))
    return directions


def coordinates():
    # Z^5/Z1 での四本の基底。その双対に関する十本の係数を返す。
    rows = [[int(k in pair)-int(5 in pair) for k in range(1, 5)] for pair in LABELS]
    det, inverse = eliminate([rows[i] for i in J], inverse=True)
    assert abs(det) == 1
    coords = multiply(rows, inverse)
    assert all(x.denominator == 1 for row in coords for x in row)
    return [tuple(map(int, row)) for row in coords]


def initial_vectors(coords):
    # z_i=(v_i−o)/2。相互交叉が偶数で、o·v_i=4 となる例。
    z = []
    for i, row in enumerate(coords):
        terms = [(2, OLD_DUAL), (1, U[i])]
        terms.extend((a, y) for a, y in zip(row, DUAL))
        terms.extend((2*((31*i+17*j)**2-593), W[j]) for j in range(i))
        z.append(linear(*terms))
    return z


def lift_bits(coords, directions, h):
    z = initial_vectors(coords)
    v = [linear((2, x), (1, OLD)) for x in z]
    assert all(sp(OLD, x) == 4 for x in v)
    assert all(sp(v[i], v[j]) == 4*sp(z[i], z[j]) for i, j in IJ)
    assert all(sp(z[i], z[j]) % 2 == 0 for i, j in PAIRS)
    assert all(sp(x, delta) % 2 == (l in pair)
               for pair, delta in directions.items() for l, x in enumerate(z))
    assert h > 0 and h & (h-1) == 0
    moves = 0
    # h=8 なら k=1..3、h=256 なら k=1..13。整数のまま逐次更新する。
    for k in range(1, (h*h//4).bit_length()-1):
        step = 2**k
        assert all(sp(z[i], z[j]) % step == 0 for i, j in PAIRS)
        for (i, j), delta in directions.items():
            if sp(z[i], z[j]) % (2*step) == 0:
                continue
            moves += 1
            old = z[i]
            z[i] = transvection(old, delta, step)
            v[i] = transvection(v[i], delta, step)
            assert v[i] == linear((2, z[i]), (1, OLD))
            for l in TEN:
                if l != i:
                    change = sp(z[i], z[l])-sp(old, z[l])
                    assert change == -step*sp(old, delta)*sp(z[l], delta)
                    assert change % (2*step) == step*(l == j)
        assert all(sp(z[i], z[j]) % (2*step) == 0 for i, j in PAIRS)
    assert moves and any(sp(v[i], v[j]) for i, j in PAIRS)
    assert all(sp(v[i], v[j]) % (h*h) == 0 for i, j in IJ)
    print(f"h={h}: 45 independent pair patterns, {moves} updates, B = 0 mod {h*h}")
    return v


def exact_adjustment(v, h):
    assert h in (8, 256)
    factor = h//8
    assert all(sp(v[i], r) == 2*(i == j) for i in J for j, r in zip(J, RAD))

    def lift(x):
        assert all(sp(v[j], x) % 2 == 0 for j in J)
        return linear((1, x), *((-sp(v[j], x)//2, r) for j, r in zip(J, RAD)))

    # 残る六汎関数はこの例で w_a (a∉J) に対して 2 倍の単位行列。
    assert all(sp(v[i], lift(W[a])) == 2*(i == a) for i in REST for a in REST)

    def project(x):
        row = [sp(v[i], lift(x)) for i in REST]
        assert all(t % 2 == 0 for t in row)
        return linear((1, x), *((-t//2, W[i]) for i, t in zip(REST, row)))

    kept = J+tuple(range(10, 16))
    u, w = ([project(family[i]) for i in kept] for family in (U, W))
    assert all(sp(u[i], u[j]) == sp(w[i], w[j]) == 0
               and sp(u[i], w[j]) == (i == j) for i, j in IJ)
    assert all(sp(y, lift(x)) == 0 for y in v for x in u+w)
    b = gram(v)
    assert all(b[i][j] % (h*h) == 0 for i, j in IJ)
    target = [[-entry//(h*h) for entry in row] for row in b]
    d = [linear((1, u[i]), *((target[j][i], w[j]) for j in range(i))) for i in TEN]
    assert gram(d) == target
    xs = [lift(x) for x in d]
    assert all(sp(v[i], xs[j]) == 0 and sp(xs[i], xs[j]) == target[i][j]
               for i, j in IJ)
    moved = []
    for i in TEN:
        s = next(linear((t//2, r)) for r in RAD if abs(t := sp(v[i], r)) == 2)
        assert sp(v[i], s) == 2
        x = linear((factor, xs[i]))
        word, extra = assemble(x, s)
        word += central_word(s, -extra)
        assert all(run_word(y, word) == shear(y, x, s, 4) for y in BASIS)
        moved.append(run_word(v[i], word))
        assert moved[i] == linear((1, v[i]), (h, xs[i]))
    assert all(sp(moved[i], moved[j]) == b[i][j]+h*h*target[i][j] == 0 for i, j in IJ)
    # lift(w_j) は旧部分と直交するので、この対が商での一次独立性を検出する。
    assert all(sp(moved[i], lift(w[j])) == h*(i == j) for i, j in IJ)
    print(f"h={h}: exact cancellation, quotient test matrix {h} I_10")


def main():
    check_assembly()
    patterns, coords = selectors(), coordinates()
    for h in (8, 256):
        v = lift_bits(coords, patterns, h)
        if h == 8:
            check_fixed_points(gram(v))
        exact_adjustment(v, h)


if __name__ == "__main__":
    main()
