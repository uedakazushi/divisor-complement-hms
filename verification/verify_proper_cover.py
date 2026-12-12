"""五次での完全交叉被覆のEuler数と臨界点数。主稿命題18.9。

随伴公式を射影閉包と無限遠に別々に適用する。次数ごとの整数演算のみ。
臨界点の非退化性、Floer積、wrapped射の周期性は検査対象外である。
"""
from math import comb, prod


def complete_intersection_euler(ambient, *degrees):
    dim = ambient - len(degrees)
    c = [comb(ambient+1, j) for j in range(dim+1)]
    for degree in degrees:
        # (1+degree*H) での形式除算
        for j in range(1, len(c)):
            c[j] -= degree*c[j-1]
    return c[dim]*prod(degrees)


def verify(d):
    euler = complete_intersection_euler
    divisor = euler(4, 5, d)
    base = euler(4, 5) - divisor
    fiber = euler(5, 5, d) - divisor
    total = euler(6, 5, d) - euler(5, 5, d)
    critical = 5*d*sum(4**j*(d-1)**(4-j) for j in range(5))
    assert base == -200-50*d-5*d**3
    assert fiber == d*base
    assert critical == d*(1025+200*d+50*d**2+5*d**4)
    assert total-fiber == critical
    # d=1 では通常の五次の超平面。d=2 では二重被覆。
    if d <= 2:
        assert (fiber, total, critical) == {
            1: (-255, 1025, 1280), 2: (-680, 2730, 3410)}[d]
    return fiber, total, critical


if __name__ == "__main__":
    for degree in range(1, 101):
        result = verify(degree)
        if degree <= 5:
            print(f"d={degree}, (fiber, total, critical)={result}")
    print("Complete-intersection cover: 100 Euler comparisons passed.")
