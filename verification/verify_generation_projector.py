"""Exact identities used in the central-fibre generation test, §3.

Check the idempotent correction and the obstructed projection in the
rank-two extension over P^1. These checks do not establish generation,
Grothendieck existence, or any Floer count.
"""
from sympy import Matrix, Poly, diag, expand, simplify, symbols


def check_lift():
    # A polynomial in one element can be evaluated in any associative algebra.
    u = symbols("u")
    error = u**2 - u
    corrected = u - (2*u - 1)*error
    assert expand(corrected - (3*u**2 - 2*u**3)) == 0
    assert Poly(corrected**2 - corrected, u).rem(Poly(error**2, u)).is_zero
    # Blockwise Leibniz identity for the obstruction to extending e^2 = e.
    a, b, c, d = symbols("a b c d")
    delta = Matrix([[a, b], [c, d]])
    e = diag(0, 1)
    assert delta - e*delta - delta*e == diag(a, -d)
    print("Idempotent correction modulo squared error and off-diagonal identity OK")


def check_extension():
    # Transition matrix from the infinity chart to the finite z chart.
    z, t = symbols("z t")
    transition = Matrix([[1, t*z], [0, z**2]])
    projector = diag(0, 1)
    difference = (transition * projector * transition.inv() - projector).applyfunc(simplify)
    assert difference == Matrix([[0, t/z], [0, 0]])
    # Arbitrary first-order changes on both charts in the upper-right block.
    # The two variables stand for polynomials in z and 1/z respectively.
    f, g = symbols("f g")
    local = Matrix([[0, 1], [0, 0]])
    left, right = (projector + t*h*local for h in (f, g))
    defect = (transition * right * transition.inv() - left).diff(t).subs(t, 0)
    assert simplify(defect[0, 1] - (1/z + g/z**2 - f)) == 0
    # Regular terms have powers >= 0 or <= -2. Only degree -1 survives.
    exponent = difference[0, 1].coeff(t).as_powers_dict()[z]
    assert -2 < exponent < 0
    assert difference[0, 1].coeff(t).coeff(z, -1) == 1
    print("Cech obstruction from O(2) to O on P^1: coefficient of z^(-1) = 1")


if __name__ == "__main__":
    check_lift()
    check_extension()
