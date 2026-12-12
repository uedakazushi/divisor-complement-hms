"""第27節の星状細分と壁の重みを整数で検算する（v0.39）。

射影性は星状細分の合成から従う。論文IIの高さはここでは使わず、
最後に極大錐の集合を同梱の証明書と比較する。
"""
import json
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path


if not __debug__:
    raise RuntimeError("検算時には -O を外してください。")


ORDER = (1, 2, 3, 4, 0)
# 新点、細分する錐の生成元（局所順）、正の原始係数、旧安定化群の不変因子。
STARS = {
    4: (
        ("2111", "5000 0500 0050 0005", (2, 1, 1, 1), (5, 5, 5)),
        ("1211", "2111 0500 0050 0005", (5, 3, 1, 1), (5, 10)),
        ("1121", "2111 1211 0050 0005", (5, 5, 4, 1), (15,)),
        ("1112", "2111 1211 1121 0005", (1, 1, 1, 1), (4,)),
    ),
    3: (
        ("311", "500 050 005", (3, 1, 1), (5, 5)),
        ("122", "311 050 005", (1, 1, 1), (15,)),
        ("221", "311 122 050", (3, 1, 1), (5,)),
        ("212", "311 122 005", (3, 1, 1), (5,)),
        ("131", "221 122 050", (1, 1, 1), (3,)),
        ("113", "212 122 005", (1, 1, 1), (3,)),
    ),
    2: (
        ("41", "50 05", (4, 1), (5,)),
        ("32", "41 05", (3, 1), (4,)),
        ("23", "32 05", (2, 1), (3,)),
        ("14", "23 05", (1, 1), (2,)),
    ),
}


def point(indices, digits):
    p = [0]*5
    assert len(indices) == len(digits)
    for i, value in zip(indices, digits):
        p[i] = int(value)
    assert sum(p) == 5
    return tuple(p)


def determinant(rows):
    if not rows:
        return 1
    return sum((-1)**j * v * determinant([r[:j]+r[j+1:] for r in rows[1:]])
               for j, v in enumerate(rows[0]) if v)


def matrix(cone):
    # 5N は和が零の整数格子。第0座標を落とし、各 ray を p−1 で表す。
    return [tuple(x-1 for x in p[1:]) for p in cone]


def volume(cone):
    assert len(cone) == 4
    return abs(determinant(matrix(cone)))


@cache
def smith(cone, rank=None):
    rows = matrix(cone)
    previous = 1
    factors = []
    for k in range(1, (rank or len(rows))+1):
        divisor = gcd(*(determinant([tuple(r[j] for j in columns) for r in subset])
                        for subset in combinations(rows, k)
                        for columns in combinations(range(4), k)))
        assert divisor and divisor % previous == 0
        if divisor > previous:
            factors.append(divisor//previous)
        previous = divisor
    return tuple(factors)


def check_edge(indices, cone, charts):
    # 辺の商格子で各旧4錐の扇を読む。余った二座標を c,d とする。
    a, b = indices
    outside = [i for i in ORDER if i not in indices]
    assert len(charts) == 6+2*ORDER.index(a)
    for c, d in combinations(outside, 2):
        missing = next(i for i in outside if i != c and i != d)
        links = [t-cone for t in charts if all(p[missing] == 0 for p in t)]
        # (1,0)→(0,1) の順。中央の例外曲線と両側の追加吹上げ。
        path = [(1, 0)]
        names = []
        if ORDER.index(c) < ORDER.index(a):
            path.append((2, 1))
            names.append(c)
        path.append((1, 1))
        names.append(a)
        if ORDER.index(d) < ORDER.index(a):
            path.append((1, 2))
            names.append(d)
        path.append((0, 1))
        projected = {(p[c], p[d]): p for pair in links for p in pair}
        assert set(projected) == set(path)
        assert len(links) == len(path)-1
        assert set(links) == {frozenset((projected[x], projected[y]))
                              for x, y in zip(path, path[1:])}
        for j, i in enumerate(names, 1):
            assert projected[path[j]] == tuple(
                int(k != missing)+int(k == i) for k in range(5))
            # 滑らかな曲面での自己交叉は隣接する二本の行列式の負。
            assert determinant([path[j-1], path[j+1]]) == (len(names) if i == a else 1)
        if missing == 0:
            assert names == {(1, 2): [1], (1, 3): [1], (1, 4): [1],
                             (2, 3): [1, 2], (2, 4): [1, 2], (3, 4): [1, 3, 2]}[a, b]


def subdivide(fan, indices, step):
    digits, old, weights, stabilizer = step
    new = point(indices, digits)
    rays = [point(indices, s) for s in old.split()]
    width = sum(weights)
    assert len(rays) == len(indices) == len(weights)
    assert min(weights) > 0 and gcd(*weights) == 1
    assert all(width*new[j] == sum(a*p[j] for a, p in zip(weights, rays))
               for j in range(5))
    cone = frozenset(rays)
    charts = {t for t in fan if cone <= t}
    assert charts and all(new not in t for t in fan)
    assert smith(cone) == stabilizer
    # 上の錐と極大錐の安定化群が等しいので、商格子に余分な指数はない。
    assert all(smith(t) == stabilizer for t in charts)
    # 壁で一径数部分群を除いた後の有限群。新点も格子の生成元に加える。
    residual = smith(cone | {new}, len(cone))
    assert prod(residual)*width == prod(stabilizer)
    assert all(smith(t | {new}, 4) == residual for t in charts)
    if len(indices) == 4:
        assert residual == {"2111": (5, 5), "1211": (5,)}.get(digits, ())
    elif len(indices) == 3:
        assert residual == ((5,) if digits in ("311", "122") else ())
    else:
        assert residual == ()
    if len(indices) == 2:
        check_edge(indices, cone, charts)
    else:
        assert len(charts) == 5-len(indices)
    fan.difference_update(charts)
    for t in charts:
        for p, a in zip(rays, weights):
            child = (t-{p}) | {new}
            assert child not in fan and volume(child)*width == volume(t)*a
            fan.add(child)
    return len(charts)


def check_fan(fan):
    expected = {p for p in product(range(6), repeat=5) if sum(p) == 5 and min(p) == 0}
    assert len(expected) == 125 and set().union(*fan) == expected
    assert len(fan) == 625 and all(volume(t) == 1 for t in fan)
    facets = [{t for t in fan if all(p[h] == 0 for p in t)} for h in range(5)]
    for h, cells in enumerate(facets):
        assert len(cells) == 125
        coords = [i for i in ORDER if i != h]
        newton = Counter()
        for t in cells:
            minima = {p: min(p[i] for i in coords) for p in t}
            if min(minima.values()) == 1:
                newton[h] += 1
            else:
                chamber, = (i for i in coords if all(p[i] == minima[p] for p in t))
                newton[chamber] += 1
        assert newton[h] == 1 and all(newton[i] == 31 for i in coords)
    for a, b in combinations(ORDER, 2):
        def triangles(h):
            return {frozenset(s) for t in facets[h] for s in combinations(t, 3)
                    if all(p[a] == p[b] == 0 for p in s)}
        assert triangles(a) == triangles(b) and len(triangles(a)) == 25
    return facets


def compare_certificate(facets):
    certificate = Path(__file__).with_name("global_triangulation_exact.json")
    data = json.loads(certificate.read_text())
    points = [tuple(p) for p in data["points"]]
    common = []
    for h, facet in enumerate(data["facets"]):
        assert facet["missing_coordinate"] == h
        old = {frozenset(points[j] for j in t) for t in facet["tetrahedra"]}
        assert len(old) == 125 and old != facets[h]
        common.append(len(old & facets[h]))
        if h == 0:
            center = frozenset(point(ORDER[:4], step[0]) for step in STARS[4])
            assert center in old & facets[h]
    assert common == [9, 1, 1, 1, 1]
    print("Maximal cones shared with the paper II certificate by facet:", common)


def check_curve_windows():
    # Koszul 複体の各項の次数が m 個の連続する整数に収まるか調べる。
    def fits(degrees, width):
        weights = [-sum(part) for k in range(len(degrees)+1)
                   for part in combinations(degrees, k)]
        return max(weights)-min(weights) < width

    for j, a, b, previous, add in (
            (2, 2, 3, (1,), False), (2, 2, 3, (1,), True),
            (2, 2, 4, (1,), False), (2, 2, 4, (1,), True),
            (2, 3, 4, (1,), False), (2, 3, 4, (1,), True),
            (3, 3, 4, (1,), False), (3, 3, 4, (2,), False),
            (3, 3, 4, (1, 2), True)):
        weights = STARS[4][j-1][2]
        m = sum(weights)
        third = sum(weights[i-1] for i in previous) - m*add
        assert fits([weights[a-1], weights[b-1], third], m)
    for _, _, weights, _ in STARS[2][:-1]:
        m = sum(weights)
        assert fits([weights[0]-m, weights[1], 0], m)
    # 34 の第二の葉について H^0 は定数のみ、H^1 は消滅。
    u, v, r, s = STARS[4][1][2]
    degrees = range(2-sum((u, v, r, s))+1, 3)
    assert min(degrees) > -u-v and 0 in degrees and max(degrees) < min(u, v)
    print("Curve Koszul windows and second leaf verified.")


def main():
    check_curve_windows()
    fan = {frozenset(point([i], "5") for i in facet) for facet in combinations(ORDER, 4)}
    for dim, steps in STARS.items():
        visits = Counter(subdivide(fan, indices, step)
                         for indices in combinations(ORDER, dim) for step in steps)
        print(f"Dimension {dim}: {sum(visits.values())} stars, "
              f"widths {[sum(s[2]) for s in steps]}, charts per center {dict(visits)}")
    compare_certificate(check_fan(fan))
    print("125 rays, 625 unit cones, 10 common faces, 5 Newton subdivisions; "
          "all centers, weights and edge links verified.")


if __name__ == "__main__":
    main()
