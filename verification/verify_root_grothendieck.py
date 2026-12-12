"""旧三重交叉の原始性、根を取った閉交叉の交代複体、整数階数の検算。"""
from collections import Counter
from itertools import combinations, product
from math import comb

if __package__:
    from .verify_endpoint_obstruction import det, local_fan
else:
    from verify_endpoint_obstruction import det, local_fan


def check_curves():
    # 旧例外二成分の交叉曲面で三本の境界曲線を、外側の三本の ray で測る。
    rays, cones = local_fan()
    by_vector = {v: i for i, v in rays.items()}
    exceptional = {i: by_vector[tuple(1+(i == j) for j in range(1, 5))]
                   for i in range(1, 5)}
    test = ("1220 2201 3200", "1220 1022 2030", "2201 1022 2003",
            "1220 0122 0230", "2201 0122 0302", "1022 0122 0032")
    for (i, j), row in zip(combinations(range(1, 5), 2), test):
        for k, code in zip(sorted(set(range(1, 6))-{i, j}), row.split()):
            face = {exceptional[i], exceptional[j], by_vector[tuple(map(int, code))]}
            adjacent = [c for c in cones if face <= set(c)]
            assert len(adjacent) == 2
            # 各隣接錐を使って自己交叉項を消し、同じ四重積を得ることも確かめる。
            for cone in adjacent:
                other = next(c for c in adjacent if c != cone)
                v, = set(other)-face
                rows = [rays[a] for a in cone]
                values = {}
                for h, a in exceptional.items():
                    if a not in face:
                        values[h] = int(a in cone or a in other)
                    else:
                        matrix = rows.copy()
                        matrix[cone.index(a)] = rays[v]
                        q, rem = divmod(-det(matrix), det(rows))
                        assert not rem
                        values[h] = q
                values[5] = -sum(values.values())
                assert all(values[h] == int(h == k) for h in values if h not in (i, j))
    print("old curves: six primitive 3x3 identity minors, both adjacent cones checked")


def faces(r):
    return list(combinations(range(5), r))


def check_contraction():
    # S≠∅ の拡大複体で s∈S の挿入が縮約。係数群は I∪S を添字に持つ。
    subsets = [i for r in range(5) for i in faces(r)]
    for s in subsets[1:]:
        a = min(s)

        def insert(i):
            if a not in i:
                j = tuple(sorted(i+(a,)))
                assert set(j) | set(s) == set(i) | set(s)
                yield j, (-1)**j.index(a)

        def remove(i):
            for j in range(len(i)):
                yield i[:j]+i[j+1:], (-1)**j

        for i in subsets:
            if len(set(s) | set(i)) == 5:
                continue
            result = Counter()
            for f, g in ((insert, remove), (remove, insert)):
                for j, x in f(i):
                    for k, y in g(j):
                        result[k] += x*y
            assert result == Counter({i: 1})
    print("root strata: signed contraction for every nonempty proper S")


def check_ranks(d):
    b = (0, 320, 80, 20, 5)
    e = 200+50*d+5*d**3
    # |I|=r、|I∪S|=u。固定した和集合での I の選び方は binom(u,r)。
    modules = [sum(b[u]*comb(u, r)*d**r*(d-1)**(u-r) for u in range(r, 5))
               for r in range(1, 5)]
    assert all(x % d == 0 for x in modules)
    assert sum((-1)**i*x for i, x in enumerate(modules)) == d*e
    assert 256+sum(b[u]*(d-1)**u for u in range(1, 5)) == d*e+1
    # 慣性群の不変項。Koszul の自己交叉で残る成分は対角と一つ上だけ。
    for a, b, step in product(range(1, d), range(1, d), (0, 1)):
        assert ((b-a+step) % d == 0) == (a == b+step)
    print(f"d={d}: R-ranks {[x//d for x in modules]}, equivariant {d*e+1}, ordinary {e+1}")


if __name__ == "__main__":
    check_curves()
    check_contraction()
    for degree in range(2, 9):
        check_ranks(degree)
