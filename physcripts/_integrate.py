"""Small adaptive Simpson integrator shared by physics calculations."""

from .errors import PhyscriptsError


def adaptive_simpson(
    func,
    a,
    b,
    *,
    tolerance=1e-9,
    max_depth=20,
    nonconvergence_message=None,
):
    """Integrate a real-valued callable over the numeric interval [a, b].

    The integrator is deliberately local to the package: no network, SciPy, or
    additional runtime dependency is needed. A non-convergent integral raises
    instead of returning an unreliable answer.
    """
    if a == b:
        return 0.0
    sign = 1.0
    if b < a:
        a, b = b, a
        sign = -1.0

    def simpson(left, right, f_left, f_mid, f_right):
        return (right - left) * (f_left + 4 * f_mid + f_right) / 6

    middle = (a + b) / 2
    fa, fm, fb = func(a), func(middle), func(b)
    whole = simpson(a, b, fa, fm, fb)

    def integrate(left, right, f_left, f_mid, f_right, estimate, depth):
        mid = (left + right) / 2
        left_mid = (left + mid) / 2
        right_mid = (mid + right) / 2
        f_left_mid = func(left_mid)
        f_right_mid = func(right_mid)
        left_estimate = simpson(left, mid, f_left, f_left_mid, f_mid)
        right_estimate = simpson(mid, right, f_mid, f_right_mid, f_right)
        refined = left_estimate + right_estimate
        delta = refined - estimate
        scale = max(1.0, abs(estimate))
        if abs(delta) <= 15 * tolerance * scale:
            return refined + delta / 15
        if depth <= 0:
            raise PhyscriptsError(
                nonconvergence_message
                or "numerical integration did not converge; check the supplied function"
            )
        return integrate(
            left, mid, f_left, f_left_mid, f_mid, left_estimate, depth - 1
        ) + integrate(
            mid, right, f_mid, f_right_mid, f_right, right_estimate, depth - 1
        )

    return sign * integrate(a, b, fa, fm, fb, whole, max_depth)
