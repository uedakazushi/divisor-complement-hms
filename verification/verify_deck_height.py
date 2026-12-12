#!/usr/bin/env python3
"""v0.41 二重被覆の反不変格子と高さの作用を整数・有理数で検算する。

第27節の星状細分で豊富な因子と十指標の係数を計算する。
格子の座標は数値例であり、幾何的な移送は構成しない。
Python 標準ライブラリと同梱の verify_star_windows.py を使用する。
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, prod


if not __debug__:
    raise RuntimeError("検算時には -O を外してください。")


PAIRS = tuple(combinations(range(1, 6), 2))
TEN = range(10)
IJ = tuple(product(TEN, repeat=2))
# 12,13,...,45 の辞書順。下の star_coefficients で検算する。
P0 = [
    [2, 3, 3, 3, 3, 3, 3, 13, 8, 8],
    [3, 2, 3, 3, 3, 8, 8, 3, 3, 8],
    [3, 3, 2, 3, 8, 3, 8, 3, 8, 3],
    [3, 3, 3, 2, 13, 13, 3, 13, 3, 3],
    [3, 3, 8, 13, 2, 3, 3, 3, 3, 8],
    [3, 8, 3, 13, 3, 2, 3, 3, 8, 3],
    [3, 8, 8, 3, 3, 3, 2, 13, 3, 3],
    [13, 3, 3, 13, 3, 3, 13, 2, 3, 3],
    [8, 3, 8, 3, 3, 8, 3, 3, 2, 3],
    [8, 8, 3, 3, 8, 3, 3, 3, 3, 2],
]
R = [[P0[i][j]-4*(i == j) for j in TEN] for i in TEN]
A = [[int(len(set(i) & set(j)) == 1) for j in PAIRS] for i in PAIRS]


def lattice(planes, diagonal):
    """各基底ベクトルについて、非直交な相手の番号と対の値を返す。"""
    return ([(i ^ 1, planes[i//2]) for i in range(2*len(planes))]
            + [(i, n) for i, n in enumerate(diagonal, 2*len(planes))])


# H は旧曲面。被覆の不変格子には H(2) を用いる。
H = lattice([1]*4, [1]*5+[-1]*40)
L = lattice([1]*16+[2]*4, [-2]*45)
BASE = [{i: 1} for i in range(len(H))]
UNIT = [{i: 1} for i in range(len(L))]
E, F = UNIT[:20:2], UNIT[1:20:2]


def linear(terms):
    result = {}
    for a, vector in terms:
        for i, x in vector.items():
            result[i] = result.get(i, 0) + a*x
    return {i: x for i, x in result.items() if x}


def apply(columns, v):
    return linear((a, columns[i]) for i, a in v.items())


def dot(x, y, form=L):
    return sum(a*form[i][1]*y.get(form[i][0], 0) for i, a in x.items())


def gram(vectors, form=L):
    return [[dot(x, y, form) for y in vectors] for x in vectors]


def rank(columns):
    pivots = {}
    for v in columns:
        v = {i: a for i, a in v.items() if a}
        while v:
            i = min(v)
            if i not in pivots:
                pivots[i] = linear([(Q(1, v[i]), v)])
                break
            v = linear([(1, v), (-v[i], pivots[i])])
    return len(pivots)


def invariants(matrix):
    """合同変換と Schur 補で慣性指数と行列式を求める。"""
    a = [list(map(Q, row)) for row in matrix]
    assert a == list(map(list, zip(*a)))
    pos = neg = 0
    det = 1
    while a:
        ids = range(len(a))
        i = next((k for k in ids if a[k][k]), None)
        if i is None:
            pair = next(((k, l) for k, l in combinations(ids, 2) if a[k][l]), None)
            if pair is None:
                det = 0
                break
            i, j = pair
            for k in ids:
                a[i][k] += a[j][k]
            for k in ids:
                a[k][i] += a[k][j]
        t = a[i][i]
        pos += t > 0
        neg += t < 0
        det *= t
        keep = [k for k in ids if k != i]
        a = [[a[k][l]-a[k][i]*a[i][l]/t if a[k][i] and a[i][l] else a[k][l]
              for l in keep] for k in keep]
    return (pos, neg, len(a)), det


def check_local():
    # δ_ij の辞書順。C の対角は 1、上隣は −1。
    ids = range(16)

    def c(i, j):
        return int(i == j)-int(j == i+1)

    def tensor(i, j):
        return c(i//4, j//4)*c(i % 4, j % 4)

    g = [[-tensor(i, j)-tensor(j, i) for j in ids] for i in ids]
    assert invariants(g) == ((2, 14, 0), 16)
    e = (0, 1, 1, 0, 1, 2, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0)
    f = (-1, -1, 0, 0, -1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0)
    p = (0, 1, 1, 1, 1, 2, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0)
    q = (-1, -2, -1, 0, -2, -2, 0, 1, -1, 0, 1, 0, 0, 0, 0, 0)
    vectors = [e, f, p, q, (1,)+(0,)*15, (0, 1)+(0,)*14]
    block = [[sum(x[i]*g[i][j]*y[j] for i in ids for j in ids)
              for y in vectors] for x in vectors]
    assert block == [
        [0, 0, 1, 0, 0, 0],
        [0, 0, 0, 1, 0, 0],
        [1, 0, 0, 0, 0, 0],
        [0, 1, 0, 0, 0, 0],
        [0, 0, 0, 0, -2, 1],
        [0, 0, 0, 0, 1, -2],
    ]
    print("local: det 16, inertia (2,14,0), e,f,p,q,delta_11,delta_12 span 2U + A2(-1)")


def star_coefficients():
    """第27節の星状細分での豊富な因子と第29節の全係数。"""
    if __package__:
        from .verify_star_windows import ORDER, STARS, point, subdivide, matrix, determinant
    else:
        from verify_star_windows import ORDER, STARS, point, subdivide, matrix, determinant
    fan = {frozenset(point([i], "5") for i in facet) for facet in combinations(ORDER, 4)}
    for dim, steps in STARS.items():
        for indices in combinations(ORDER, dim):
            for step in steps:
                subdivide(fan, indices, step)
    heights = {"5": 102, "41": 100, "32": 99, "23": 99, "14": 100,
               "311": 87, "122": 91, "221": 90, "212": 90, "131": 94, "113": 94,
               "2111": 44, "1211": 53, "1121": 62, "1112": 65}

    def h(p):
        return heights["".join(str(p[i]) for i in ORDER if p[i])]

    walls = {}
    data = []
    for cone in fan:
        rays = sorted(cone)
        rows = matrix(rays)
        det = determinant(rows)
        assert abs(det) == 1

        def dual(i, v):
            return det*determinant(rows[:i]+[v]+rows[i+1:])

        for i, p in enumerate(rays):
            wall = cone-{p}
            if wall not in walls:
                walls[wall] = p
            else:
                q = walls[wall]
                v, = matrix([q])
                # 壁の反対側で支持式を厳密に上回る。
                assert h(q) > sum(dual(j, v)*h(r) for j, r in enumerate(rays))
                walls[wall] = None
        if any(p[0] for p in cone):
            continue
        # p の上だけで局所化。E5 は全ファイバーの主因子関係で消す。
        ys = [dual(i, (1, 11, 121, 1331)) for i in range(4)]
        assert prod(ys) != 0
        e = [sum(y for p, y in zip(rays, ys) if p[i] == 2 and min(p[1:]) == 1)
             for i in range(1, 5)]
        e.append(-sum(e))
        c2 = sum(a*b for a, b in combinations(ys, 2))
        data.append((e, sum(y*h(p) for y, p in zip(ys, rays)), c2, prod(ys)))
    assert len(walls) == 1250 and all(p is None for p in walls.values())
    assert len(data) == 125

    def integrate(f):
        value = sum(Q(f(e, z, c2), volume) for e, z, c2, volume in data)
        assert value.denominator == 1
        return int(value)

    degrees = tuple(integrate(lambda e, z, c2: e[i-1]*e[j-1]*z*z) for i, j in PAIRS)
    assert min(degrees) > 0
    const = [[0]*10 for _ in TEN]
    slope = [[Q(0)]*10 for _ in TEN]
    for i, j in IJ:
        a, b = map(set, (PAIRS[i], PAIRS[j]))
        r, s, t, u = set(range(1, 6))-(a|b), a-b, b-a, a&b

        def value(e, subset):
            return sum(e[k-1] for k in subset)

        def term(e, z, c2):
            x, y, v, w = [value(e, subset) for subset in (r, s, t, u)]
            return z*(x*w+y*v)*(v-y)

        number = integrate(lambda e, z, c2: (value(e, s)*value(e, t))**2)
        assert number % 2 == 0
        const[i][j] = 2 if i == j else 1-number//2

        # 交叉曲面 D∩F 上の O(M) の RR。局所模型の K は自明。
        def todd(e, z, c2):
            x, y, v, w = [value(e, subset) for subset in (r, s, t, u)]

            def rr(d, f, m):
                return d*f*(c2+2*d*d+3*d*f+2*f*f+6*m*(m-d-f))

            return rr(x, w, -y)+rr(y, v, v)

        assert integrate(todd) == 12*const[i][j]
        slope[i][j] = Q(integrate(term), 2)
    assert all(slope[i][j] == -slope[j][i] for i, j in IJ)
    return const, degrees, slope


def old_roots():
    # H=U^9 ⊕ <−1>^35 に移り、末尾の二つの差を負定値部分で取る。
    e, f = BASE[:8:2], BASE[1:8:2]
    negative = []
    for i in range(5):
        p, x, y = 8+i, 13+2*i, 14+2*i
        e.append({p: 1, x: 1})
        f.append({p: 1, y: 1})
        negative.append({p: 1, x: 1, y: 1})
    negative.extend(BASE[23:])
    h = linear([(2, e[8]), (10, f[8])] + [(1, n) for n in negative])
    assert dot(h, h, H) == 5
    assert all((dot(h, b, H)-dot(b, b, H)) % 2 == 0 for b in BASE)
    gamma = [linear((a, negative[k+j]) for k in range(5) for a, j in ((1, 0), (-1, t)))
             for t in (5, 10)]
    dual = [linear([(1, negative[t]), (-1, negative[15])]) for t in (5, 10)]
    assert gram(gamma, H) == [[-10, -5], [-5, -10]]
    assert all(dot(x, y, H) == (i == j) for i, x in enumerate(gamma) for j, y in enumerate(dual))
    b = [linear((R[i][8+j]-R[i][7], dual[j]) for j in range(2)) for i in range(8)]
    roots = []
    for i in range(8):
        coeffs = [R[i][j]-dot(b[i], b[j], H) for j in range(i+1)]
        assert coeffs[i] % 2 == 0
        coeffs[i] //= 2
        roots.append(linear([(1, e[i]), (1, b[i])] + list(zip(coeffs, f))))
    roots.extend(linear([(1, roots[7]), (1, v)]) for v in gamma)
    assert gram(roots, H) == R and invariants(R) == ((3, 4, 3), 0)
    assert all(dot(r, h, H) == 0 for r in roots)
    return roots


def check_discriminant():
    # H(2) の基底の半分を L^∨/L へ。最初の U(2)^4 と五つの
    # 〈2〉は同じ添字へ、残る四十個は四つごとに J_4−I_4 を用いる。
    images = UNIT[32:45]
    for start in range(45, 85, 4):
        block = range(start, start+4)
        images.extend({j: 1 for j in block if j != i} for i in block)
    assert len(H) == len(images) == 53 and len(L) == 85
    assert invariants(gram(UNIT)) == ((20, 65, 0), -2**53)
    assert invariants(gram(BASE, H)) == ((9, 44, 0), 1)
    for i, x in enumerate(images):
        # 二度の添字変換は法二で恒等。全基底対で判別二次形式を照合。
        twice = apply(images, {j-32: a for j, a in x.items()})
        assert {j: a % 2 for j, a in twice.items() if a % 2} == UNIT[32+i]
        for j, y in enumerate(images):
            total = dot(x, y) + 2*dot(BASE[i], BASE[j], H)
            assert total % (8 if i == j else 4) == 0
    return images


def lift_roots(images, roots):
    k = [{j: 1 for j, a in apply(images, r).items() if a % 2} for r in roots]
    assert all(dot(x, x) % 8 == 4 for x in k)
    assert all(dot(x, u) % 2 == 0 for x in k for u in UNIT)
    w = []
    for i in TEN:
        residual = [-2*P0[i][j]-dot(k[i], k[j]) for j in range(i+1)]
        assert all(c % 4 == 0 for c in residual) and residual[i] % 8 == 0
        residual[i] //= 2
        w.append(linear([(1, k[i]), (2, F[i])]
                        + [(c//2, E[j]) for j, c in enumerate(residual)]))
    for i, x in enumerate(w):
        assert gcd(*x.values()) == 1 and gcd(*(dot(x, u) for u in UNIT)) == 2
        assert {j: 1 for j, a in x.items() if a % 2} == k[i]
        assert dot(x, x) == -4
        for j, y in enumerate(w):
            assert dot(x, y) == -2*P0[i][j]
            # 貼り合わせた q_i^±=(π^!r_i ± w_i)/2 の二つの交叉数。
            assert 2*R[i][j]+dot(x, y) == -8*(i == j)
            assert 2*R[i][j]-dot(x, y) == 4*(P0[i][j]-2*(i == j))
    print("discriminant: opposite forms on (Z/2)^53; 10 primitive w of square -4, div 2")
    return k, w


def positive_vectors(degrees):
    # K=U^6 ⊕ U(2)^4 ⊕ 〈−2〉^45。後四本では同じ奇ノルム
    # ベクトル c (半分の形式で −3) を共有し、非対角項も消す。
    c = {40: 1, 41: 1, 42: 1}
    vectors = []
    for i, d in enumerate(degrees):
        u = 20+2*i
        if i < 6:
            vectors.append({u: 1, u+1: d})
        else:
            y = c if d % 2 else {}
            x = {u: 1, u+1: (d-dot(y, y)//2)//2, **y}
            for j in range(6, i):
                x[21+2*j] = -dot(y, vectors[j])//2
            vectors.append(x)
    assert all(dot(vectors[i], vectors[j]) == (2*degrees[i] if i == j else 0)
               for i, j in IJ)
    return [linear((Q(a, 2), x) for a, x in zip(row, vectors)) for row in A]


def logarithm(t, b, k, w, g):
    # D f_j = t_j + Σ_i c_ij e_i、 D z = −Σ_i <t_i,z> e_i (z∈K)。
    c = [[(-b[i][j]-dot(k[i], t[j])+dot(k[j], t[i]))/2 for j in TEN] for i in TEN]
    assert all(c[i][j] == -c[j][i] and (4*c[i][j]).denominator == 1 for i, j in IJ)
    d = [{} for _ in UNIT]
    for j in TEN:
        d[2*j+1] = linear([(1, t[j])] + [(c[i][j], E[i]) for i in TEN])
    for j in range(20, len(L)):
        d[j] = linear((-dot(t[i], UNIT[j]), E[i]) for i in TEN)
    assert all(dot(d[i], y)+dot(x, d[j]) == 0
               for i, x in enumerate(UNIT) for j, y in enumerate(UNIT))
    dd = [apply(d, col) for col in d]
    assert all(not apply(d, col) for col in dd)
    assert rank(d) == 20 and rank(dd) == 10
    assert all(apply(dd, F[j]) == linear((Q(-g[i][j], 2), E[i]) for i in TEN)
               for j in TEN)
    for i, j in IJ:
        assert dot(w[i], apply(d, w[j])) == -2*b[i][j]
        assert dot(w[i], apply(dd, w[j])) == -2*g[i][j]
    return d, dd


def exp(d, dd, n):
    return [linear([(1, x), (n, dx), (Q(n*n, 2), ddx)]) for x, dx, ddx in zip(UNIT, d, dd)]


def stable(action):
    # 各基底 b_i と双対な基底は b_(mate i) / c_i。
    return all(Q(a, c).denominator == 1
               for i, c in L for a in linear([(1, action[i]), (-1, UNIT[i])]).values())


def check_height(degrees, k, w, b=None):
    g = [[sum(x*y*d for x, y, d in zip(row, col, degrees)) for col in A] for row in A]
    assert invariants(g) == ((10, 0, 0), 192**2*prod(degrees))
    assert all(g[i][i] % 2 == 0 for i in TEN)
    # 歪対称な一次係数を選び、整数値多項式の合同条件を保つ。
    if b is None:
        b = [[Q(i-j)+Q(((i > j)-(i < j))*(g[i][j] % 2), 2) for j in TEN] for i in TEN]
    assert all((2*b[i][j]+g[i][j]) % 2 == 0 for i, j in IJ)
    t = positive_vectors(degrees)
    assert all(2*dot(t[i], t[j]) == g[i][j] for i, j in IJ)
    assert all(dot(k[i], t[j]) % 1 == 0 for i, j in IJ)
    d, dd = logarithm(t, b, k, w, g)
    assert all((2*a).denominator == 1 for x in t for a in x.values())
    # exp(4D)−1 が L^∨ を L に送ることを二つの項ごとに確認する。
    for i, c in L:
        assert all(4*a % c == 0 for a in d[i].values())
        assert all(8*a % c == 0 for a in dd[i].values())
    integral_b = all(b[i][j].denominator == 1 for i, j in IJ)
    assert stable(exp(d, dd, 2)) == integral_b
    if not integral_b:
        # (T−1)w_j ∈ 2L なら <w_i,(T−1)w_j> は 4 の倍数。
        assert any((-4*b[i][j]-4*g[i][j]) % 4 != 0 for i, j in IJ)
    step = 2 if integral_b else 4
    action = exp(d, dd, step)
    assert stable(action) and gram(action) == gram(UNIT)
    inverse = exp(d, dd, -step)
    assert [apply(inverse, y) for y in action] == UNIT
    assert [apply(action, y) for y in action] == exp(d, dd, 2*step)
    n1 = [linear([(1, y), (-1, x)]) for x, y in zip(UNIT, action)]
    n2 = [apply(n1, x) for x in n1]
    assert rank(n1) == 20 and rank(n2) == 10 and all(not apply(n1, x) for x in n2)
    chain = w + [apply(n1, x) for x in w] + [apply(n2, x) for x in w]
    assert invariants(gram(chain)) == ((20, 10, 0), (2**10*step**20*192**2*prod(degrees))**3)
    for n in (-7, -3, -1, 0, 1, 2, 3, 4, 7, 12):
        moved = exp(d, dd, n)
        images = [apply(moved, x) for x in w]
        for i, j in IJ:
            p = P0[i][j]+b[i][j]*n+Q(g[i][j]*n*n, 2)
            assert p.denominator == 1 and dot(w[i], images[j]) == -2*p
        if n % step == 0:
            assert stable(moved)
            assert all(all((y % 2) == 0 for y in linear([(1, x), (-1, z)]).values())
                       for x, z in zip(images, w))
    print(f"d={degrees}: exp({step}D) stable; ranks (20,10,0), chain inertia (20,10,0)")


def check_local_at_two():
    """補題29.1 の五係数を並べたまま、法八の初期解と一段の持ち上げを確認する。"""
    count = 0
    for a in product((1, 3, 5, 7, 2, 6), repeat=5):
        odds = [i for i in range(5) if a[i] % 2]
        if len(odds) < 3:
            continue
        pair = next((p for p in combinations(odds, 2) if sum(a[i] for i in p) % 4 == 0), None)
        if pair:
            chosen = list(pair)
        elif len(odds) == 5:
            chosen = odds[:4]
        else:
            chosen = odds[:2]+[next(i for i in range(5) if i not in odds)]
        x = [int(i in chosen) for i in range(5)]

        def value():
            return sum(c*y*y for c, y in zip(a, x))

        assert value() % 4 == 0
        if value() % 8:
            x[next(i for i in odds if i not in chosen)] = 2
        assert value() % 8 == 0
        if value() % 16:
            x[chosen[0]] += 4
        assert value() % 16 == 0 and a[chosen[0]]*x[chosen[0]] % 2
        count += 1
    assert count == 6144
    print(f"2-adic diagonal patterns: {count}")


def check_restriction_cones():
    """次数付き線型写像と転置から二つの cone の階数を独立に計算する。"""
    degrees = range(-6, 7)
    # ある次数 j の X→D の一個のブロック。どちらの側にも零空間を許す。
    blocks = 0
    for j, m, n in product(range(-3, 5), range(3), range(3)):
        for entries in product((0, 1), repeat=m*n):
            f = [{r: entries[r*m+c] for r in range(n)} for c in range(m)]
            ft = [{c: entries[r*m+c] for c in range(m)} for r in range(n)]
            # fib(f): X が j, D が j+1。逆向きの商は cone(f^∨[−3])。
            s = rank(f)
            t = rank(ft)
            fibre = {j: m-s, j+1: n-s}
            quotient = {2-j: n-t, 3-j: m-t}
            for r in degrees:
                assert quotient.get(r, 0) == fibre.get(3-r, 0)
            for h in (0, 2, 3):
                through = 2-h
                test = (j > through or s == m) and (j >= through or s == n)
                assert test == (sum(a for r, a in quotient.items() if r > h) == 0)
            blocks += 1
    print(f"restriction cone duality and cutoffs: {blocks} graded blocks")


if __name__ == "__main__":
    check_local_at_two()
    check_restriction_cones()
    check_local()
    residues, lifts = lift_roots(check_discriminant(), old_roots())
    const, degrees, slope = star_coefficients()
    assert const == P0 and degrees == (2576, 201, 1, 6976, 201, 1, 2576, 1, 201, 1)
    assert slope[0] == [0, -55, -40, 100, -55, -40, 145, -85, 135, 180]
    # H0 の四乗での 12→12 の必要次元。
    assert const[0][0]+8*sum(a*d for a, d in zip(A[0], degrees)) == 79650
    print("star fan: 1250 walls; R inertia (3,4,3); 100 constant and linear terms")
    check_height(degrees, residues, lifts, slope)
    for weights in (tuple(range(1, 20, 2)), tuple(range(2, 21, 2)),
                    tuple(2*i+2+int(max(edge) <= 3) for i, edge in enumerate(PAIRS))):
        check_height(weights, residues, lifts)
