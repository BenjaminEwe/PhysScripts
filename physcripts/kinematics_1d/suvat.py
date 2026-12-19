"""Constant-acceleration solver (ch. 3.4).

Given any complete subset of ``{x0, x, v0, v, a, t}`` the remaining unknowns
are determined from the constant-acceleration equations of motion

    (E1) v   = v0 + a t
    (E2) x   = x0 + v0 t + a t^2 / 2
    (E3) x   = x0 + v  t - a t^2 / 2
    (E4) x   = x0 + (v0 + v) t / 2
    (E5) v^2 = v0^2 + 2 a (x - x0)

``x0`` defaults to 0 m when not given. Equations that determine an unknown
uniquely are always preferred; only when the unknowns are genuinely ambiguous
(quadratic in ``t`` via E2/E3, or the ± of E5) is the solution set forked into
one solution per root. Inconsistent overdetermined input raises
:class:`InconsistentDataError`; input that does not determine the unknowns
raises :class:`InsufficientDataError` listing what is missing.
"""


from __future__ import annotations

import math
from dataclasses import dataclass

from ..errors import InconsistentDataError, InsufficientDataError, UnreachableError
from ..results import ResultMixin
from ..units import Q_, q, ureg

_KEYS = ("x0", "x", "v0", "v", "a", "t")

_UNITS = {
    "x0": ureg.m,
    "x": ureg.m,
    "v0": ureg.m / ureg.s,
    "v": ureg.m / ureg.s,
    "a": ureg.m / ureg.s**2,
    "t": ureg.s,
}

_REL_TOL = 1e-6
_ABS_TOL = 1e-9


@dataclass(frozen=True)
class Solution(ResultMixin):
    """A complete constant-acceleration motion. All attributes are Quantities."""

    x0: Q_
    x: Q_
    v0: Q_
    v: Q_
    a: Q_
    t: Q_

    @property
    def displacement(self):
        """Signed change of position x - x0."""
        return self.x - self.x0

    @property
    def distance(self):
        """Total distance traveled (accounts for a mid-motion reversal)."""
        dx = self.displacement
        v0 = self.v0.to("m/s").magnitude
        a = self.a.to("m/s**2").magnitude
        t = self.t.to("s").magnitude
        if a == 0 or v0 == 0:
            return abs(dx)
        t_stop = -v0 / a  # time at which v = 0
        if 0 < t_stop < t:
            # The body reverses direction partway through.
            leg1 = v0**2 / (2 * abs(a))
            v1 = v0 + a * t_stop
            leg2 = v1**2 / (2 * abs(a))
            return Q_(leg1 + leg2, "m")
        return abs(dx)


def _to_si(key, value):
    return q(value).to(_UNITS[key]).magnitude


def _close(u, v, scale):
    return abs(u - v) <= _ABS_TOL + _REL_TOL * max(abs(u), abs(v), abs(scale), 1.0)


def _collect(d):
    """Values each equation determines for the unknowns, given knowns ``d``.

    Returns ``(singles, multis)``: two dicts mapping unknown key -> list of
    values. ``singles`` holds uniquely-determined values; ``multis`` holds
    ambiguous values (quadratic roots, ± pairs). Keys already present in ``d``
    are never recomputed, so no spurious errors can arise from them.
    """
    singles = {key: [] for key in _KEYS}
    multis = {key: [] for key in _KEYS}
    x0 = d.get("x0")
    x = d.get("x")
    v0 = d.get("v0")
    v = d.get("v")
    a = d.get("a")
    t = d.get("t")
    dx = x - x0 if (x is not None and x0 is not None) else None
    t_known = t is not None and t != 0

    if "v" not in d:
        if v0 is not None and a is not None and t is not None:
            singles["v"].append(v0 + a * t)
        if v0 is not None and a is not None and dx is not None:
            disc = v0**2 + 2 * a * dx
            if disc < 0:
                raise UnreachableError(
                    "v^2 = v0^2 + 2 a dx is negative: no real solution"
                )
            multis["v"].extend([math.sqrt(disc), -math.sqrt(disc)])

    if "v0" not in d:
        if v is not None and a is not None and t is not None:
            singles["v0"].append(v - a * t)
        if dx is not None and a is not None and t_known:
            singles["v0"].append(dx / t - a * t / 2)
        if dx is not None and v is not None and t_known:
            singles["v0"].append(2 * dx / t - v)
        if v is not None and a is not None and dx is not None:
            disc = v**2 - 2 * a * dx
            if disc < 0:
                raise UnreachableError(
                    "v0^2 = v^2 - 2 a dx is negative: no real solution"
                )
            multis["v0"].extend([math.sqrt(disc), -math.sqrt(disc)])

    if "a" not in d:
        if v is not None and v0 is not None and t_known:
            singles["a"].append((v - v0) / t)
        if v is not None and v0 is not None and dx not in (None, 0):
            singles["a"].append((v**2 - v0**2) / (2 * dx))
        if dx is not None and v0 is not None and t_known:
            singles["a"].append(2 * (dx - v0 * t) / t**2)
        if dx is not None and v is not None and t_known:
            singles["a"].append(2 * (v * t - dx) / t**2)

    if "t" not in d:
        if v is not None and v0 is not None and a not in (None, 0):
            singles["t"].append((v - v0) / a)
        if dx is not None and v0 is not None and v is not None and (v0 + v) != 0:
            singles["t"].append(2 * dx / (v0 + v))
        if dx is not None and v0 is not None and a is not None:
            if a == 0:
                if v0 != 0:
                    singles["t"].append(dx / v0)
            else:
                disc = v0**2 + 2 * a * dx
                if disc < 0:
                    raise UnreachableError(
                        "the trajectory never reaches the requested position: "
                        "no real solution for t"
                    )
                r = math.sqrt(disc)
                multis["t"].extend([(-v0 + r) / a, (-v0 - r) / a])
        if dx is not None and v is not None and a is not None:
            if a == 0:
                if v != 0:
                    singles["t"].append(dx / v)
            else:
                disc = v**2 - 2 * a * dx
                if disc < 0:
                    raise UnreachableError(
                        "the trajectory never reaches the requested position: "
                        "no real solution for t"
                    )
                r = math.sqrt(disc)
                multis["t"].extend([(v + r) / a, (v - r) / a])

    if "x" not in d:
        if x0 is not None and v0 is not None and a is not None and t is not None:
            singles["x"].append(x0 + v0 * t + a * t**2 / 2)
        if x0 is not None and v is not None and a is not None and t is not None:
            singles["x"].append(x0 + v * t - a * t**2 / 2)
        if x0 is not None and v0 is not None and v is not None and t is not None:
            singles["x"].append(x0 + (v0 + v) * t / 2)
        if x0 is not None and v0 is not None and v is not None and a not in (None, 0):
            singles["x"].append(x0 + (v**2 - v0**2) / (2 * a))

    return singles, multis


def _verify(d):
    """Check a complete assignment against every equation; raise on mismatch."""
    scale = max(abs(d[k]) for k in _KEYS)
    x0, x, v0, v, a, t = (d[k] for k in _KEYS)
    dx = x - x0
    checks = [
        (v, v0 + a * t),
        (dx, v0 * t + a * t**2 / 2),
        (dx, v * t - a * t**2 / 2),
        (dx, (v0 + v) * t / 2),
        (v**2, v0**2 + 2 * a * dx),
    ]
    for got, want in checks:
        if not _close(got, want, scale):
            raise InconsistentDataError(
                "the given data are mutually inconsistent: the data imply "
                f"{got:.6g} where the equations of motion require {want:.6g} "
                "(SI base units)"
            )


def _dedupe(values, scale):
    uniq = []
    for val in values:
        if not any(_close(val, u, scale) for u in uniq):
            uniq.append(val)
    return uniq


def solve(x0=None, x=None, v0=None, v=None, a=None, t=None, *, all_roots=False):
    """Solve the constant-acceleration equations of motion.

    Any subset of the six quantities may be given (as pint Quantities with any
    compatible units); ``x0`` defaults to 0 m. Returns a :class:`Solution`,
    or a list of Solutions when the unknowns are quadratic in time (or
    ``all_roots=True``).
    """
    given = {}
    for key, val in (("x0", x0), ("x", x), ("v0", v0), ("v", v), ("a", a), ("t", t)):
        if val is not None:
            given[key] = _to_si(key, val)
    if "x0" not in given:
        given["x0"] = 0.0

    candidates = [dict(given)]
    while True:
        progress = False
        next_candidates = []
        for cand in candidates:
            scale = max((abs(val) for val in cand.values()), default=1.0)
            singles, multis = _collect(cand)
            assigned = False
            for key in _KEYS:
                if key in cand or not singles[key]:
                    continue
                uniq = _dedupe(singles[key], scale)
                if len(uniq) > 1:
                    raise InconsistentDataError(
                        f"the given data determine {key} inconsistently: "
                        f"{uniq} (SI base units)"
                    )
                cand[key] = uniq[0]
                assigned = True
            if assigned:
                next_candidates.append(cand)
                progress = True
                continue
            forked = False
            for key in _KEYS:
                if key in cand or not multis[key]:
                    continue
                uniq = _dedupe(multis[key], scale)
                if not uniq:
                    continue
                for val in uniq:
                    fork = dict(cand)
                    fork[key] = val
                    next_candidates.append(fork)
                forked = True
                progress = True
                break
            if not forked:
                next_candidates.append(cand)
        candidates = next_candidates
        if not progress:
            break

    for cand in candidates:
        missing = [key for key in _KEYS if key not in cand]
        if missing:
            raise InsufficientDataError(
                "not enough data to determine the motion; still missing: "
                + ", ".join(sorted(missing))
            )
        _verify(cand)

    solutions = [
        Solution(**{key: Q_(cand[key], _UNITS[key]) for key in _KEYS})
        for cand in candidates
    ]
    solutions.sort(key=lambda s: (s.t.magnitude, s.v0.magnitude))
    if len(solutions) == 1 and not all_roots:
        return solutions[0]
    return solutions
