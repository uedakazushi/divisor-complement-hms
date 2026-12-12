"""五次鏡の t=s^d に伴う d∂Δ⁴ の alcove 細分。標準ライブラリの整数演算のみ。

全体 dΔ⁴ の凸な持ち上げを各面へ制限し、リンクと μ_d の局所指標を検算する。
双対複体とトロイダル座標の有限例であり、圏同値・生成を検証するものではない。
"""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, gcd


LABELS = tuple(range(5))


def vertex(d, support, prefix):
    """面の固定順序で q_j=x_0+...+x_j とおき、全体の五座標に戻す。"""
    x = [0]*5
    for i, left, right in zip(support, (0, *prefix), (*prefix, d)):
        x[i] = right-left
    return tuple(x)


def height(x):
    return sum(sum(x[i:j])**2 for i in range(5) for j in range(i+1, 6))


def alcoves(d, support):
    # 各単位立方体で累積和の座標を一つずつ増やす。単調性で領域を切る。
    dim = len(support)-1
    for base in combinations_with_replacement(range(d), dim):
        for order in permutations(range(dim)):
            q = list(base)
            cell = [vertex(d, support, q)]
            for j in order:
                q[j] += 1
                if j+1 < dim and q[j] > q[j+1]:
                    break
                cell.append(vertex(d, support, q))
            else:
                yield tuple(cell), base, order


def determinant(rows):
    if not rows:
        return 1
    return sum((-1)**i*a*determinant(tuple(x[:i]+x[i+1:] for x in rows[1:]))
               for i, a in enumerate(rows[0]) if a)


def weights(d, support, cell, base, order):
    """列行列 B=(x^(0),...,x^(r-1)) に対し B w=d e_last, Σw=1 とする。"""
    # 一次差分が和零格子の基底なら、この連立式は法 d でも解が一意。
    rows = tuple(tuple(v[i] for v in cell) for i in support)
    delta = tuple(tuple(t-x[0] for t in x[1:]) for x in rows[:-1])
    assert abs(determinant(delta)) == 1 and abs(determinant(rows)) == d
    # j 番目の累積和が一段増えるとき、以後の重みの和は -base[j]。
    tails = (1, *(-base[j] for j in order), 0)
    w = tuple(a-b for a, b in zip(tails, tails[1:]))
    assert sum(w) == 1
    assert [sum(a*b for a, b in zip(x, w)) for x in rows] == [0]*(len(rows)-1)+[d]
    return tuple(a % d for a in w)


def check_lower_hull(d, heights, cell, base, order):
    # 全格子点で、各胞の補間一次式が H 以下、等号はその五頂点のみ。
    slope = [0]*4
    for i, j in enumerate(order):
        slope[j] = heights[cell[i+1]]-heights[cell[i]]
    const = heights[cell[0]]-sum(a*b for a, b in zip(slope, base))
    # Σx_i=d を使い、補間一次式を d 倍して斉次化。
    linear = [const+d*sum(slope[i:]) for i in range(5)]
    for v, value in heights.items():
        slack = d*value - sum(a*b for a, b in zip(v, linear))
        assert slack >= 0 and (slack == 0) == (v in cell)


def check_characters(d, cell, w, chart):
    # 面 tau の開トーラス上では tau 外の座標は非零。
    # 安定化群の位数と、残る法方向の指標を異なる chart で比較する。
    for size in range(1, len(cell)+1):
        for indices in combinations(range(len(cell)), size):
            order = gcd(d, *(a for i, a in enumerate(w) if i not in indices))
            data = tuple(sorted((cell[i], w[i] % order) for i in indices))
            face = tuple(v for v, _ in data)
            assert chart.setdefault(face, (order, data)) == (order, data)
            if size == 1:
                assert order == gcd(*face[0])


def connected(edges):
    adjacent = defaultdict(set)
    for a, b in edges:
        adjacent[a].add(b)
        adjacent[b].add(a)
    seen = set()
    todo = [next(iter(adjacent))]
    while todo:
        v = todo.pop()
        if v not in seen:
            seen.add(v)
            todo.extend(adjacent[v]-seen)
    assert seen == set(adjacent)
    return adjacent


def check_boundary(d, tetrahedra):
    # 三角形・辺・頂点のリンクの極大単体を集める。
    links = [defaultdict(set) for _ in range(3)]
    for t in tetrahedra:
        for i, row in enumerate(links):
            for face in combinations(t, i+1):
                row[face].add(tuple(v for v in t if v not in face))
    vertices, edges, triangles = links
    f = tuple(map(len, (*links, tetrahedra)))
    v = comb(d+4, 4)-comb(d-1, 4)
    assert f == (v, v+5*d**3, 10*d**3, 5*d**3)
    assert len(connected(edges)) == v
    assert all(len(link) == 2 for link in triangles.values())  # S^0
    for link in edges.values():
        graph = connected(link)
        assert len(graph) >= 3 and all(len(a) == 2 for a in graph.values())  # S^1
    for link in vertices.values():
        sides = Counter(e for triangle in link for e in combinations(triangle, 2))
        assert set(sides.values()) == {2}
        # 各頂点リンク内の点のリンクは上で確認した円。連結閉曲面で χ=2。
        assert len(connected(sides))-len(sides)+len(link) == 2
    return f


def check_chains(d, tetrahedra):
    # 第一座標の切り口、および横断 A_{d-1} での制限次数。
    for cell in tetrahedra:
        x = [v[0] for v in cell]
        assert max(x)-min(x) <= 1
    for i in range(d+1):
        for k in range(1, d):
            assert min(k+1, i)-2*min(k, i)+min(k-1, i) == -(i == k)

    def valuation(i, j):
        return max(i-j, 0)

    def exponent(i, j, k):
        return valuation(i, j)+valuation(j, k)-valuation(i, k)

    def pairing(i, j):
        return exponent(i, j-1, j)-exponent(j-1, j, i)

    for i, j in product(range(1, d+1), repeat=2):
        assert pairing(i, j)-pairing(i-1, j) == 2*(i == j)
    for i, j, k, r in product(range(d+1), repeat=4):
        assert 2*exponent(i, j, k) == abs(i-j)+abs(j-k)-abs(i-k)
        assert (exponent(i, j, k)+exponent(i, k, r) ==
                exponent(j, k, r)+exponent(i, j, r))


def check_hkr(d, v):
    # (次数, 引き戻しの指標 mod d) を基底とし、1-z^2 ρ^{-1} を掛けて比較。
    euler = 200+50*d+5*d**3
    b = euler-100-2*v
    ordinary = [(1, 0, 0, 1), (0, v+100, 0, 0), (0, 0, b, 0), (0, 0, 0, v)]
    residue = [(0, 0, 0, 0), (v-1, 0, 1, 0), (v-1, b-101, 0, 0),
               (0, b-101, v-1, 0), (1, 0, v-1, 0)]
    assert min(min(row) for row in residue) >= 0
    hkr, symp = Counter(), Counter()

    def add(poly, m, count, series=False):
        if series:
            poly[m, -1 % d] += count
        else:
            poly[m, 0] += count
            poly[m+2, -1 % d] -= count

    for series, table in enumerate((ordinary, residue)):
        for j, row in enumerate(table):
            for i, count in enumerate(row):
                add(hkr, j+3-i, count, series)
    # 弱 Lefschetz と Gysin の式から独立に計算した U と S の Betti 数。
    surface = 5*d*(10+d**2)-2
    add(symp, 0, 1)
    add(symp, 3, 204+surface-1)
    for i, count in enumerate((1, 0, surface-1, surface-1, 0, 1)):
        add(symp, i+2, count, True)
    assert all(hkr[key] == symp[key] for key in hkr.keys() | symp.keys())
    dims = Counter()
    for (m, _), count in hkr.items():
        for degree in range(m, 13, 2):
            dims[degree] += count
    assert [dims[m] for m in range(13)] == [
        1, 0, 1, euler+1, surface, surface-1, *([surface]*7)]
    print(f"d={d}: chain products, degrees, pairings OK, "
          f"HH=SH equivariant numerators OK, e={euler}, h4={surface}")


def check(d):
    points = (vertex(d, LABELS, q) for q in combinations_with_replacement(range(d+1), 4))
    heights = {v: height(v) for v in points}
    assert len(heights) == comb(d+4, 4)
    registry = {}
    charts = {}
    for size in range(1, 6):
        for support in combinations(LABELS, size):
            cells = set()
            residues = set()
            walls = Counter()
            for cell, base, order in alcoves(d, support):
                key = tuple(sorted(cell))
                assert key not in cells and all(v in heights for v in cell)
                cells.add(key)
                w = weights(d, support, cell, base, order)
                assert (sum(w)-1) % d == 0
                assert all(sum(v[i]*a for v, a in zip(cell, w)) % d == 0 for i in LABELS)
                residues.add(w)
                check_characters(d, cell, w, charts)
                if size == 5:
                    check_lower_hull(d, heights, cell, base, order)
                if size > 1:
                    walls.update(combinations(key, size-1))
            # 累積和が増える順に並べると、総和が 1 の全剰余列が一度ずつ現れる。
            assert len(residues) == len(cells) == d**(size-1)
            registry[support] = cells
            if size > 1:
                # 元の各面で独立に構成した細分と厳密に一致し、内部面は二枚で共有。
                boundary = set().union(*(registry[s] for s in combinations(support, size-1)))
                assert {t for t, c in walls.items() if c == 1} == boundary
                assert set(walls.values()) <= {1, 2}
    tetrahedra = set().union(*(registry[s] for s in combinations(LABELS, 4)))
    f = check_boundary(d, tetrahedra)
    check_chains(d, tetrahedra)
    check_hkr(d, f[0])
    orders = Counter(charts[t][0] for t in tetrahedra)
    assert orders == {d: 5*d**3}
    components = Counter(charts[(v,)][0] for v in heights if 0 in v)
    print(f"d={d}: f={f}, S^2/S^1/S^0 links OK, "
          f"{len(heights)*d**4} lower hull tests, "
          f"{sum(map(len, registry.values()))} unimodular charts with residue tests, "
          f"component stabilizers={dict(sorted(components.items()))}")


if __name__ == "__main__":
    for degree in range(1, 7):
        check(degree)
