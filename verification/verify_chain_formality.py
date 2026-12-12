"""§14 の往復する道の代数と、二重基底変更の有限検算。

u_h の単項式は指数ベクトルで扱う。全 u_h=q では成分和が q の指数。
有限長での解像と指標の検算であり、全次数の形式性や幾何的生成の証明は含まない。
"""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def path_weights(d):
    @cache
    def weight(i, j):
        # p_ij の重み。m_ij = p_ji^∨ の重みは -weight(j,i)。
        return tuple(int(j < h <= i) for h in range(1, d+1))

    @cache
    def exponent(i, j, k):
        # i → j → k で二度通った辺を一回ずつ数える。
        a = tuple(int(min(i, j) < h <= max(i, j) and min(j, k) < h <= max(j, k))
                  for h in range(1, d+1))
        assert add(weight(i, j), weight(j, k)) == add(a, weight(i, k))
        assert 2*sum(a) == abs(i-j)+abs(j-k)-abs(i-k)
        return a

    return weight, exponent


def check_dual(d, weight, exp):
    v = range(d+1)
    zero = (0,)*d

    def inclusion(i, j, t):
        return weight(i, j) if t == 0 else weight(j, i)

    for i, j in product(v, repeat=2):
        # t=0,d の各項は m_it ⊗ p_tj。評価行の t 成分は exp(t,j,i)。
        row = [exp(t, j, i) for t in (0, d)]
        column = [inclusion(i, j, t) for t in (0, d)]  # 第 2 成分だけ符号が負
        assert row == column[::-1] and zero in row
        assert add(row[0], column[0]) == add(row[1], column[1])
        for t in (0, d):
            middle = add(neg(weight(t, i)), weight(t, j))
            assert add(inclusion(i, j, t), middle) == weight(i, j)
            assert add(exp(t, j, i), neg(weight(j, i))) == middle
            # M e_t ≃ P e_(d-t)。重みの差は全座標で一定、T 上は零。
            assert exp(t, i, j) == exp(i, j, d-t)
            assert len(set(add(weight(t, i), weight(i, d-t)))) == 1
    for a, i, j, b in product(v, repeat=4):
        # 左から p_ai、右から p_jb を掛ける。M では逆順の道で評価。
        base = add(exp(a, i, j), exp(a, j, b))
        assert base == add(exp(i, j, b), exp(a, i, b))
        dual = add(exp(j, b, a), exp(j, a, i))
        for t in (0, d):
            middle = add(exp(t, a, i), exp(t, j, b))
            assert add(inclusion(i, j, t), middle) == add(base, inclusion(a, b, t))
            assert add(exp(t, j, i), dual) == add(middle, exp(t, b, a))
    return len(v)**4


def unit_rank(matrix):
    """列ベクトルの整数消去。使うピボットは ±1 のみ。"""
    pivot = {}
    for col in matrix:
        x = list(col)
        for i in range(len(x)):
            if x[i] == 0:
                continue
            if i not in pivot:
                assert abs(x[i]) == 1
                pivot[i] = [x[i]*a for a in x]
                break
            x = [a-x[i]*b for a, b in zip(x, pivot[i])]
    return len(pivot)


def check_diagonal(d, exp, bound):
    """両端を固定した対角の交互道解像。∂² と法 (u_1,...,u_d) の完全性。"""
    v = range(d+1)
    count = 0
    for i, j in product(v, repeat=2):
        # 各列を (出力番号, 符号, 単項式の指数) の列で持つ。次数零は増大。
        last = [[(0, 1, exp(i, x, j))] for x in v]
        rank = unit_rank([[int(not any(e))] for [(_, _, e)] in last])
        assert rank == 1
        for n in range(1, bound+1):
            columns = []
            reduced = []
            for h, side in product(range(d), range(2)):
                x, y = h+side, h+1-side
                z, t = (x, y) if n % 2 else (y, x)
                left, right = (y, x) if n == 1 else (2*h+1-side, 2*h+side)
                terms = [(left, 1, exp(i, x, y)), (right, (-1)**n, exp(z, t, j))]
                columns.append(terms)
                square = Counter()
                col = [0]*len(last)
                for k, sign, e in terms:
                    if not any(e):
                        col[k] += sign
                    for l, s, f in last[k]:
                        square[l, add(e, f)] += sign*s
                assert not any(square.values())
                reduced.append(col)
            new_rank = unit_rank(reduced)
            assert new_rank+rank == len(last)
            rank, last = new_rank, columns
            count += 1
    return count


def check_trace(d, weight, exp, bound):
    """trace の基底は交互の道の始点で番号付け。奇数の q を外した列も検査。"""
    last = None
    count = 0
    for n in range(1, bound+1):
        cols = []
        for h, side in product(range(d), range(2)):
            x, y = h+side, h+1-side
            alternating = [x if j % 2 == 0 else y for j in range(n+1)]
            loop = [alternating[-1]]+alternating
            w = tuple(sum(a) for a in zip(*(weight(i, j) for i, j in zip(loop, loop[1:]))))
            assert w == tuple(((n+1)//2)*int(i == h) for i in range(d))
            assert len(set(w)) > 1  # X*(T)=Z^d/Z·1 で非自明
            # 係数との二つの積。内部の往復は頂点環に入るので正規化で消える。
            assert all(a == c for a, c in zip(alternating, alternating[2:]))
            first, cyclic = exp(*loop[:3]), exp(*loop[-2:], loop[1])
            assert first == cyclic == tuple((n % 2)*int(i == h) for i in range(d))
            # q→χ(q) で各道に (χ/q)^weight を掛けたときの両辺の指数。
            assert sum(w) == n//2+sum(first)
            col = [0]*(d+1 if n == 1 else 2*d)
            col[y if n == 1 else 2*h+1-side] = 1
            col[x if n == 1 else 2*h+side] = (-1)**n
            cols.append(col)
            count += 1
        assert unit_rank(cols) == d
        if last is not None:
            assert all(not any(sum(a*b for a, b in zip(row, col)) for col in cols)
                       for row in zip(*last))
        # 奇数の双対微分では q 倍を外すと全ての差が像に入る。
        # n=1 は共通の頂点群上の階段関数、n>1 は辺ごとの第一基底を使う。
        for h in range(d):
            primitive = [int(j <= h if n == 1 else j == 2*h) for j in range(len(cols[0]))]
            image = [sum(a*b for a, b in zip(primitive, col)) for col in cols]
            assert image == [(-1)**n*int(j == 2*h)+int(j == 2*h+1) for j in range(2*d)]
        last = cols
    return count


def check_mixed():
    """全ての重み対で混合射の二つの基底、H_1 と H_d での指数を検査。"""
    total = 0
    for d in range(2, 33):
        for i in range(1, d):
            for right in (True, False):
                weights = (0, -1 if right else 1)
                shifts = {w: (-i*w, (d-i)*(1+w)) if right else
                          (i*(1-w), (d-i)*w) for w in weights}
                for x, y in product(weights, repeat=2):
                    indices = [a+h for h, n in zip(shifts[x], (d-i, i)) for a in range(n)]
                    assert sorted(indices) == list(range(d))
                    for c in range(9):
                        b = c+x-y
                        if b < 0:
                            continue
                        p = i*b+(d-i)*c
                        assert p+shifts[x][0]-shifts[y][0] == d*c
                        assert p+shifts[x][1]-shifts[y][1] == d*b
                        total += 1
            # トーリック直像。旧頂点での二つの不等式の許す指数を比較。
            for a in range(d):
                for m, inside in product(range(-3, 4), (0, 1)):
                    h = d*m+a
                    assert (h+min(d*inside, i) >= 0) == (m >= -inside*(a >= d-i))
                    assert (h-min(d*inside, i) >= 0) == (m >= inside*(a < i))
                    if a < d-i:
                        assert not (h+d*inside < 0 <= h+i)
                    else:
                        assert not (h+i < 0 <= h+d*inside)
    print(f"d=2..32: {total} mixed arrow weight comparisons, toric bounds OK")


def check_binary_caps():
    # d=2。中点 B_ij の類を旧頂点の類で割る。r=4 のときだけ階数二が残る。
    for r in range(1, 5):
        pairs = tuple(combinations(range(r), 2))
        rows = [(1,)*len(pairs)]+[tuple(int(i in p) for p in pairs) for i in range(r)]
        assert len(pairs)-unit_rank(rows) == (2 if r == 4 else 0)
    classes = ((1, 0), (-1, -1), (0, 1), (0, 1), (-1, -1), (1, 0))
    assert all(sum(a*b for a, b in zip(row, axis)) == 0
               for row in rows for axis in zip(*classes))
    # 旧四面体の全順序は大域順序から誘導する。累積和が一ずつ増える小四面体。
    tetra = []
    for base, order in product(product(range(2), repeat=3), permutations(range(3))):
        q = [0, *base, 2]
        cell = []
        for i in (*order, None):
            v = tuple(b-a for a, b in zip(q, q[1:]))
            if min(v) < 0:
                break
            cell.append(v)
            if i is not None:
                q[1+i] += 1
        else:
            tetra.append(cell)
    assert len(tetra) == 8
    # 相補な対の中で同じ小四面体に属するのは 13,24 のみ。
    midpoints = [tuple(int(i in p) for i in range(4)) for p in pairs]
    assert [sum(midpoints[i] in cell and midpoints[5-i] in cell for cell in tetra)
            for i in range(3)] == [0, 4, 0]
    caps = jumps = 0
    for old in combinations(range(5), 4):
        local = set()
        for mask in range(1, 31):
            subset = [i for i in range(5) if mask >> i & 1]
            interval = len(subset) == subset[-1]-subset[0]+1
            indices = [j for j, i in enumerate(old) if i in subset]
            values = [int(bool(set(indices).intersection(p))) for p in pairs]
            degree = tuple(sum(a*b for a, b in zip(values, axis)) for axis in zip(*classes))
            crossing = False
            for cell in tetra:
                sums = [sum(v[i] for i in indices) for v in cell]
                crossing |= max(sums)-min(sums) == 2
            assert crossing == (degree == (1, 1))
            assert not interval or (0 in degree and not crossing)
            if len(subset) == 2:
                local.add(degree)
            caps += 1
            jumps += crossing
        assert local == {(0, 0), (-1, 0), (0, -1), (1, 1)}
        # 互いに素な対の Koszul 完全列で、一軸方向の隣接二点から次の点を得る。
        box = set(product(range(-5, 6), repeat=2))
        while True:
            new = {add(p, step) for p in local for step in ((1, 0), (0, 1), (-1, 0), (0, -1))
                   if add(p, neg(step)) in local}
            if not (new & box)-local:
                break
            local.update(new & box)
        assert local == box
    # 全ての旧負頂点集合と、符号未定の横断中点の全選択。
    # 空でない負部分複体の増大鎖を整数の単元ピボットだけで検査。
    vertices = [tuple(2*int(j == i) for j in range(4)) for i in range(4)]
    cases = 0
    for mask in range(1, 16):
        n = {j for j in range(4) if mask >> j & 1}
        fixed = {vertices[i] for i in n}
        fixed.update(v for v, pair in zip(midpoints, pairs) if set(pair) <= n)
        mixed = [v for v, pair in zip(midpoints, pairs) if len(set(pair) & n) == 1]
        for choices in product((0, 1), repeat=len(mixed)):
            negative = fixed | {v for v, keep in zip(mixed, choices) if keep}
            row, old_rank = [()], 0
            for size in range(1, 6):
                faces = {f for cell in tetra for f in
                         combinations(sorted(set(cell) & negative), size)}
                matrix = []
                for f in faces:
                    column = [0]*len(row)
                    for i in range(size):
                        column[row.index(f[:i]+f[i+1:])] = (-1)**i
                    matrix.append(column)
                new_rank = unit_rank(matrix)
                assert new_rank+old_rank == len(row)
                row, old_rank = list(faces), new_rank
            cases += 1
    # 直像を定める局所不等式を全ての端点の組で照合。
    signs = 0
    for mask_i, mask_j in product(range(4), repeat=2):
        I = {j for j in (0, 1) if mask_i >> j & 1}
        J = {j for j in (0, 1) if mask_j >> j & 1}
        for a, x, y in product((0, 1), range(-3, 4), range(-3, 4)):
            ends = [2*z+a+int(j in J)-int(j in I) < 0 for j, z in enumerate((x, y))]
            mid = x+y+a+bool(J)-bool(I) < 0
            assert ends[0] != ends[1] or mid == ends[0]
            for j, z in enumerate((x, y)):
                threshold = int(j in I-J) if a == 0 else -int(j in J-I)
                assert ends[j] == (z < threshold)
            signs += 1
    print(f"negative subcomplexes: {cases} integral tests, {signs} sign tests")
    assert jumps == 20
    print(f"d=2 cap lattice: {caps} restrictions, {jumps} crossings, none for intervals, "
          "all 121 classes in [-5,5]^2 on each tetrahedron")


if __name__ == "__main__":
    for degree in range(2, 9):
        w, exponent = path_weights(degree)
        actions = check_dual(degree, w, exponent)
        squares = check_diagonal(degree, exponent, 12)
        loops = check_trace(degree, w, exponent, 12)
        print(f"d={degree}: {actions} bimodule tests, {squares} diagonal blocks, "
              f"{loops} weighted trace loops through length 12")
    check_binary_caps()
    check_mixed()
