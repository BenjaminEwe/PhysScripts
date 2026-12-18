"""Mass and weight (ch. 5.4).

Weight is the gravitational force on a mass, $w = m g$, with a
location-dependent $g$ (default $g = 9.81 \\\\mathrm{m/s^2}$, Earth; pass
``g`` explicitly for other locations, e.g. the Moon). Mass is intrinsic and
does not vary with location.

The apparent weight is what a scale reads for a mass with a vertical
acceleration ``a`` (positive upward): $N = m (g + a)$; in free fall
(``a = -g``) it is zero, and for ``a < -g`` the object would leave the
surface, which is rejected.
"""

from ..errors import PhyscriptsError
from ..units import Q_, q
from ._validate import in_unit, nonnegative, positive

DEFAULT_G = Q_(9.81, "m/s**2")


def _g(g):
    """The gravitational acceleration to use: the default unless given."""
    if g is None:
        return DEFAULT_G
    return positive(g, "g")


def weight(mass, g=None):
    """Weight of a mass in gravity ``g``: $w = m g$."""
    m = positive(mass, "mass")
    return m * _g(g)


def mass_from_weight(weight, g=None):
    """Mass from a measured weight: $m = w / g$."""
    w = nonnegative(weight, "weight")
    return w / _g(g)


def lifting_force(weight, acceleration, g=None):
    """Upward applied force that lifts an object of the given ``weight``
    with an upward acceleration ``a``: $F = w + m a$ with $m = w/g$
    (Example 5.8). A downward acceleration is allowed (lowering the
    object); if the required force would have to pull downward, an error is
    raised."""
    w = positive(weight, "weight")
    m = w / _g(g)
    a = in_unit(acceleration, "m/s**2", "acceleration")
    applied = w + m * a
    if applied.magnitude < 0:
        raise PhyscriptsError(
            f"lifting an object of weight {w:~P} with acceleration "
            f"{a:~P} would require a downward pull of {-applied:~P}; "
            "the required force does not exist as a push or pull from above"
        )
    return applied


def acceleration_from_lifting(weight, applied_force, g=None):
    """Vertical acceleration produced by an upward applied force on an
    object of the given ``weight``: $a = (F - w)/m$ with $m = w/g$
    (Check Your Understanding 5.6). Negative results mean the object is
    being lowered."""
    w = positive(weight, "weight")
    f = q(applied_force)
    m = w / _g(g)
    return (f - w).to_base_units() / m


def apparent_weight(mass, acceleration, g=None):
    """What a scale reads for a mass ``m`` with vertical acceleration ``a``
    (positive upward): $N = m (g + a)$. Free fall (``a = -g``) gives zero;
    ``a < -g`` would mean the object leaves the surface and is rejected."""
    m = positive(mass, "mass")
    g_q = _g(g)
    a = in_unit(acceleration, "m/s**2", "acceleration")
    normal = m * (g_q + a)
    if normal.magnitude < 0:
        raise PhyscriptsError(
            f"with acceleration {a:~P} the object would leave the surface "
            f"(required normal force {normal:~P} is negative)"
        )
    return normal
