"""第26節の点の反射。指標の三桁は χ₁,χ₂,χ₃ の係数を表す。"""
from collections import Counter
from itertools import product


if not __debug__:
    raise RuntimeError("検算時には -O を外してください。")


ORDER = """
000 001 010 011 044 100 101 110 404 440 444
022 122 411 033 034 043 141 202 212 114 220
221 303 304 403 330 340 430 023 032 123 132
133 412 421 422 222 223 232 233 300 301 134
143 423 030 130 103 142 124
""".split()
LEAVES = ("100", "010", "001", "444")
POINTS = ["".join(p) for p in product("01234", repeat=3)]


def euler_table():
    # 全空間の点の Koszul 解像から、指標差ごとの交代和を取る。
    values = Counter()
    for subset in product(range(2), repeat=4):
        weight = tuple((a-subset[3]) % 5 for a in subset[:3])
        values[weight] += (-1)**sum(subset)
    coords = {p: tuple(map(int, p)) for p in POINTS}
    return {(p, q): values[tuple((b-a) % 5 for a, b in zip(coords[p], coords[q]))]
            for p, q in product(POINTS, repeat=2)}


GRAM = euler_table()


def determinant(matrix):
    """行交換を許す Bareiss 消去。割り算ごとに整除性を確認する。"""
    a = [row[:] for row in matrix]
    n = len(a)
    sign = previous = 1
    for i in range(n-1):
        j = next(j for j in range(i, n) if a[j][i])
        if i != j:
            a[i], a[j] = a[j], a[i]
            sign *= -1
        pivot = a[i][i]
        for j in range(i+1, n):
            for k in range(i+1, n):
                a[j][k], rest = divmod(pivot*a[j][k]-a[j][i]*a[i][k], previous)
                assert rest == 0
            a[j][i] = 0
        previous = pivot
    return sign*a[-1][-1]


def add(z, a, k=1):
    out = z.copy()
    for i, v in a.items():
        out[i] = out.get(i, 0)+k*v
        if not out[i]:
            del out[i]
    return out


def pair(z, a):
    return sum(v*w*GRAM[i, j] for i, v in z.items() for j, w in a.items())


def act(word, z):
    # 語は作用させる順に並べる。
    for p in word:
        z = add(z, {p: 1}, -sum(c*GRAM[i, p] for i, c in z.items()))
    return z


def eichler(e, a, z):
    h = pair(e, z)
    assert pair(a, a) % 2 == 0
    return add(add(z, a, h), e, -pair(a, z)-h*(pair(a, a)//2))


def check_basis(e):
    basis = ORDER+["400"]
    assert len(set(basis)) == len(basis) == 52 and set(basis) <= set(POINTS)
    assert all(GRAM[p, p] == 2 for p in POINTS)
    assert all(GRAM[p, q] == GRAM[q, p] for p, q in GRAM)
    assert Counter(pair(e, {p: 1}) for p in POINTS) == {0: 93, 1: 16, -1: 16}
    assert pair(e, {"400": 1}) == 1 and pair(e, e) == 0
    assert determinant([[GRAM[p, q] for q in basis] for p in basis]) == 5

    # w_p(r₀)=e−r_p。隣接する q から延長し、必要な場合だけ符号を直す。
    words = {}
    for p in ORDER:
        assert pair(e, {p: 1}) == 0
        if p == "000":
            word = LEAVES
        else:
            q = next(q for q in words if abs(GRAM[p, q]) == 1)
            word = words[q]+(p, q)
            if GRAM[p, q] == 1:
                word += (p,)
        assert act(word, e) == e
        assert act(word, {"000": 1}) == add(e, {p: 1}, -1)
        words[p] = word
        # s_{e−r_p} s_{r_p} = w_p s_{r₀} w_p^{-1} s_{r_p} を全基底で照合。
        translation = (p,)+word[::-1]+("000",)+word
        for z in basis:
            assert act(translation, {z: 1}) == eichler(e, {p: 1}, {z: 1})
    print(f"Gram determinant 5, {len(words)} ordered roots, "
          f"{len(words)*len(basis)} reflection identities")


def check_planes(e):
    f = add({"400": 1}, e, -1)
    # x=2r₀+r₂−r₁₃−r₁₄−r₃₄、y=r₁₂−x。
    x = {"000": 2, "010": 1, "101": -1, "044": -1, "440": -1}
    y = add({"110": 1}, x, -1)
    assert x.keys() <= set(ORDER) and y.keys() <= set(ORDER)
    planes = (e, f, x, y)
    assert [[pair(a, b) for b in planes] for a in planes] == [
        [0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]]
    for m in range(1, 101):
        a = add(x, y, -m)
        assert pair(a, a) == -2*m
        assert eichler(e, a, f) == add(add(f, a), e, m)
    print("two orthogonal hyperbolic planes, norms -2m for m=1,...,100")


def check_point_products():
    # 補題26.7の外積基底について、指標と補集合による完全対を確認する。
    def step(p, directions):
        return "".join(str((int(b)-sum(int(LEAVES[j][i]) for j in directions)) % 5)
                       for i, b in enumerate(p))

    subsets = [tuple(i for i, a in enumerate(mask) if a) for mask in product(range(2), repeat=4)]
    top_pairs = square_cases = 0
    for p in POINTS:
        targets = [step(p, a) for a in subsets]
        assert len(set(targets)) == 15 and targets.count(p) == 2
        assert all(step(p, ij) != p for ij in product(range(4), repeat=2))
        for a, q in zip(subsets, targets):
            b = tuple(i for i in range(4) if i not in a)
            assert step(q, b) == p and len(a) % 2 == len(b) % 2
            assert [c for c in subsets if not set(a).intersection(c)
                    and len(a)+len(c) == 4] == [b]
            top_pairs += 1
        # 命題26.9に必要な三対象の全空間での次数だけを調べる。
        for i, j in product(range(4), repeat=2):
            if i == j:
                continue
            q, r = step(p, (i,)), step(p, (j,))
            assert [len(a) for a in subsets if step(p, a) == q] == [1]
            assert [len(a) for a in subsets if step(r, a) == p] == [3]
            assert all(step(r, a) != q for a in subsets)
            square_cases += 1
    assert top_pairs == 2000 and square_cases == 1500
    print(f"complement pairs {top_pairs}, degree tests for two turns {square_cases}")


if __name__ == "__main__":
    delta = {"000": 2, **{p: 1 for p in LEAVES}}
    check_basis(delta)
    check_planes(delta)
    check_point_products()
