"""Finding velocity and displacement from acceleration (ch. 3.6).

Two entry points cover all the chapter's cases:

* :func:`from_acceleration` builds a :class:`Motion` (``v(t)`` and ``x(t)``
  callables) from a constant acceleration or piecewise-constant
  ``(a, t_start, t_end)`` segments, given either initial conditions
  (``v0``, ``x0``) or a known velocity anchor ``(t_ref, v_ref)`` for backward
  integration.
* :func:`from_samples` builds a callable from tabulated samples: velocity
  samples give ``x(t)`` (trapezoidal, linear interpolation — the scripted
  version of reading a v–t graph), acceleration samples give ``v(t)`` anchored
  at a known point.

Missing initial conditions or anchors raise
:class:`~physcripts.errors.InsufficientDataError`.
"""


from __future__ import annotations

from dataclasses import dataclass

from ..errors import InsufficientDataError, PhyscriptsError
from ..units import Q_, q, ureg


@dataclass(frozen=True)
class Motion:
    """A 1D motion: callables ``v(t)`` and ``x(t)`` taking time Quantities."""

    v: object
    x: object

    def velocity_at(self, t):
        return self.v(t)

    def position_at(self, t):
        return self.x(t)


def _is_segments(a):
    return isinstance(a, (list, tuple))


def _motion_from_constant(a_q, v0_q, x0_q):
    def v(t):
        return v0_q + a_q * q(t).to("s")

    def x(t):
        ts = q(t).to("s")
        return x0_q + v0_q * ts + a_q * ts**2 / 2

    return Motion(v=v, x=x)


def _motion_from_segments(segs, v0_q, x0_q):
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
        i, dt = _locate(q(t).to("s").magnitude)
        return Q_(_cum(i, dt)[0], "m/s")

    def x(t):
        i, dt = _locate(q(t).to("s").magnitude)
        return Q_(x0_q.to("m").magnitude + _cum(i, dt)[1], "m")

    return Motion(v=v, x=x)


def _require(x0):
    return q(x0) if x0 is not None else Q_(0, "m")


def from_acceleration(a, v0=None, x0=None, *, t_ref=None, v_ref=None):
    """Motion from a given acceleration, as a :class:`Motion` with ``v(t)``
    and ``x(t)`` callables.

    ``a`` is either a constant acceleration Quantity or a list of contiguous
    ``(a, t_start, t_end)`` segments. The initial state comes from either

    * ``v0`` (and ``x0``, defaulting to 0 m) — forward integration, or
    * an anchor ``t_ref``/``v_ref`` where the velocity is known — which also
      allows backward integration (e.g. a body at rest at a known final time);
      ``x0`` still defaults to 0 m.

    Giving both ``v0`` and an anchor raises :class:`PhyscriptsError`.
    """
    anchored = t_ref is not None or v_ref is not None
    if anchored and (t_ref is None or v_ref is None):
        raise PhyscriptsError(
            "anchoring requires both t_ref and v_ref"
        )
    if anchored and v0 is not None:
        raise PhyscriptsError(
            "give either initial conditions (v0) or an anchor (t_ref, v_ref), "
            "not both"
        )
    x0_q = _require(x0)

    if _is_segments(a):
        segs = _normalized_segments(a)
        if anchored:
            t_ref_s = q(t_ref).to("s").magnitude
            if t_ref_s < segs[0][1] - 1e-9 or t_ref_s > segs[-1][2] + 1e-9:
                raise PhyscriptsError(
                    "reference time lies outside the covered time range"
                )
            v0_s = q(v_ref).to("m/s").magnitude
            for a_s, ts, te in segs:
                if t_ref_s <= te:
                    v0_s -= a_s * (t_ref_s - ts)
                    break
                v0_s -= a_s * (te - ts)
            v0_q = Q_(v0_s, "m/s")
        else:
            _require_v0(v0)
            v0_q = q(v0)
        return _motion_from_segments(segs, v0_q, x0_q)

    a_q = q(a)
    if anchored:
        v0_q = q(v_ref) - a_q * q(t_ref).to("s")
    else:
        _require_v0(v0)
        v0_q = q(v0)
    return _motion_from_constant(a_q, v0_q, x0_q)


def from_samples(times, values, x0=None, *, t_ref=None, v_ref=None):
    """Callable from tabulated samples, dispatched on the sample dimension.

    * velocity samples (``[length]/[time]``): returns a position callable
      ``x(t)`` — trapezoidal integration with linear interpolation between
      samples; ``x0`` defaults to 0 m.
    * acceleration samples (``[length]/[time]**2``): returns a velocity
      callable ``v(t)``, anchored at the known point ``(t_ref, v_ref)``
      (useful for backward integration, e.g. a car at rest at a known final
      time).

    Evaluating outside the sampled range raises :class:`PhyscriptsError`.
    """
    if not len(values):
        raise PhyscriptsError("at least one sample is required")
    first = q(values[0])
    if first.check("[length]/[time]"):
        if t_ref is not None or v_ref is not None:
            raise PhyscriptsError(
                "an anchor (t_ref, v_ref) only applies to acceleration samples"
            )
        return _position_from_velocity_samples(times, values, _require(x0))
    if first.check("[length]/[time]**2"):
        if x0 is not None:
            raise PhyscriptsError(
                "x0 only applies to velocity samples; integrating acceleration "
                "samples needs an anchor (t_ref, v_ref) instead"
            )
        if t_ref is None or v_ref is None:
            raise InsufficientDataError(
                "integrating acceleration samples requires a known velocity "
                "anchor; missing: t_ref, v_ref"
            )
        return _velocity_from_acceleration_samples(
            times, values, q(t_ref), q(v_ref)
        )
    raise PhyscriptsError(
        f"samples must be velocities or accelerations, got units {first.units}"
    )


def _require_v0(v0):
    if v0 is None:
        raise InsufficientDataError(
            "integrating acceleration requires the initial velocity v0 "
            "(or a known velocity anchor t_ref/v_ref)"
        )


def _normalized_segments(segments):
    if not segments:
        raise PhyscriptsError("at least one acceleration segment is required")
    norm = []
    for a, t_start, t_end in segments:
        a_s = q(a).to("m/s**2").magnitude
        ts = q(t_start).to("s").magnitude
        te = q(t_end).to("s").magnitude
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


def _position_from_velocity_samples(times, velocities, x0_q):
    pts = _sorted_points(times, velocities)
    cum = [0.0]
    for (t1, v1), (t2, v2) in zip(pts, pts[1:]):
        cum.append(cum[-1] + (v1 + v2) / 2 * (t2 - t1))

    def x(t):
        ts = q(t).to("s").magnitude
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


def _velocity_from_acceleration_samples(times, accelerations, t_ref_q, v_ref_q):
    pts = _sorted_points(times, accelerations)
    t_ref_s = t_ref_q.to("s").magnitude
    v_ref_s = v_ref_q.to("m/s").magnitude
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
        ts = q(t).to("s").magnitude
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
        (q(t).to("s").magnitude, q(val).to_base_units().magnitude)
        for t, val in zip(times, values)
    )
    for (t1, _), (t2, _) in zip(pts, pts[1:]):
        if t2 - t1 <= 1e-12:
            raise PhyscriptsError("sample times must be strictly increasing")
    return pts
