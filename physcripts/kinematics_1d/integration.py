"""Finding velocity and displacement from acceleration (ch. 3.6).

Acceleration may be supplied as a constant, as piecewise-constant segments, or
as tabulated samples (trapezoidal integration with linear interpolation).
Initial conditions (``v0``, ``x0`` — or a reference point for backward
integration) are required; missing ones raise
:class:`~physcripts.errors.InsufficientDataError`.
"""


from __future__ import annotations

from dataclasses import dataclass

from ..errors import InsufficientDataError, PhyscriptsError
from ..units import Q_, ureg


@dataclass(frozen=True)
class Motion:
    """A 1D motion: callables ``v(t)`` and ``x(t)`` taking time Quantities."""

    v: object
    x: object

    def velocity_at(self, t):
        return self.v(t)

    def position_at(self, t):
        return self.x(t)


def _require_initial_conditions(v0, x0):
    missing = [name for name, val in (("v0", v0), ("x0", x0)) if val is None]
    if missing:
        raise InsufficientDataError(
            "integrating acceleration requires initial conditions; missing: "
            + ", ".join(missing)
        )


def motion_from_constant_acceleration(a, v0, x0=Q_(0, "m")):
    """Motion under constant acceleration: v(t) = v0 + a t, x(t) = x0 + v0 t + a t^2/2."""
    _require_initial_conditions(v0, x0)
    a_q = Q_(a)
    v0_q = Q_(v0)
    x0_q = Q_(x0)

    def v(t):
        return v0_q + a_q * Q_(t).to("s")

    def x(t):
        ts = Q_(t).to("s")
        return x0_q + v0_q * ts + a_q * ts**2 / 2

    return Motion(v=v, x=x)


def motion_from_acceleration_segments(segments, v0, x0=Q_(0, "m")):
    """Motion under piecewise-constant acceleration.

    ``segments`` is a list of ``(a, t_start, t_end)`` with contiguous,
    non-overlapping, increasing time intervals. Evaluating outside the covered
    time range raises :class:`PhyscriptsError`.
    """
    _require_initial_conditions(v0, x0)
    v0_q = Q_(v0)
    x0_q = Q_(x0)
    segs = _normalized_segments(segments)

    def _locate(t_s):
        for i, (a_s, ts_start, ts_end) in enumerate(segs):
            if ts_start <= t_s <= ts_end:
                return i, t_s - ts_start
        raise PhyscriptsError(
            f"t = {t_s} s is outside the covered time range "
            f"[{segs[0][1]}, {segs[-1][2]}] s"
        )

    def _cum(i, dt_s):
        """(v, x) after ``dt_s`` into segment ``i``, starting from the
        segment's initial state."""
        a_s, _, _ = segs[i]
        v_start = _v_at_segment_start(i)
        return v_start + a_s * dt_s, _x_offset(i) + v_start * dt_s + a_s * dt_s**2 / 2

    def _v_at_segment_start(i):
        val = v0_q.to("m/s").magnitude
        for j in range(i):
            val += segs[j][0] * (segs[j][2] - segs[j][1])
        return val

    def _x_offset(i):
        val = 0.0
        v_start = v0_q.to("m/s").magnitude
        for j in range(i):
            dur = segs[j][2] - segs[j][1]
            val += v_start * dur + segs[j][0] * dur**2 / 2
            v_start += segs[j][0] * dur
        return val

    def v(t):
        i, dt = _locate(Q_(t).to("s").magnitude)
        return Q_(_cum(i, dt)[0], "m/s")

    def x(t):
        i, dt = _locate(Q_(t).to("s").magnitude)
        return Q_(x0_q.to("m").magnitude + _cum(i, dt)[1], "m")

    return Motion(v=v, x=x)


def velocity_from_acceleration_segments(segments, t_ref, v_ref):
    """Velocity under piecewise-constant acceleration, anchored at a known
    ``(t_ref, v_ref)`` point (useful for backward integration, e.g. a body at
    rest at a known final time).

    Returns a velocity callable ``v(t)``.
    """
    segs = _normalized_segments(segments)
    t_ref_s = Q_(t_ref).to("s").magnitude
    if t_ref_s < segs[0][1] - 1e-9 or t_ref_s > segs[-1][2] + 1e-9:
        raise PhyscriptsError("reference time lies outside the covered time range")
    v0_s = Q_(v_ref).to("m/s").magnitude
    for a_s, ts, te in segs:
        if t_ref_s <= te:
            v0_s -= a_s * (t_ref_s - ts)
            break
        v0_s -= a_s * (te - ts)
    motion = motion_from_acceleration_segments(
        segments, Q_(v0_s, "m/s"), Q_(0, "m")
    )
    return motion.v


def _normalized_segments(segments):
    if not segments:
        raise PhyscriptsError("at least one acceleration segment is required")
    norm = []
    for a, t_start, t_end in segments:
        a_s = Q_(a).to("m/s**2").magnitude
        ts = Q_(t_start).to("s").magnitude
        te = Q_(t_end).to("s").magnitude
        if te <= ts:
            raise PhyscriptsError(
                f"segment end must be after its start; got [{ts}, {te}] s"
            )
        norm.append((a_s, ts, te))
    norm.sort(key=lambda s: s[1])
    for (a1, s1, e1), (a2, s2, e2) in zip(norm, norm[1:]):
        if abs(s2 - e1) > 1e-9:
            raise PhyscriptsError(
                f"acceleration segments must be contiguous; gap/overlap "
                f"between {e1} s and {s2} s"
            )
    return norm


def position_from_velocity_samples(times, velocities, x0=Q_(0, "m")):
    """Position by integrating tabulated velocity samples.

    ``times`` and ``velocities`` are equally meaningful iterables of Quantities
    (strictly increasing times); the velocity is interpolated linearly between
    samples and the integral is trapezoidal. Returns a position callable
    ``x(t)``; evaluating outside the sampled range raises
    :class:`PhyscriptsError`.
    """
    x0_q = Q_(x0)
    pts = _sorted_points(times, velocities)
    cum = [0.0]
    for (t1, v1), (t2, v2) in zip(pts, pts[1:]):
        cum.append(cum[-1] + (v1 + v2) / 2 * (t2 - t1))

    def x(t):
        ts = Q_(t).to("s").magnitude
        if ts < pts[0][0] - 1e-9 or ts > pts[-1][0] + 1e-9:
            raise PhyscriptsError(
                f"t = {ts} s is outside the sampled range "
                f"[{pts[0][0]}, {pts[-1][0]}] s"
            )
        total = x0_q.to("m").magnitude
        for i, ((t1, _), (t2, _)) in enumerate(zip(pts, pts[1:])):
            if ts <= t2 + 1e-9:
                frac_v = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * (
                    (ts - t1) / (t2 - t1)
                )
                cum_at = cum[i] + (pts[i][1] + frac_v) / 2 * (ts - t1)
                return Q_(total + cum_at, "m")
        return Q_(total + cum[-1], "m")

    return x


def velocity_from_acceleration_samples(times, accelerations, t_ref, v_ref):
    """Velocity by integrating tabulated acceleration samples, anchored at a
    known ``(t_ref, v_ref)`` point (useful for backward integration, e.g. a
    body at rest at a known final time).

    Returns a velocity callable ``v(t)``; evaluating outside the sampled range
    raises :class:`PhyscriptsError`.
    """
    pts = _sorted_points(times, accelerations)
    t_ref_s = Q_(t_ref).to("s").magnitude
    v_ref_s = Q_(v_ref).to("m/s").magnitude
    if t_ref_s < pts[0][0] - 1e-9 or t_ref_s > pts[-1][0] + 1e-9:
        raise PhyscriptsError("reference time lies outside the sampled range")

    # Cumulative integral of a(t) from the first sample, and the offset so the
    # anchor point matches v_ref.
    def integral(t_from, t_to):
        sign = 1.0 if t_to >= t_from else -1.0
        lo, hi = (t_from, t_to) if t_to >= t_from else (t_to, t_from)
        total = 0.0
        for (t1, a1), (t2, a2) in zip(pts, pts[1:]):
            lo_c, hi_c = max(lo, t1), min(hi, t2)
            if hi_c <= lo_c:
                continue
            # linear interpolation of a inside the segment
            a_lo = a1 + (a2 - a1) * (lo_c - t1) / (t2 - t1)
            a_hi = a1 + (a2 - a1) * (hi_c - t1) / (t2 - t1)
            total += (a_lo + a_hi) / 2 * (hi_c - lo_c)
        return sign * total

    v_at_ref = integral(pts[0][0], t_ref_s)
    offset = v_ref_s - v_at_ref

    def v(t):
        ts = Q_(t).to("s").magnitude
        if ts < pts[0][0] - 1e-9 or ts > pts[-1][0] + 1e-9:
            raise PhyscriptsError(
                f"t = {ts} s is outside the sampled range "
                f"[{pts[0][0]}, {pts[-1][0]}] s"
            )
        return Q_(offset + integral(pts[0][0], ts), "m/s")

    return v


def _sorted_points(times, values):
    if len(times) != len(values) or len(times) < 2:
        raise PhyscriptsError(
            "samples need at least two (time, value) pairs of equal length"
        )
    pts = sorted(
        (Q_(t).to("s").magnitude, Q_(val).to_base_units().magnitude)
        for t, val in zip(times, values)
    )
    for (t1, _), (t2, _) in zip(pts, pts[1:]):
        if t2 - t1 <= 1e-12:
            raise PhyscriptsError("sample times must be strictly increasing")
    return pts
