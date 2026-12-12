"""絶対圏の順序付き比較、有限族の同時実現と係数変更の有限例を検算する。

標点付き曲線の正則性、符号の幾何的な同定、仮想個数は検算しない。
"""
from itertools import product
from fractions import Fraction
from math import comb, prod

from verify_coordinate_word import EMPTY, E0, FERMAT_DATA, SUBSETS, coefficient, in_lattice


def test_word(d):
    h = d[0]
    volume = (1,)*5
    back = (0, 1, 1, 1, 1)
    w = tuple(h//di for di in d)
    pairs = []
    for i in range(h+1):
        for j in range(i+1, h+1):
            s = j-i
            v = [label for label in SUBSETS
                 if in_lattice((label[0]-s,) + label[1:], d)]
            expected = {1: [E0], h-1: [back], h: [EMPTY, volume]}
            assert v == expected.get(s, [])
            pairs.append((i, j, v))
    assert len(pairs) == comb(h+1, 2)
    # 始点と終点を異なるコピーとする。代表的な次数の振り分けを
    # 全対象の shift で変え、全ての前向き部分列を検査する。
    tests = 0
    for shifts in product(range(-1, 2), repeat=h):
        change = shifts + shifts[:1]
        degrees = [int(i < h-2)+change[i+1]-change[i] for i in range(h)]
        assert sum(degrees) == h-2
        for i, j, labels in pairs:
            s = j-i
            total = sum(degrees[i:j])
            target = []
            if s == 1:
                target = [degrees[i]]
            if s == h-1:
                missing = degrees[-1] if i == 0 else degrees[0]
                target = [3-missing]
                assert total+2-s == 1-missing and total+1-s == -missing
            if s == h:
                target = [0, 3]
            assert len(target) == len(labels)
            assert (total+2-s in target) == (s == h)
            assert (total+1-s in target) == (s == 1)
            tests += 1
    for order in (0, 1):
        for out in (EMPTY, volume):
            predicted = E0 if order == 1 and out == EMPTY else None
            assert coefficient(d, h, (h, 0, 0, 0, 0), out, order) == predicted
    # 単独球面上の泡の最小のベクトル w と e0 の比較。
    assert any(a < b for a, b in zip(E0, w)) and w[0] == E0[0]
    print(f"h={h}: {len(pairs)} ordered pairs, {tests} degree tests")


def test_fixed_chord_faces():
    """§§6–7 の境界値の延長と、切断面を入れた領域の安定性を検査。"""
    restrictions = 0
    for r in range(1, 10):
        # r 枚の座標面上の交叉制限を共通の記号とする。
        # 第 j 面へ戻すと I の項は I∪{j} に制限される。
        for j in range(r):
            coeffs = [0]*(1 << r)
            for mask in range(1, 1 << r):
                coeffs[mask | (1 << j)] += (-1)**(mask.bit_count()+1)
            assert coeffs == [int(i == 1 << j) for i in range(1 << r)]
            restrictions += 1

    def stable(corners, marks):
        # 新しい節点が各側の境界に一つずつ増える。
        return corners+1+2*marks >= 3

    cuts = same = 0
    for n in range(2, 12):
        # 巡回的な n 本の辺。1本の辺で二つの切り口を取る場合も含む。
        labels = tuple(range(n))
        for i, count, ell in product(range(n), range(n+1), range(13)):
            for first in range(ell+1):
                second = ell-first
                if not (stable(count, first) and stable(n-count, second)):
                    continue
                cuts += 1
                if labels[i] != labels[(i+count) % n]:
                    assert 0 < count < n
                    continue
                same += 1
                assert (count == 0 and first > 0) or (count == n and second > 0)
                assert ell > 0
    # 反復を許せば無標点でも自己節点が残り得る。
    repeated = (0, 1, 0, 2)
    assert repeated[0] == repeated[2] and stable(2, 0)
    print(f"{restrictions} coordinate face restrictions, {cuts} stable cuts, "
          f"{same} equal-label cuts, no unmarked equal-label cut")


def test_finite_face():
    """基底の次数が決める指数の復元、内部弦の相殺、各有限範囲の面。"""
    for d, _, _ in FERMAT_DATA:
        w = tuple(d[0]//a for a in d)
        assert w[0] == 1

        def residue(a):
            return tuple(x-a[0]*v for x, v in zip(a, w))

        def recover(r, q):
            return tuple(x+q*v for x, v in zip(r, w))

        box = list(product(range(3), repeat=5))
        assert len({(residue(a), a[0]) for a in box}) == len(box)
        pairs = face = 0
        for a, b in product(box, repeat=2):
            # 同じ内部弦のアンカーを逆向きに用いる。
            q = a[0]+b[0]
            r = tuple(x+y for x, y in zip(residue(a), residue(b)))
            value = recover(r, q)
            assert value == tuple(x+y for x, y in zip(a, b))
            assert max(a[0], b[0]) <= q <= 4
            assert (not any(value[1:])) == (not any(a[1:]+b[1:]))
            pairs += 1
            face += int(not any(value[1:]))
        # 非負性が欠ける場合には面だけへの制限は合成と両立しない。
        r = (0, 1, 0, 0, 0)
        assert recover(r, 0)[1] == -recover(tuple(-x for x in r), 0)[1] != 0
        print(f"h={d[0]}: {pairs} compositions through order 4, {face} on face")


def test_weights():
    # 作用補正が、中間に自己射を含む場合も辺ごとに相殺されること。
    for k in range(2, 11):
        c = [Fraction((-1)**i*(2*i+1), 11) for i in range(k)]
        lam = Fraction(5, 3)
        out = Fraction(1, 2)
        for start in range(k):
            for stop in range(start+1, k+1):
                inside = sum(c[start:stop])
                for middle, a, b in product([0, Fraction(4, 7)], range(3), range(3)):
                    cost1 = lam*a + inside-middle
                    cost2 = lam*b + sum(c)-inside+middle-out
                    assert cost1+cost2 == lam*(a+b) + sum(c)-out
    print("action shifts cancel on two-vertex trees")


def ono(d):
    # AFOOO (21.3), Ono (3.4). Each input is a zero-form.
    return (1 + sum(i+1+sum(d[:i]) for i in range(len(d)))) % 2


def koszul(before, after):
    # Each factor is a unique (label, parity) pair.
    assert len(set(before)) == len(before) and set(before) == set(after)
    pos = {x: i for i, x in enumerate(after)}
    return sum(x[1]*y[1] for i, x in enumerate(before)
               for y in before[i+1:] if pos[x] > pos[y]) % 2


def test_orientation():
    count = trees = 0
    for k in range(1, 11):
        for d in product((0, 1), repeat=k):
            # Sheridan (B-36)--(B-38), including the formal strip quotient.
            scale, translate = ('s', 1), ('t', 1)
            o = [('x'+str(i), x) for i, x in enumerate(d)]
            dual = [('p'+str(i), 1) for i in range(k)]
            before = [scale] + [x for pair in zip(o, dual) for x in pair] + [translate]
            after = [scale] + dual[:0:-1] + o + [dual[0], translate]
            moved = koszul(before, after)
            assert moved == (comb(k, 2)+sum((k-i-1)*x for i, x in enumerate(d))) % 2
            all_duals = [translate]+dual[::-1]+[scale]+o
            assert koszul(before, all_duals) == 1-moved
            out = sum(d)+2-k
            assert (ono(d)+moved+k+1) % 2 == 0
            assert (ono(d)+1+moved+sum(d)+out) % 2 == 0
            count += 1
            for s in range(1, k+1):
                r = k+1-s
                for j in range(1, r+1):
                    a, b, z = d[:j-1], d[j-1:j+s-1], d[j-1+s:]
                    g = sum(b)+2-s
                    c = a+(g,)+z
                    e = sum(c)+2-r
                    assert e == sum(d)+3-k
                    # Full formula of Ono Prop. 4.1 at transverse points.
                    kap = ((s-1)*(r-j)+(r-1+sum(a))*(g-sum(b))
                           + e-sum(a)+g+sum(z)+r)
                    assert (kap-((s-1)*(r-j)+(r-1)*s+sum(a)*s)) % 2 == 0
                    assert (kap+ono(c)+ono(b)+sum(a)-len(a)-ono(d)) % 2 == 0
                    trees += 1
    print(f"cap and domain orders: {count} parities, {trees} insertions")


def test_normalization(h):
    # A comparison on a proper subword must be linear by the degrees
    # checked in test_word. Test all ordered partitions in the h-ary equation.
    degrees = [int(i < h-2) for i in range(h)]
    allowed = []
    for mask in range(1 << (h-1)):
        cuts = [0]+[j for j in range(1, h) if (mask >> (j-1)) & 1]+[h]
        possible = True
        for i, j in zip(cuts, cuts[1:]):
            target = {1: [degrees[i]], h: [0, 3],
                      h-1: [3-degrees[-1 if i == 0 else 0]]}
            if sum(degrees[i:j])+1-(j-i) not in target.get(j-i, []):
                possible = False
        if possible:
            allowed.append(cuts)
    assert allowed == [list(range(h+1))]
    x = [Fraction(i+3, i+2) for i in range(h)]
    y = Fraction(5, 7)
    for factors in product((Fraction(-2), Fraction(3, 5)), repeat=h+1):
        new_x = [z*b/a for z, a, b in zip(x, factors, factors[1:])]
        new_y = y*factors[-1]/factors[0]
        assert prod(new_x)/new_y == prod(x)/y
    # Coordinates through order two, keeping the first coefficient fixed.
    for u, v, wanted in product((-3, 1, 2), range(-3, 4), range(-5, 6)):
        c = Fraction(wanted-v, u)
        assert v+c*u == wanted
    print(f"h={h}: {1 << (h-1)} partitions, {2**(h+1)} object rescalings, "
          "quadratic coefficient freely adjustable")


def test_signs():
    # 一項を正規化した符号について、全ての二頂点木の比が等しい条件を解く。
    for bound in (5, 6, 8, 10, 12):
        solutions = []
        for rest in product((-1, 1), repeat=bound-1):
            s = (None, 1) + rest
            if all(len({s[j]*s[k-j+1] for j in range(1, k+1)}) == 1
                   for k in range(2, bound+1)):
                solutions.append(rest)
        assert set(solutions) == {tuple(s**j for j in range(1, bound))
                                  for s in (-1, 1)}
    print("normalized signs through arity 12: exactly two scalar gauges")


def test_energy_length():
    # (a,b) means a + b sqrt(2). The positive generators have relations.
    generators = ((2, 0), (3, 0), (1, 1), (0, 2))
    lengths = {(0, 0): {0}}
    for a, b in product(range(17), repeat=2):
        for i, j in generators:
            if (a-i, b-j) in lengths:
                lengths.setdefault((a, b), set()).update(
                    k+1 for k in lengths[a-i, b-j])
    assert lengths[6, 0] == {2, 3}
    assert all(max(v) <= (a+b)//2 for (a, b), v in lengths.items())
    tested = 0
    for (a, b), u in lengths.items():
        for (c, d), v in lengths.items():
            if (a+c, b+d) in lengths:
                assert max(lengths[a+c, b+d]) >= max(u)+max(v)
                tested += 1
    print(f"energy lengths: {len(lengths)} elements, {tested} sums")


def test_formal_coordinate():
    """§9.5. Check the linear obstruction in the independent six-object example."""
    from sympy import Matrix, Symbol, cancel, diag, eye, zeros
    q = Symbol('q')
    paths = (Matrix([1, 0]), Matrix([0, 1]), Matrix([1, 1]), Matrix([1, 2+q]))

    def ratio(p):
        def det(i, j):
            return p[i].row_join(p[j]).det()
        return cancel(det(0, 3)*det(1, 2)/(det(0, 2)*det(1, 3)))

    h = Matrix([[1+q, q**2], [q, 2-q]])
    shifted = [h*p*(i+1-q) for i, p in enumerate(paths)]
    assert ratio(shifted) == ratio(paths) == 2+q
    # Infinitesimal basis changes: eight arrows and a 2 by 2 matrix.
    block = zeros(8, 12)
    for i, p in enumerate(paths):
        for j in range(2):
            row = 2*i+j
            block[row, 2*i] = block[row, 2*i+1] = -p[j]
            for k in range(2):
                block[row, 8+2*j+k] = p[k]
    constant = block.subs(q, 0)
    linear = block.diff(q)
    assert constant.rank() == 7
    for n in range(1, 9):
        coeff = diag(*([constant]*(n+1)))
        for j in range(1, n+1):
            coeff[8*j:8*j+8, 12*(j-1):12*j] = linear
        target = zeros(8*(n+1), 1)
        target[-1, 0] = 1
        assert coeff.rank() == 7*(n+1)
        assert coeff.row_join(target).rank() == 7*(n+1)+1

    # Nontrivial semisimple reduction on a free rank-two truncated module.
    for n in range(2, 9):
        shift = zeros(n+1)
        for i in range(n):
            shift[i+1, i] = 1
        mul = diag(shift, shift)
        change = eye(2*n+2)
        change[:n+1, n+1:] = shift
        scal = diag(2*eye(n+1), 3*eye(n+1))
        delta = zeros(n+1)
        delta[n, 1] = 5
        deriv = diag(delta, delta)
        unipotent = change*(eye(2*n+2)+deriv)*change.inv()
        semi = change*scal*change.inv()
        f = semi*unipotent
        assert f*mul == (mul+5*mul**n)*f
        assert semi*unipotent == unipotent*semi
        log_u = unipotent-eye(2*n+2)
        assert (log_u**2).is_zero_matrix
        v = log_u-deriv
        assert not v.is_zero_matrix and v*mul == mul*v
    print("formal coordinate: cross-ratio, 8 inconsistent systems, 7 Jordan tests")


def test_two_coefficients():
    """§10 の二次係数の恒等式と、基底変更に依らない復元の有理数例。"""
    from sympy import expand, symbols

    q, x, y, p0, p1, p2 = symbols('q x y p0 p1 p2')
    for h, e in ((5, 1), (6, 1), (8, 2), (10, 2)):
        m = h//e
        # U0 を除いた分母を掛け戻して多項式比較する。
        linear = p1-m*x*p0
        quad = p2-m*x*p1+(comb(m+1, 2)*x*x-m*y)*p0
        difference = expand((1+x*q+y*q*q)**m*(p0+linear*q+quad*q*q)
                            - (p0+p1*q+p2*q*q))
        assert all(difference.coeff(q, j) == 0 for j in range(3))
        for gamma in (Fraction(0), Fraction(-4, 3), Fraction(17, 5)):
            jets = []
            for s, t in ((2-q+3*q*q, q), (3+5*q-2*q*q, q+gamma*q*q)):
                # 先に合成した後、それぞれ独立な双対の単元倍を施す。
                u = expand(s**e*(2-t+t*t))
                v = expand(s**h*(3*t-2*t*t))
                p = expand(7*v+11*u**m)
                u0 = u.coeff(q, 0)
                subst = {x: u.coeff(q, 1)/u0, y: u.coeff(q, 2)/u0,
                         p0: p.coeff(q, 0), p1: p.coeff(q, 1), p2: p.coeff(q, 2)}
                jets.append(tuple(f.subs(subst)/u0**m for f in (p0, linear, quad)))
            sm, absolute = jets
            assert sm[:2] == absolute[:2] and sm[0] == 11 and sm[1] != 0
            assert (absolute[2]-sm[2])/sm[1] == gamma
        print(f"h={h}, e={e}, m={m}: ratio identity and three quadratic substitutions")


def test_interpolation():
    # §9.1. D = T I + T^(-2) J, J lowers length by one, J^(N+1)=0.
    # Compare the binomial power sum_s (1+D)^s on the J^k diagonal
    # with binom(s,k) T^(-2k) (1+T)^(s-k).
    def choose(s, j):
        return prod((s-i)/(i+1) for i in range(j))

    n, precision = 5, 13
    count = 0
    for s in (Fraction(-2, 3), Fraction(3, 7), Fraction(4)):
        for k in range(n+1):
            for j in range(k, precision + 3*n):
                exponent = j-3*k
                assert exponent >= j-3*n
                assert choose(s, j)*comb(j, k) == choose(s, k)*choose(s-k, j-k)
                count += 1
    print(f"bar length <= {n}: {count} interpolation coefficients")


def test_families():
    # §9.7. Two forms of the generating tuple, three extra supports.
    # Adjoin a fresh tuple disjoint from this finite list of labels.
    tuples = (0b0000011, 0b0001100)
    fresh = 0b110000000
    conflicts = ((0, 4), (2, 5), (4, 6))

    def allowed(s):
        return not any((s >> i) & (s >> j) & 1 for i, j in conflicts)

    def subset(s, t):
        return (s | t) == t

    def generating(s):
        return any(subset(u, s) for u in (*tuples, fresh))

    poset = [s for s in range(128) if allowed(s)]
    star = [s for s in poset if generating(s)]
    assert any(not allowed(a | b) for a in star for b in star)
    assert any(not any(allowed(s | g) for g in tuples) for s in poset)
    vertices = arrows = 0
    for s in poset:
        cone = s | fresh
        assert allowed(cone) and generating(cone)
        above = [a for a in star if subset(s, a)]
        for a in above:
            u = a | fresh
            assert allowed(u) and generating(u) and subset(a, u) and subset(cone, u)
            vertices += 1
            for b in above:
                if a != b and subset(a, b):
                    assert subset(u, b | fresh)
                    arrows += 1
    print(f"non-directed example: {len(poset)} families, {vertices} vertices, "
          f"{arrows} strict arrows in upper posets")


def test_transport(nullary=False):
    """零面積の二入力成分、正付値の一入力成分と零入力成分を使う bar 輸送。"""
    from collections import defaultdict
    from functools import lru_cache

    bound = 3  # Q[q]/q^4

    def c(word):
        # 懸垂後次数零。c_1(x)=qy, c_1(y)=qx, c_2(x,y)=y, c_2(y,x)=-x.
        if nullary:  # c_0 = qx を空語を含む全ての切れ目に挿入。
            for i in range(len(word)+1):
                yield 1, word[:i]+(0,)+word[i:], 1
        for i, a in enumerate(word):
            yield 1, word[:i]+(1-a,)+word[i+1:], 1
            if i+1 < len(word) and word[i+1] != a:
                yield 0, word[:i]+word[i+1:], 1-2*a

    @lru_cache(None)
    def transport(word, t):
        out = defaultdict(Fraction)
        layer = {(0, word): Fraction(1)}
        for j in range(len(word)+2*bound+1):
            nxt = defaultdict(Fraction)
            for (e, x), v in layer.items():
                out[e, x] += v
                for de, y, s in c(x):
                    if e+de <= bound:
                        assert 2*(bound-e-de)+len(y) < 2*(bound-e)+len(x)
                        nxt[e+de, y] -= t*v*s/(j+1)
            layer = nxt
        assert not layer
        return {k: v for k, v in out.items() if v}

    assert transport((0, 1), 1)[0, (1,)] == -1
    assert transport((0,), 1)[0, (0,)] == 1
    if nullary:
        assert transport((), 1)[1, (0,)] == -1
    count = 0
    for n in range(4 if nullary else 6):
        for word in product(range(2), repeat=n):
            delta = defaultdict(Fraction)
            inv = defaultdict(Fraction)
            for (e, y), a in transport(word, 1).items():
                for i in range(len(y)+1):
                    delta[e, y[:i], y[i:]] += a
                for (f, z), b in transport(y, -1).items():
                    if e+f <= bound:
                        inv[e+f, z] += a*b
            inv[0, word] -= 1
            assert not any(inv.values())
            for i in range(n+1):
                for (e, left), a in transport(word[:i], 1).items():
                    for (f, right), b in transport(word[i:], 1).items():
                        if e+f <= bound:
                            delta[e+f, left, right] -= a*b
            assert not any(delta.values())
            count += 1
    print(f"bar transport (nullary={nullary}): inverse and coproduct "
          f"on {count} words modulo q^4")


def test_curved_twist():
    """重みと零入力の符号を、次数 0,1,2 の三次元空間の自己射環で検算する。"""
    from sympy import Rational, Symbol, expand, zeros

    def weight(n, k):
        return 2*n+k-1

    insertions = nullary = 0
    for n, k, m, j in product(range(7), range(1, 11), range(7), range(11)):
        if m == j == 0:
            continue
        outer = tuple(range(k))
        for i in outer:
            inputs = outer[:i]+(None,)*j+outer[i+1:]
            assert weight(n+m, len(inputs)) == weight(n, k)+weight(m, j)
            insertions += 1
            nullary += int(j == 0)

    def unit(i, j):
        a = zeros(3)
        a[i, j] = 1
        return a

    q = Symbol('q')
    x, y = unit(1, 0), unit(2, 1)
    assert x*y == zeros(3) and y*x == unit(2, 0)

    def beta(t, n):
        # q/(1-q) と q/(2+q) の n 次までの和。
        return x*sum(t**j for j in range(1, n+1)) + y*sum(
            (-1)**(j-1)*(t/2)**j for j in range(1, n+1))

    qpoly = {n: (q**(n+1)).as_poly(q) for n in range(1, 7)}

    def mod(a, n):
        return a.applyfunc(lambda v: expand(v).as_poly(q).rem(qpoly[n]).as_expr())

    units = tests = solutions = 0
    for n in qpoly:
        b = beta(q, n)
        op = x+b
        curvature = mod(op*op, n)
        assert curvature[2, 0].coeff(q, 1) == Rational(1, 2)

        def diff(a, degree):
            return mod(op*a-(-1)**(degree % 2)*a*op, n)

        assert diff(curvature, 2) == zeros(3)
        for i, j in product(range(3), repeat=2):
            a = unit(i, j)
            assert diff(diff(a, i-j), i-j+1) == mod(curvature*a-a*curvature, n)
            units += 1
        for c in (Rational(-2, 3), Rational(5, 4)):
            chi = q+c*q**2
            bc = mod(beta(chi, n+1), n)
            assert bc == mod(b.subs(q, chi), n)
            assert mod((x+bc)**2, n) == mod(curvature.subs(q, chi), n)
            for r, s in product((-1, 0, 1), repeat=2):
                # F^0=β, F^1=id で、曲がった側の a を a+β に送る。
                original = q*(r*x+s*y)
                a = original-b
                mc = mod(curvature+diff(a, 1)+a*a, n)
                assert mc == mod((x+original)**2, n)
                assert (mc == zeros(3)) == (s == 0)
                ac = mod(a.subs(q, chi), n)
                assert ac+bc == mod(original.subs(q, chi), n)
                assert mod((x+bc+ac)**2, n) == mod(mc.subs(q, chi), n)
                tests += 1
                solutions += int(s == 0)
    print(f"2n+k-1: {insertions} insertions ({nullary} nullary); curved matrices "
          f"through q^6: {units} commutators, {tests} MC substitutions ({solutions} solutions)")


def test_lattice_gauges():
    """矢の倍率の自由アーベル群で正方形関係を整数係数のまま消去する。"""
    from itertools import combinations
    from sympy import Symbol, gcd

    s = Symbol('s')
    for powers, _, _ in FERMAT_DATA:
        h = powers[0]
        size = tuple(a-1 for a in powers[1:])
        vertices = sorted(product(*(range(a) for a in size)), key=sum)
        edges = {}
        tree = set()
        squares = pivots = 0

        def back(v, j):
            return v[:j]+(v[j]-1,)+v[j+1:]

        # 各辺の終点 v と軸 i を添字にする。最大軸方向 j を木の辺に取る。
        # 各辺は木の辺の単項式。逆向きの負指数も許す。
        def add(a, b, sign=1):
            out = a.copy()
            for key, c in b.items():
                out[key] = out.get(key, 0)+sign*c
                if out[key] == 0:
                    del out[key]
            return out

        potentials = {vertices[0]: {}}
        for v in vertices[1:]:
            axes = [i for i, a in enumerate(v) if a]
            j = max(axes)
            tree.add((v, j))
            edges[v, j] = {(v, j): 1}
            potentials[v] = add(potentials[back(v, j)], edges[v, j])
            for i in axes[:-1]:
                # 頂点 v の (i,j) 正方形で新しい非木辺を係数 1 で解く。
                path = add(edges[back(v, j), i], edges[v, j])
                edges[v, i] = add(path, edges[back(v, i), j], -1)
                pivots += 1
            for i in axes:
                assert add(potentials[back(v, i)], edges[v, i]) == potentials[v]
            for i, j in combinations(axes, 2):
                # P でも Q でも異方向の両経路は非零。余った関係を全て確認。
                assert add(edges[back(v, i), j], edges[v, i]) == (
                    add(edges[back(v, j), i], edges[v, j]))
                squares += 1
        assert len(edges)-pivots == len(tree) == len(vertices)-1
        # s^e=s^h=1 の共通根を重複度込みで調べる。
        e = 1 if h in (5, 6) else 2
        common = gcd(s**e-1, s**h-1)
        assert common == s**e-1 and gcd(common, common.diff(s)) == 1
        print(f"h={h}, P/Q grid: {len(vertices)} vertices, {len(edges)} arrows, "
              f"{squares} squares, {pivots} unit pivots, residual mu_{e}")


def test_local_generators():
    """§9.16の有限集合での模型。固定部分と移動部分を一度に比較する。"""
    # 各点を含む二点の組を台とした移動（互換）と、二点の生成組。
    # 同じ二点を使う三つのラベルが別の解を表す。対応の合流を許さない。
    from itertools import combinations, permutations
    points = range(7)
    pairs = tuple(frozenset(x) for x in combinations(points, 2))
    supports = [(p, b) for p in pairs for b in range(3)]

    def move(x, u):
        p, b = x
        if len(u & p) == 1:
            # 互換前後の向きで逆の置換を使う
            return (p ^ u, (b + (1 if min(u) in p else -1)) % 3)
        return x

    count = 0
    for u in pairs:
        assert {move(x, u) for x in supports} == set(supports)
        assert all(move(move(x, u), u) == x for x in supports)
        for x, y in permutations(supports, 2):
            forbidden = u | x[0] | y[0]
            available = [p for p in pairs if p.isdisjoint(forbidden)]
            if len(forbidden) == 6:
                # 余点が一つのとき、固定部分を二点とする被覆条件は失敗。
                assert not available
                continue
            p = available[0]
            assert move((p, 0), u) == (p, 0)
            assert all(p.isdisjoint(move(z, u)[0]) for z in (x, y))
            count += 1
    # 余点不足の除外数を組合せでも照合する。
    missing = len(pairs)*comb(5, 2)*comb(3, 2)*3**2
    assert count+missing == len(pairs)*len(supports)*(len(supports)-1)
    assert not set.intersection(*({p for p in pairs if p.isdisjoint(u)} for u in pairs))
    print(f"local moves: {count} ordered tests of fixed tuples and label transport")


def test_copy_retraction():
    """順序付きコピーの二項複体。法 q で可縮な直和因子を消去する。"""
    from sympy import Matrix, diag, eye, kronecker_product, zeros

    for d in range(2, 7):
        # R=Q[q]/q^d の正則表現。微分 D は次数 0 から 1 のみ。
        q = zeros(d)
        for i in range(d-1):
            q[i+1, i] = 1
        one = eye(d)
        a, b, c, e = one+q/2, q/3, 2*q, q+q**2
        differential = a.row_join(b).col_join(c.row_join(e))
        inv = sum(((-q/2)**j for j in range(d)), zeros(d))
        assert a*inv == inv*a == one
        reduced = e-c*inv*b
        assert reduced[1, 0] == 1 and reduced**d == zeros(d)
        i0, i1 = (-inv*b).col_join(one), zeros(d).col_join(one)
        p0, p1 = i1.T, (-c*inv).row_join(one)
        homotopy = diag(inv, zeros(d))
        assert p0*i0 == p1*i1 == one
        assert differential*i0 == i1*reduced and p1*differential == reduced*p0
        assert homotopy*differential == eye(2*d)-i0*p0
        assert differential*homotopy == eye(2*d)-i1*p1
        assert p0*homotopy == zeros(d, 2*d) and homotopy*i1 == zeros(2*d, d)

        # 残った複体の二コピー。F^1=F_0(1+N) の逆を q 進有限和で作る。
        base = kronecker_product(Matrix([[1, 2], [-1, 1]]), one)
        error = kronecker_product(Matrix([[2, -3], [1, 4]]), q/3)
        linear = base*(eye(2*d)+error)
        inverse = sum(((-error)**j for j in range(d)), zeros(2*d))*base.inv()
        assert linear*inverse == inverse*linear == eye(2*d)
        double = diag(reduced, reduced)
        for f in (linear, inverse):
            assert f*double == double*f and f*diag(q, q) == diag(q, q)*f
    print("ordered copies: 5 contractions and chain inverses over Q[q]/q^d, d=2…6")


def test_meridian_coordinate():
    """交点数の剰余と変数変換の両立を原始 d 乗根ごとに厳密に検査。"""
    from sympy import Poly, Symbol, cyclotomic_poly

    z = Symbol('z')
    powers = substitutions = 0
    for d in range(1, 11):
        limit = 4*d+1
        phi = Poly(cyclotomic_poly(d, z), z)
        roots = [Poly(z**k, z).rem(phi) for k in range(limit+1)]
        # 閉類を加えると交点数は d の倍数だけ変わる。合成では指数を足す。
        for a, b in product(range(2*d+1), repeat=2):
            assert roots[a+d] == roots[a]
            assert (roots[a]*roots[b]).rem(phi) == roots[a+b]
            powers += 1
        allowed = [j for j in range(1, limit+1) if roots[j] == roots[1]]
        assert allowed == list(range(1, limit+1, d)) and allowed[1] == d+1

        def compose(f, g):
            # 剰余類の制限を課さず、全ての指数で通常の代入を行う。
            out, power = {}, {0: Fraction(1)}
            for j in range(1, max(f)+1):
                nxt = {}
                for i, a in power.items():
                    for k, b in g.items():
                        if i+k <= limit:
                            nxt[i+k] = nxt.get(i+k, 0)+a*b
                power = nxt
                if j in f:
                    for k, a in power.items():
                        out[k] = out.get(k, 0)+f[j]*a
            return {k: a for k, a in out.items() if a}

        identity = {1: Fraction(1)}

        def invert(f):
            g = identity
            tail = {k: -a for k, a in f.items() if k > 1}
            for _ in range(limit):
                nxt = identity | compose(tail, g)
                if nxt == g:
                    break
                g = nxt
            assert compose(g, f) == compose(f, g) == identity
            return g

        f = identity | {d+1: Fraction(2, 3), 2*d+1: Fraction(-1, 2)}
        g = identity | {d+1: Fraction(-5, 4), 3*d+1: Fraction(1, 7)}
        composite = compose(f, g)
        fi, gi, ci = map(invert, (f, g, composite))
        assert ci == compose(gi, fi)
        for series in (f, g, composite, fi, gi, ci):
            assert series[1] == 1 and d+1 in series
            assert all(roots[k] == roots[1] for k in series)
            substitutions += 1
    print(f"meridian: d=1…10, {powers} exponent pairs, {substitutions} equivariant "
          "series through degree 4d+1, first allowed correction d+1")


def test_quintic_divisor():
    """五次の d 次切断。随伴公式と Hilbert 多項式で中間 Betti 数を照合する。"""
    from sympy import Symbol, series

    h = Symbol('h')
    betti = []
    for d in range(1, 31):
        c = series((1+h)**5/((1+5*h)*(1+d*h)), h, 0, 3).removeO()
        top = 5*d*c.coeff(h, 2)
        # Koszul 解像から χ(O_D) を得る。曲面の K_D^2=5d^3 と Noether の公式。
        def chi(t):
            return prod(t+i for i in range(1, 5))//24
        hol = chi(0)-chi(-5)-chi(-d)+chi(-d-5)
        assert 12*hol-5*d**3 == top == 50*d+5*d**3
        assert not betti or top-2 > betti[-1]
        betti.append(top-2)
    assert betti[:2] == [53, 138]
    print("quintic divisors: adjunction and Koszul-Noether, d=1…30, b2=53,138,…")


def test_ramified_jet():
    """最初の積が q^d のときの代入の対数を有限行列で照合する。"""
    from sympy import eye, zeros

    tests = 0
    for d in range(2, 9):
        for n in range(2, 8):
            m = n+d
            # q -> q+2q^n+q^(n+1) を q^(n+d) を法として代入する。
            u = zeros(m)
            u[0, 0] = 1
            for j in range(1, m):
                for i in range(m):
                    for shift, a in ((1, 1), (n, 2), (n+1, 1)):
                        if i+shift < m:
                            u[i+shift, j] += a*u[i, j-1]
            error = u-eye(m)
            term = eye(m)
            log = zeros(m)
            for k in range(1, m):
                term = term*error
                log += (-1)**(k+1)*term/k
            assert term*error == zeros(m)
            for j in range(1, m):
                assert log[:j-1, j] == zeros(j-1, 1)
                assert log[j-1:, j] == j*log[:m-j+1, 1]
            assert log[:, d] == 2*d*eye(m)[:, -1]
            tests += 1
    print(f"ramified jet: {tests} logarithms, leading degree n+d-1")


def test_novikov():
    # §9.10. q^r stands for T^(lambda*r).  Compare coefficients relative
    # to q^r, including negative and nonintegral r, over the rationals.
    n = 12

    def mul(u, v):
        return [sum(u[i]*v[j-i] for i in range(j+1)) for j in range(n+1)]

    def power(u, r):
        # u f' = r u' f, f(0) = 1.
        assert u[0] == 1
        f = [Fraction(1)]
        for j in range(1, n+1):
            f.append(sum(((r+1)*i-j)*u[i]*f[j-i] for i in range(1, j+1))/j)
        return f

    def apply(u, r, f):
        # Substitute q -> q*u in q^r*f(q).
        out = [Fraction(0)]*(n+1)
        for j, a in enumerate(f):
            if a:
                for k, b in enumerate(power(u, r+j)[:n+1-j]):
                    out[j+k] += a*b
        return out

    one = [Fraction(1)]+[Fraction(0)]*n
    u = one.copy()
    u[1:4] = [Fraction(2), Fraction(-3), Fraction(1, 2)]
    v = one.copy()
    for j in range(1, n+1):
        v[j] = -apply(u, Fraction(1), v)[j]
    exps = [Fraction(a, b) for a, b in [(-5, 3), (-1, 2), (0, 1), (1, 1), (7, 4)]]
    for r in exps:
        assert apply(v, r, power(u, r)) == apply(u, r, power(v, r)) == one
        for s in exps:
            assert mul(power(u, r), power(u, s)) == power(u, r+s)
    print(f"Novikov substitution: 2 inverse laws and products, "
          f"{len(exps)} exponents through order {n}")


if __name__ == "__main__":
    for powers, _, _ in FERMAT_DATA:
        test_word(powers)
        test_normalization(powers[0])
    test_fixed_chord_faces()
    test_finite_face()
    test_weights()
    test_orientation()
    test_signs()
    test_interpolation()
    test_energy_length()
    test_formal_coordinate()
    test_two_coefficients()
    test_families()
    test_transport()
    test_transport(nullary=True)
    test_curved_twist()
    test_lattice_gauges()
    test_local_generators()
    test_copy_retraction()
    test_meridian_coordinate()
    test_quintic_divisor()
    test_ramified_jet()
    test_novikov()
