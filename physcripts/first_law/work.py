"""Work done in thermodynamic processes (ch. 3.2, 3.4).

In thermodynamics, work done *by* a gas during expansion is
``W = ∫ P dV``.  For a constant-pressure process this reduces to
``W = P ΔV``.  Work done *on* the gas is the negative of this.
"""

from __future__ import annotations

from .._integrate import adaptive_simpson
from ..errors import PhyscriptsError
from ..units import Q_
from ._validate import quantity


def constant_pressure_work(pressure, initial_volume, final_volume):
    r"""Return work done *by* a gas at constant pressure: $W = P\Delta V$.

    Positive when the gas expands ($V_f > V_i$), negative when compressed.
    """
    p = quantity(pressure, "Pa", "pressure", positive=True)
    vi = quantity(initial_volume, "m**3", "initial_volume", positive=True)
    vf = quantity(final_volume, "m**3", "final_volume", positive=True)
    return (p * (vf - vi)).to("J")


def variable_pressure_work(pressure_fn, initial_volume, final_volume):
    r"""Integrate $W = \int_{V_i}^{V_f} P\,dV$ for a pressure function.

    ``pressure_fn`` is a callable taking a volume Quantity and returning a
    pressure Quantity.  Uses adaptive Simpson integration.
    """
    vi = quantity(initial_volume, "m**3", "initial_volume", positive=True)
    vf = quantity(final_volume, "m**3", "final_volume", positive=True)
    if vi.magnitude == vf.magnitude:
        return Q_(0.0, "J")

    if not callable(pressure_fn):
        # Constant pressure shortcut
        p = quantity(pressure_fn, "Pa", "pressure", positive=True)
        return (p * (vf - vi)).to("J")

    a = vi.to("m**3").magnitude
    b = vf.to("m**3").magnitude

    def integrand(volume_m3):
        try:
            value = pressure_fn(Q_(volume_m3, "m**3"))
        except Exception as exc:
            raise PhyscriptsError(
                "pressure_fn must be callable with a volume Quantity"
            ) from exc
        p = quantity(value, "Pa", "pressureFn result", positive=True)
        return p.magnitude

    result = adaptive_simpson(
        integrand,
        a,
        b,
        nonconvergence_message=(
            "variable-pressure integration did not converge; "
            "check the pressure function or shorten the volume interval"
        ),
    )
    return Q_(result, "J")


def isothermal_work(n, temperature, initial_volume, final_volume, gas_constant=None):
    r"""Return work done *by* an ideal gas in an isothermal process.

    $W = nRT \ln(V_f/V_i)$.
    """
    from ..kinetic_theory.constants import GAS_CONSTANT

    R = gas_constant if gas_constant is not None else GAS_CONSTANT
    amount = quantity(n, "mol", "amount", positive=True)
    temp = quantity(temperature, "K", "temperature", positive=True)
    vi = quantity(initial_volume, "m**3", "initial_volume", positive=True)
    vf = quantity(final_volume, "m**3", "final_volume", positive=True)
    import math
    return (amount * R * temp * math.log(vf.magnitude / vi.magnitude)).to("J")


def adiabatic_work(n, cv_molar, initial_temperature, final_temperature):
    r"""Return work done *by* an ideal gas in an adiabatic process.

    For an adiabatic process $Q = 0$, so $W = -\Delta U = -n C_V \Delta T$.
    """
    amount = quantity(n, "mol", "amount", positive=True)
    cv = quantity(cv_molar, "J/(mol*K)", "molar_heat_capacity_cv", positive=True)
    ti = quantity(initial_temperature, "K", "initial_temperature", positive=True)
    tf = quantity(final_temperature, "K", "final_temperature", positive=True)
    delta_u = amount * cv * (tf - ti)
    return (-delta_u).to("J")


__all__ = [
    "adiabatic_work",
    "constant_pressure_work",
    "isothermal_work",
    "variable_pressure_work",
]
