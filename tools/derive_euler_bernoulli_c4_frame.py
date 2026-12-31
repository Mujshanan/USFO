"""Symbolically derive the Euler–Bernoulli C4 frame determinant and trace.

Requires SymPy. The result is an exact algebraic identity, not a floating-point fit.
"""
import sympy as sp


def assemble_free_stiffness():
    b, h = sp.symbols("b h")
    K = sp.zeros(12)
    elements = (
        (1, 2, sp.Integer(3), (b - 4) / 6, h / 3),
        (2, 3, sp.Integer(3), (b - 4) / 6, -h / 3),
        (3, 0, b, sp.Integer(-1), sp.Integer(0)),
    )

    for i, j, length, cosine, sine in elements:
        local = sp.Matrix(
            [
                [1 / length, 0, 0, -1 / length, 0, 0],
                [0, 12 / length**3, 6 / length**2, 0, -12 / length**3, 6 / length**2],
                [0, 6 / length**2, 4 / length, 0, -6 / length**2, 2 / length],
                [-1 / length, 0, 0, 1 / length, 0, 0],
                [0, -12 / length**3, -6 / length**2, 0, 12 / length**3, -6 / length**2],
                [0, 6 / length**2, 2 / length, 0, -6 / length**2, 4 / length],
            ]
        )
        rotation = sp.Matrix(
            [[cosine, sine, 0], [-sine, cosine, 0], [0, 0, 1]]
        )
        transform = sp.diag(rotation, rotation)
        global_element = transform.T * local * transform
        dofs = [3 * i, 3 * i + 1, 3 * i + 2, 3 * j, 3 * j + 1, 3 * j + 2]
        for a in range(6):
            for c in range(6):
                K[dofs[a], dofs[c]] += global_element[a, c]

    free = [6, 7, 8, 9, 10, 11]
    return b, h, K.extract(free, free)


def derive_identities():
    b, h, K = assemble_free_stiffness()
    determinant_before_geometry = K.det(method="domain-ge")
    h_squared = 9 - (4 - b) ** 2 / 4
    determinant = sp.factor(determinant_before_geometry.subs(h**2, h_squared))
    trace = sp.factor(sp.trace(K).subs(h**2, h_squared))

    polynomial = (
        4 * b**6
        - 31 * b**5
        - 516 * b**4
        + 732 * b**3
        - 3784 * b**2
        - 33152 * b
        - 50592
    )
    expected_determinant = -4 * polynomial / (19683 * b**5)
    expected_trace = sp.Rational(19, 3) + 5 / b + 12 / b**3

    assert sp.simplify(determinant - expected_determinant) == 0
    assert sp.simplify(trace - expected_trace) == 0
    return determinant, trace


if __name__ == "__main__":
    determinant, trace = derive_identities()
    print("det(K) =", determinant)
    print("trace(K) =", trace)
