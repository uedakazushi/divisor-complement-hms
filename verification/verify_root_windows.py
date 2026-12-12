"""根線束の局所文字・射の積と、固定した累積和細分での直像の有限検算。

各局所単体の文字を最後の座標が零の代表で調べる。負の頂点の誘導部分複体は
空か、一点まで強く崩壊することを確かめる。全次数の消滅や生成の証明は含まない。
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb


LABELS = range(5)
FACES = [face for r in range(1, 5) for face in combinations(LABELS, r)]


def check_characters(d):
    # 大域の対角指標を最後の成分で割る。各指数は入れ子の部分集合の指示関数の和。
    roots = [(*a, 0) for a in product(range(d), repeat=4)]
    balanced = [(*a, -sum(a) % d) for a in product(range(d), repeat=4)]
    for a in roots:
        levels = [{i for i in LABELS if a[i] >= j} for j in range(1, d)]
        assert all(x >= y for x, y in zip(levels, levels[1:]))
        assert tuple(sum(i in s for s in levels) for i in LABELS) == a
    pairs = [a for a in product(range(2), repeat=5) if sum(a) in (0, 2)]
    selected = [a for a in roots if (a[0]+a[1]+a[2]-a[3]-2*a[4]) % d == 0]
    assert len(selected) == d**3
    missing = {}
    for a in roots:
        missing.setdefault(a[:3], a)
    for a in selected:
        # When the fifth entry is forgotten, divide by the fourth entry.
        missing.pop(tuple((x-a[3]) % d for x in a[:3]), None)
    assert len(missing) == (0 if d % 2 else d**3//2)
    reduced = selected + list(missing.values())
    for face in FACES:
        def character(a):
            return tuple((a[i]-a[face[-1]]) % d for i in face[:-1])

        chars = Counter(map(character, roots))
        assert set(map(character, reduced)) == set(chars)
        assert len(chars) == d**(len(face)-1)
        assert set(chars.values()) == {d**(5-len(face))}
        # 大域で総和を 0 mod d に制限しても、局所的には同じ文字重複度を得る。
        assert Counter(map(character, balanced)) == chars
        if d == 2:
            assert set(map(character, pairs)) == set(chars)
    return sum(d**(len(face)-1) for face in FACES)


def floor_term(d, a, b, j):
    return (j+b-a)//d


def check_products(d):
    # 旧座標 x の一つを固定。局所枠 s^j x^{-f} の積の余分な x の指数を求める。
    f = {(a, b, j): floor_term(d, a, b, j) for a, b, j in product(range(d), repeat=3)}
    for (a, b, j), value in f.items():
        assert -value == (a-b-j+d-1)//d
    table = {}
    for a, b, c, j, k in product(range(d), repeat=5):
        t, h = divmod(j+k, d)
        e = t-f[a, b, j]-f[b, c, k]+f[a, c, h]
        assert divmod((j+b-a) % d+(k+c-b) % d, d) == (e, (h+c-a) % d)
        table[a, b, c, j, k] = h, e
    for a, b, c, z, j, k, l in product(range(d), repeat=7):
        h, x = table[a, b, c, j, k]
        m, y = table[a, c, z, h, l]
        h1, x1 = table[b, c, z, k, l]
        m1, y1 = table[a, b, z, j, h1]
        assert m == m1 == (j+k+l) % d
        assert x+y == x1+y1 == (j+k+l)//d-f[a, b, j]-f[b, c, k]-f[c, z, l]+f[a, z, m]
    return len(table), d**7


def check_double():
    # 定理14.12 の全真部分集合。O(-E_{I\J}) と s O(E_{J\I}) の二成分。
    subsets = [set(s) for r in range(5) for s in combinations(LABELS, r)]
    for a, b in product(subsets, repeat=2):
        for i in LABELS:
            assert floor_term(2, i in a, i in b, 0) == -int(i in a-b)
            assert floor_term(2, i in a, i in b, 1) == int(i in b-a)
    return len(subsets)**2


def alcoves(d, size):
    # 累積和の単位立方体を、座標を増やす順序で分ける。
    r = size-1
    for base in combinations_with_replacement(range(d), r):
        for order in permutations(range(r)):
            q = [0, *base, d]
            cell = []
            for j in (*order, None):
                v = [b-a for a, b in zip(q, q[1:])]
                if min(v) < 0:
                    break
                cell.append(tuple(v))
                if j is not None:
                    q[j+1] += 1
            else:
                yield frozenset(cell)


def height(d, alpha, v, scale=1):
    # v=scale・格子点。八面体の中心 o では v=2o として 2A(o) を返す。
    return min(scale*c+sum(((a-c+d-1)//d)*x for a, x in zip(alpha, v))
               for c in range(d))


def check_heights(d, r, vertices):
    # 代表の取り方による差と、全ての部分集合の cap との一致を全頂点で調べる。
    values = {}
    for alpha in product(range(d), repeat=r):
        table = {v: height(d, alpha, v) for v in vertices}
        for i in range(r):
            assert table[tuple(d*(i == j) for j in range(r))] == alpha[i]
        k = alpha[-1]
        if k:
            rep = tuple((a-k) % d for a in alpha)
            for v in vertices:
                assert table[v] == height(d, rep, v)+k-sum(x for x, a in zip(v, alpha) if a < k)
        else:
            values[alpha] = table
        if len(set(alpha)-{0}) <= 1:
            for v in vertices:
                assert table[v] == min(max(alpha), sum(x for a, x in zip(alpha, v) if a))
    return values


def check_octahedra(d, tables):
    # b + Δ(2,4) の三対角。2A(o) - A(p) - A(q) を有理数の丸めなしで計算。
    counts = Counter()
    for b in product(range(d-1), repeat=4):
        if sum(b) != d-2:
            continue
        center = tuple(2*x+1 for x in b)
        diagonals = []
        for j in range(1, 4):
            p = tuple(x+int(i in (0, j)) for i, x in enumerate(b))
            q = tuple(y-x for x, y in zip(p, center))
            diagonals.append((p, q))
        for alpha, table in tables.items():
            h = height(d, alpha, center, 2)
            gaps = tuple(h-table[p]-table[q] for p, q in diagonals)
            assert set(gaps) <= {0, 1} and sum(gaps) <= 1
            counts[sum(gaps)] += 1
    assert sum(counts.values()) == d**3*comb(d+1, 3)
    return sum(counts.values()), counts[1]


def bits(mask):
    while mask:
        i = mask & -mask
        yield i
        mask ^= i


def check_flag(d, r, names):
    # 頂点はビット一個で表す。全クリークを列挙して細分が旗複体であることを検査。
    cells = {sum(names[v] for v in cell) for cell in alcoves(d, r)}
    assert len(cells) == d**(r-1)
    adj = {i: 0 for i in names.values()}
    for cell in cells:
        assert cell.bit_count() == r
        for i in bits(cell):
            adj[i] |= cell

    def check_clique(clique, rest):
        assert clique.bit_count() <= r and any(c & clique == clique for c in cells)
        for i in bits(rest):
            rest ^= i
            check_clique(clique | i, rest & adj[i])

    check_clique(0, sum(names.values()))
    return adj


def collapse(masks, adj):
    # 閉近傍 N[i] ⊂ N[j] なら i のリンクは j を頂点とする錐。i を削除できる。
    # 頂点数は真に減るので、既に検証した誘導部分複体に着いたら止める。
    seen = set()
    for mask in masks:
        while mask.bit_count() > 1 and mask not in seen:
            seen.add(mask)
            for i in bits(mask):
                near = adj[i] & mask
                for j in bits(near ^ i):
                    if near & adj[j] == near:
                        mask ^= i
                        break
                else:
                    continue
                break
            else:
                raise AssertionError(("no dominated vertex", mask))


def check_negative(d, r, vertices, tables):
    # 各頂点に 6 ビットを割当て、32+F の上位ビットを同時に取り出す。
    # a=0,...,d-1 と m_i=-1,0,1 では |F| <= 3d-2 < 32 で桁間の繰り上がりなし。
    assert 3*d-2 < 32
    names = {v: 1 << (6*i+5) for i, v in enumerate(vertices)}
    adj = check_flag(d, r, names)
    all_bits = sum(names.values())
    corners = sum(names[v] for v in vertices if d in v)

    def pack(f):
        return sum((names[v] >> 5)*f(v) for v in vertices)

    constants = [all_bits+(all_bits >> 5)*a for a in range(d)]
    linear = {m: pack(lambda v: sum(x*y for x, y in zip(v, m)))
              for m in product((-1, 0, 1), repeat=r)}
    roots = {alpha: pack(table.get) for alpha, table in tables.items()}
    # F が全頂点で非負となる最小の m を旧頂点の切り上げから計算。
    diffs = set()
    for alpha, beta in product(roots, repeat=2):
        diff = roots[beta]-roots[alpha]
        diffs.add(diff)
        for a, offset in enumerate(constants):
            m = tuple(-floor_term(d, x, y, a) for x, y in zip(alpha, beta))
            assert (offset+linear[m]+diff) & all_bits == all_bits
    shifts = [l+c for l in linear.values() for c in constants]
    masks = {all_bits ^ ((s+diff) & all_bits) for s in shifts for diff in diffs}
    assert 0 in masks and all_bits in masks
    assert all(mask & corners for mask in masks if mask)
    collapse(masks, adj)
    return len(roots)**2 * len(shifts), len(masks)


def check_subdivisions(d):
    cases = masks = 0
    for r in range(1, 5):
        vertices = [v for v in product(range(d+1), repeat=r) if sum(v) == d]
        assert len(vertices) == comb(d+r-1, r-1)
        tables = check_heights(d, r, vertices)
        n, k = check_negative(d, r, vertices, tables)
        cases += n
        masks += k
        if r == 4:
            octs, bent = check_octahedra(d, tables)
    print(f"d={d}: {octs} character-octahedron pairs ({bent} with one gap), "
          f"{cases} signs, {masks} distinct induced complexes incl. empty per face size")


if __name__ == "__main__":
    for degree in range(2, 7):
        chars = check_characters(degree)
        products, triples = check_products(degree)
        print(f"d={degree}: {chars} local characters, {products} products, {triples} triples")
    print(f"d=2: {check_double()} subset pairs agree with Theorem 14.12")
    for degree in range(2, 6):
        check_subdivisions(degree)
