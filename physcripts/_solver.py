"""Internal helpers for small, unit-aware equation systems.

The public physics modules use this module when a relation can determine an
unknown from several different combinations of inputs. It intentionally does
not try to be a general computer-algebra system: it solves the supplied
system, requires a complete numerical assignment, and verifies every equation
again before returning an answer.
"""

from __future__ import annotations

import itertools
import math

import sympy as sp

from .errors import (
    InconsistentDataError,
    InsufficientDataError,
    PhyscriptsError,
    UnreachableError,
)
from .units import q, ureg

_REL_TOL = 1e-7
_ABS_TOL = 1e-9


def _as_si(name, value, unit, dimensionless):
    quantity = q(value)
    if dimensionless:
        quantity = quantity.to_base_units()
        if quantity.units != ureg.dimensionless:
            raise PhyscriptsError(f"{name} must be dimensionless, got {quantity:~P}")
        return float(quantity.magnitude)
    try:
        return float(quantity.to(unit).magnitude)
    except Exception as exc:
        raise PhyscriptsError(f"{name} must have units of {unit}, got {quantity:~P}") from exc


def _check_physical(name, value, positive, nonnegative):
    if name in positive and value <= 0:
        raise PhyscriptsError(f"{name} must be positive, got {value:g} in SI units")
    if name in nonnegative and value < 0:
        raise PhyscriptsError(f"{name} must be nonnegative, got {value:g} in SI units")


def _close(left, right):
    scale = max(abs(left), abs(right), 1.0)
    return math.isclose(left, right, rel_tol=_REL_TOL, abs_tol=_ABS_TOL * scale)


def _equation_value(equation, values, symbols):
    substitutions = {symbols[name]: value for name, value in values.items()}
    difference = equation.lhs.subs(substitutions) - equation.rhs.subs(substitutions)
    return float(sp.N(difference))


def _requirements_text(requirements):
    if not requirements:
        return ""
    return " Usable input combinations: " + "; ".join(requirements) + "."


def solve_system(
    equations,
    names,
    given,
    *,
    units,
    dimensionless=(),
    positive=(),
    nonnegative=(),
    requirements=(),
    defaults=None,
    propagate_only=False,
):
    """Solve a small system and return complete numerical assignments.

    ``equations`` is a callable receiving a mapping of SymPy symbols and
    returning a sequence of ``Eq`` objects. ``names`` is the ordered set of
    variables, ``given`` contains supplied raw values, and ``units`` maps names
    to pint-compatible units. Dimensionless variables are listed in
    ``dimensionless``.

    A result is returned only when all variables have numerical values and
    every supplied and derived value satisfies the physical constraints. If
    input is underdetermined, ``InsufficientDataError`` lists the missing names
    and requirement descriptions. Extra, contradictory input raises
    ``InconsistentDataError``.

    ``defaults`` is an optional mapping of raw values. Defaults are tried only
    after solving without them has proved underdetermined; a solution that
    infers an omitted value is preferred over silently replacing it with a
    default.

    When ``propagate_only=True``, equations are resolved one unknown at a
    time instead of calling a whole-system symbolic solver. This is useful for
    exponential motion equations, where a single-equation solve is both faster
    and more reliable.
    """
    names = tuple(names)
    dimensionless = frozenset(dimensionless)
    positive = frozenset(positive)
    nonnegative = frozenset(nonnegative)
    defaults = defaults or {}
    unknown_defaults = set(defaults) - set(names)
    if unknown_defaults:
        raise ValueError(f"defaults contain unknown variables: {unknown_defaults}")

    symbols = {name: sp.Symbol(name, real=True) for name in names}
    equations = tuple(equations(symbols))

    def convert(raw):
        result = {}
        for name, value in raw.items():
            if name not in names:
                raise PhyscriptsError(f"unknown variable {name!r}")
            number = _as_si(name, value, units.get(name), name in dimensionless)
            _check_physical(name, number, positive, nonnegative)
            result[name] = number
        return result

    given = convert(given)

    def propagate(raw_given):
        """Resolve one unknown per equation, without a whole-system solve."""
        candidates = [dict(raw_given)]
        infeasible = False
        contradicted = False
        parametric = False

        # Every productive pass assigns at least one previously unknown
        # variable, so this loop is bounded by the number of variables.
        for _ in range(len(names) + 1):
            next_candidates = []
            progress = False
            for candidate in candidates:
                symbol_candidate = {
                    symbols[name]: value for name, value in candidate.items()
                }
                assigned = False
                for equation in equations:
                    missing = [
                        name
                        for name in names
                        if name not in candidate
                        and symbols[name] in equation.free_symbols
                    ]
                    if len(missing) > 1:
                        continue
                    if not missing:
                        if not _close(
                            _equation_value(equation, candidate, symbols), 0.0
                        ):
                            contradicted = True
                        continue

                    name = missing[0]
                    try:
                        raw_solutions = sp.solve(
                            [equation.subs(symbol_candidate)],
                            [symbols[name]],
                            dict=True,
                        )
                    except Exception:
                        contradicted = True
                        continue

                    if not raw_solutions:
                        # With every other dependency known, no root means the
                        # requested state is unreachable (or physically
                        # infeasible), not merely missing another input.
                        infeasible = True
                        continue

                    valid = []
                    for solution in raw_solutions:
                        if symbols[name] not in solution:
                            parametric = True
                            continue
                        if solution[symbols[name]].free_symbols:
                            parametric = True
                            continue
                        fork = dict(candidate)
                        try:
                            value = sp.N(solution[symbols[name]])
                            if value.is_real is False:
                                raise ValueError("non-real solution")
                            fork[name] = float(value)
                            for variable, number in fork.items():
                                _check_physical(
                                    variable, number, positive, nonnegative
                                )
                        except (PhyscriptsError, TypeError, ValueError, OverflowError):
                            infeasible = True
                            continue
                        if not _close(
                            _equation_value(equation, fork, symbols), 0.0
                        ):
                            contradicted = True
                            continue
                        valid.append(fork)

                    if valid:
                        next_candidates.extend(valid)
                        assigned = True
                        progress = True
                        break
                    # If this equation has no valid root, another equation may
                    # still determine a different unknown. Leave this branch
                    # intact and let the next pass re-check all equations.

                if not assigned:
                    next_candidates.append(candidate)
                if len(next_candidates) > 128:
                    # Fail rather than allowing a pathological root fork to
                    # consume notebook resources.
                    parametric = True
                    next_candidates = next_candidates[:128]

            # Remove duplicate branches while preserving their order.
            unique = []
            for candidate in next_candidates:
                if not any(
                    all(name in candidate and name in old and _close(candidate[name], old[name]) for name in names)
                    for old in unique
                ):
                    unique.append(candidate)
            candidates = unique
            if not progress:
                break

        complete = []
        underdetermined = parametric
        for candidate in candidates:
            if any(name not in candidate for name in names):
                underdetermined = True
                continue
            if all(
                _close(_equation_value(equation, candidate, symbols), 0.0)
                for equation in equations
            ):
                if not any(
                    all(_close(candidate[name], old[name]) for name in names)
                    for old in complete
                ):
                    complete.append(candidate)
            else:
                contradicted = True
        return complete, infeasible, underdetermined and not complete, contradicted

    def attempt(raw_given):
        """Return (candidates, infeasible, underdetermined, contradicted)."""
        if propagate_only:
            return propagate(raw_given)
        unknown_names = [name for name in names if name not in raw_given]
        unknown_symbols = [symbols[name] for name in unknown_names]
        symbol_given = {symbols[name]: value for name, value in raw_given.items()}
        substituted = tuple(eq.subs(symbol_given) for eq in equations)
        if not unknown_names:
            if all(
                _close(_equation_value(eq, raw_given, symbols), 0.0)
                for eq in equations
            ):
                return [dict(raw_given)], False, False, False
            return [], False, False, True

        try:
            raw_solutions = sp.solve(substituted, unknown_symbols, dict=True)
        except Exception:
            # A solver limitation is not permission to invent an answer. The
            # diagnostics below still refuse to return a partial answer.
            return [], False, False, False

        candidates = []
        infeasible = False
        underdetermined = False
        contradicted = False
        for solution in raw_solutions:
            if any(symbols[name] not in solution for name in unknown_names):
                underdetermined = True
                continue
            if any(solution[symbols[name]].free_symbols for name in unknown_names):
                underdetermined = True
                continue
            full = dict(raw_given)
            try:
                for name in unknown_names:
                    value = sp.N(solution[symbols[name]])
                    if value.is_real is False:
                        raise ValueError("non-real solution")
                    full[name] = float(value)
                for name, value in full.items():
                    _check_physical(name, value, positive, nonnegative)
            except (PhyscriptsError, TypeError, ValueError, OverflowError):
                # Quadratic equations often have a negative root alongside a
                # physical positive root. Discard only the infeasible root.
                infeasible = True
                continue
            if not all(
                _close(_equation_value(eq, full, symbols), 0.0) for eq in equations
            ):
                contradicted = True
                continue
            if not any(
                all(_close(full[name], old[name]) for name in names)
                for old in candidates
            ):
                candidates.append(full)
        return candidates, infeasible, underdetermined and not candidates, contradicted

    # First honor every supplied value and infer as much as possible. Only if
    # that is underdetermined do we consider defaults.
    candidates, infeasible, underdetermined, contradicted = attempt(given)
    if candidates:
        return candidates

    default_names = [name for name in defaults if name not in given]
    default_attempts = []
    for count in range(1, len(default_names) + 1):
        default_attempts.extend(itertools.combinations(default_names, count))
    for selected in default_attempts:
        raw_with_defaults = dict(given)
        raw_with_defaults.update(convert({name: defaults[name] for name in selected}))
        candidates, default_infeasible, default_under, default_contradicted = attempt(
            raw_with_defaults
        )
        if candidates:
            return candidates
        infeasible = infeasible or default_infeasible
        underdetermined = underdetermined or default_under
        contradicted = contradicted or default_contradicted

    missing = [name for name in names if name not in given]
    minimum = max(0, len(names) - len(equations))
    if contradicted:
        raise InconsistentDataError(
            "the given data are mutually inconsistent or do not determine "
            "a feasible solution" + _requirements_text(requirements)
        )
    if infeasible:
        raise UnreachableError(
            "the equations have no physically feasible solution for the given data"
            + _requirements_text(requirements)
        )
    if underdetermined or len(given) < minimum:
        raise InsufficientDataError(
            "not enough data to determine a complete solution; still missing: "
            + (", ".join(missing) if missing else "an independent input combination")
            + _requirements_text(requirements)
        )
    raise InconsistentDataError(
        "the given data are mutually inconsistent or do not determine a feasible solution"
        + _requirements_text(requirements)
    )


__all__ = ["solve_system"]
