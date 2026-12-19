"""The acceleration vector and its tangential/radial decomposition (ch. 4.2)."""


from ..errors import ZeroIntervalError
from ..results import ResultTable
from ..units import Q_, q
from . import vectors
from ..kinematics_1d import instantaneous as _inst1d


def average_acceleration(v1, v2, t1, t2):
    """Average acceleration vector between velocity ``v1`` (at ``t1``) and
    velocity ``v2`` (at ``t2``): Δv/Δt. Raises
    :class:`~physcripts.errors.ZeroIntervalError` when t2 = t1."""
    dt = q(t2) - q(t1)
    if dt.magnitude <= 0:
        raise ZeroIntervalError(
            f"elapsed time must be positive, got {dt:~P}"
        )
    return tuple(c / dt for c in vectors.subtract(v2, v1))


def instantaneous_acceleration(expr_x, expr_y, t, expr_z=None):
    """Instantaneous acceleration vector of a parametric velocity at time
    ``t``. Expressions have the same format as
    :func:`~physcripts.kinematics_2d.displacement.instantaneous_velocity`."""
    comps = [
        _inst1d.acceleration(_inst1d.from_expression(e), t)
        for e in (expr_x, expr_y)
    ]
    if expr_z is not None:
        comps.append(_inst1d.acceleration(_inst1d.from_expression(expr_z), t))
    return vectors._as_vector(comps, "acceleration vector")


def decompose(velocity, acceleration):
    """Decompose an acceleration into tangential and radial (centripetal)
    components relative to the current velocity.

    Returns a dict with keys ``"tangential"`` and ``"radial"`` (vectors,
    a_t = (a·v̂)v̂ and a_c = a − a_t) and ``"tangential_magnitude"`` /
    ``"radial_magnitude"`` (their magnitudes).
    """
    v, a = vectors.check_same_length(velocity, acceleration)
    speed = vectors.magnitude(v)
    if speed.magnitude == 0:
        raise ZeroIntervalError(
            "the tangential/radial split is undefined for zero velocity"
        )
    vhat = tuple(c / speed for c in v)
    a_par = sum((ac * vh for ac, vh in zip(a, vhat)), Q_(0, a[0].units))
    tangential = tuple(vh * a_par for vh in vhat)
    radial = tuple(ac - t for ac, t in zip(a, tangential))
    return ResultTable({
        "tangential": tangential,
        "radial": radial,
        "tangential_magnitude": vectors.magnitude(tangential),
        "radial_magnitude": vectors.magnitude(radial),
    })
