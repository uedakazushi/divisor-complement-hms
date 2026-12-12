"""二次切断の局所単項式と、二回のconeでの次元の有限検算。

主稿の巻数一の作用や、wrapped対象の実現を仮定から外す検証ではない。
"""
from itertools import combinations, product


def local_test():
    # 旧中心の座標を、交わる四成分に制限する。
    # 五重点がないため全てのパターンがこの五つの座標近傍で現れる。
    labels = set(range(5))
    pairs = [set(i) for i in combinations(labels, 2)]
    tested = 0
    for omit, i, j in product(labels, pairs, pairs):
        chart = labels - {omit}
        r, s, t, u = chart-i-j, (i-j)&chart, (j-i)&chart, (i&j)&chart
        p, q = r | t, r | s
        # res の偶数項と奇数項はともに旧 O_Q。写像は x_P と x_I。
        # 指数が0,1,2の場合を取り、項ごとに像と核を比較する。
        for powers in product(range(3), repeat=4):
            supp = {v for v, x in zip(sorted(chart), powers) if x}
            live = not q <= supp
            even = live and q <= (supp | p)
            even_image = live and (i & chart) <= supp
            odd = live and q <= (supp | (i & chart))
            odd_image = live and p <= supp
            assert not even_image or even
            assert not odd_image or odd
            # A=x_S O_R、A'=x_I O_R、C は x_R O_S / x_R x_T O_S。
            a = s <= supp and not r <= supp
            correction = (i & chart) <= supp and not r <= supp
            b = a and not u <= supp
            c = r <= supp and not s <= supp and not t <= supp
            assert (even, even_image, even and not even_image, odd and not odd_image) == (
                a, correction, b, c)
            # 新しい解像の直像は O_Q→O_S ⊕ A'→O_Q。
            # 各単項式の上での微分の階数を計算する。
            d0 = int(live and not s <= supp)
            d1 = int(correction and live)
            assert int(live)-d0 == int(a)
            assert int(not s <= supp)+int(correction)-d0-d1 == 0
            assert int(live)-d0-d1 == int(b)
            # O_P(−E_I) からの像は x_I O_R。
            assert (live and (i & chart) <= supp) == correction
            tested += 1
    return tested


def cone_ranks():
    # 非負の E、E^0→B は単射。m:E^{0,1}→E^{2,3} の階数を独立に動かす。
    count = 0
    for e0, e1, e2, e3 in product(range(5), repeat=4):
        for r0, r1 in product(range(min(e0, e2)+1), range(min(e1, e3)+1)):
            t0, t1, t2 = e0, e1+e0-r0, e2-r0+e1-r1
            dm1, d0, d1 = t0, t0+t1, t1+t2
            # 前向きの二つの完全列。u=dim U, a=dim A, rank γ=h。
            u, a = e0+3, e0+8
            for y, h in product(range(min(d0, u)+1), range(min(d1, a)+1)):
                zm1, z0 = u-dm1+d0-y, u-y+d1
                rank_xz = u-y+h
                if rank_xz > a:
                    continue
                k0, k1 = zm1+a-rank_xz, z0-rank_xz
                assert k0-k1 == a-t2
                assert (k0 == a and k1 == 0) == (t2 == 0 and h == d1)
                if e1 == 0 and e2 == r0 and h == e0-r0:
                    assert (k0, k1) == (a, 0)
                count += 1
    return count


def corner_and_pencil():
    # 旧固定点の 125 指標から選んだ 52 個。重みの差は Z/5 の三成分で計算。
    from collections import Counter
    from sympy import Matrix
    selected = list(product(range(4), repeat=3))[:52]
    euler = Counter()
    for mask in product(range(2), repeat=4):
        euler[tuple((m-mask[3]) % 5 for m in mask[:3])] += (-1)**sum(mask)
    gram = Matrix([[euler[tuple((v-u) % 5 for u, v in zip(x, y))]
                    for y in selected] for x in selected])
    assert gram == gram.T and gram.charpoly().all_coeffs()[-3:] == [60864, -860, 5]
    detected = []
    for vertex in product(range(1, 5), repeat=4):
        for mask in product(range(2), repeat=4):
            if sum(vertex) % 5 == sum(mask) and len(
                    {(x-y) % 5 for x, y in zip(vertex, mask)}) == 1:
                detected.append((vertex, mask))
    assert detected == [((1,)*4, (1,)*4)]
    # 被覆のアフィン超平面 fiber の Euler 数と節点の数。
    for d in range(2, 101):
        e_divisor = 5*d*(10+d*d)
        e_axis = -5*d*(d+1)
        e_affine = d*(-200-e_divisor)
        e_fiber = d*(55-e_axis)
        nodes = d*(255+55*d+5*d*d+5*d**3)
        assert e_fiber-e_affine == nodes
        if d == 2:
            assert nodes == 850
    print('corner: one vertex, 52-character determinant 5, pencil d=2..100')


if __name__ == '__main__':
    corner_and_pencil()
    print('local monomials:', local_test())
    print('two-cone dimensions:', cone_ranks())
