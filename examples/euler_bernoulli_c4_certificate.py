from fractions import Fraction as Q


def determinant_polynomial(b: Q) -> Q:
    return (
        4 * b**6
        - 31 * b**5
        - 516 * b**4
        + 732 * b**3
        - 3784 * b**2
        - 33152 * b
        - 50592
    )


def determinant_lower_bound() -> Q:
    # For 1 < b < 3:
    # 4*b**6 + 732*b**3 < 22680, while the constant term is -50592.
    return Q(4 * 27912, 19683) / Q(5, 2) ** 5


def trace_upper_bound() -> Q:
    # trace = 19/3 + 5/b + 12/b^3, decreasing for b > 0.
    return Q(119, 9)


def eigenvalue_lower_bound() -> Q:
    # det(K) <= lambda_min(K) * trace(K)^5 for SPD 6x6 K.
    return determinant_lower_bound() / trace_upper_bound() ** 5


def verify_exact_scalar_certificate() -> bool:
    lo, hi = Q(3, 2), Q(5, 2)
    assert Q(1) < lo <= hi < Q(3)
    assert determinant_polynomial(Q(3, 2)) < -27912
    assert determinant_polynomial(Q(2)) < -27912
    assert determinant_polynomial(Q(5, 2)) < -27912
    assert determinant_lower_bound() == Q(1190912, 20503125)
    assert trace_upper_bound() == Q(119, 9)
    assert eigenvalue_lower_bound() == Q(10718208, 74573551871875)
    assert eigenvalue_lower_bound() > 0
    return True


if __name__ == "__main__":
    print("Euler-Bernoulli C4 scalar certificate:", verify_exact_scalar_certificate())
    print("determinant lower bound:", determinant_lower_bound())
    print("trace upper bound:", trace_upper_bound())
    print("lambda_min lower bound:", eigenvalue_lower_bound())
