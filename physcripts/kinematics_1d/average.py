"""Average velocity and average speed (ch. 3.1)."""


from ..errors import ZeroIntervalError
from ..units import Q_


def _elapsed_time(t_start, t_end):
    dt = Q_(t_end) - Q_(t_start)
    if dt.magnitude <= 0:
        raise ZeroIntervalError(
            f"elapsed time must be positive, got {dt:~P} "
            "(no answer is better than a wrong answer)"
        )
    return dt


def average_velocity(x_start, x_end, t_start, t_end):
    """Average velocity over an interval: displacement / elapsed time.

    Signed; the sign gives the direction of motion.
    """
    dt = _elapsed_time(t_start, t_end)
    return (Q_(x_end) - Q_(x_start)) / dt


def average_speed(distance, elapsed_time):
    """Average speed: distance traveled / elapsed time (always positive)."""
    dt = _elapsed_time(0, elapsed_time)
    d = abs(Q_(distance))
    if d.magnitude == 0 and dt.magnitude == 0:
        raise ZeroIntervalError("elapsed time must be positive")
    return d / dt
