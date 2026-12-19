"""Entropy (ch. 4.6).

Entropy is a state function that measures the disorder or randomness
of a system.  For a reversible process at constant temperature:

    ΔS = Q/T

For a reversible process with varying temperature:

    ΔS = ∫ dQ_rev/T

For an ideal gas undergoing a reversible process:

    ΔS = nC_V ln(T_f/T_i) + nR ln(V_f/V_i)
       = nC_P ln(T_f/T_i) - nR ln(P_f/P_i)
"""

from __future__ import annotations

import math

from ..errors import PhyscriptsError
from ..results import ResultTable
from ..units import Q_
from ..kinetic_theory.constants import GAS_CONSTANT
from ..kinetic_theory.equipartition import heat_capacities
from ._validate import quantity

_R = float(GAS_CONSTANT.to("J/(mol*K)").magnitude)


def entropy_change_isothermal(heat, temperature):
    r"""Return the entropy change for a reversible isothermal process.

    $\Delta S = Q/T$

    Parameters
    ----------
    heat : Quantity
        Heat exchanged by the system (Q), in joules. Positive when
        heat is absorbed, negative when heat is released.
    temperature : Quantity
        Constant absolute temperature (T), in kelvin. Must be positive.

    Returns
    -------
    Quantity
        Entropy change in J/K.
    """
    q = quantity(heat, "J", "heat")
    t = quantity(temperature, "K", "temperature", positive=True)
    return (q / t).to("J/K")


def entropy_change_ideal_gas(
    amount,
    degrees_of_freedom,
    initial_temperature,
    final_temperature,
    initial_volume=None,
    final_volume=None,
    initial_pressure=None,
    final_pressure=None,
):
    r"""Return the entropy change for an ideal gas between two states.

    Two equivalent forms are available:

    - Using temperatures and volumes:
      $\Delta S = nC_V \ln(T_f/T_i) + nR \ln(V_f/V_i)$

    - Using temperatures and pressures:
      $\Delta S = nC_P \ln(T_f/T_i) - nR \ln(P_f/P_i)$

    You must supply either (initial_volume, final_volume) or
    (initial_pressure, final_pressure).

    Parameters
    ----------
    amount : Quantity
        Number of moles (n), in mol. Must be positive.
    degrees_of_freedom : int
        Degrees of freedom of the gas molecules (e.g. 3 for monatomic,
        5 for diatomic at room temperature).
    initial_temperature, final_temperature : Quantity
        Initial and final temperatures, in kelvin. Must be positive.
    initial_volume, final_volume : Quantity, optional
        Initial and final volumes, in m³. Must be positive.
    initial_pressure, final_pressure : Quantity, optional
        Initial and final pressures, in Pa. Must be positive.

    Returns
    -------
    Quantity
        Entropy change in J/K.
    """
    n = quantity(amount, "mol", "amount", positive=True)
    ti = quantity(initial_temperature, "K", "initial_temperature", positive=True)
    tf = quantity(final_temperature, "K", "final_temperature", positive=True)

    capacities = heat_capacities(degrees_of_freedom)
    cv = capacities.molar_heat_capacity_cv
    cp = capacities.molar_heat_capacity_cp

    has_volumes = initial_volume is not None and final_volume is not None
    has_pressures = initial_pressure is not None and final_pressure is not None

    if not has_volumes and not has_pressures:
        raise PhyscriptsError(
            "entropy_change_ideal_gas requires either "
            "(initial_volume, final_volume) or "
            "(initial_pressure, final_pressure)"
        )
    if has_volumes and has_pressures:
        raise PhyscriptsError(
            "supply either volumes or pressures, not both; "
            "they are redundant for an ideal gas"
        )

    n_float = n.magnitude
    delta_s = Q_(0.0, "J/K")

    # Temperature contribution (same in both forms)
    if tf.magnitude > 0 and ti.magnitude > 0:
        temp_term = n * cv * Q_(math.log(tf.magnitude / ti.magnitude), "")
        delta_s += temp_term.to("J/K")

    if has_volumes:
        vi = quantity(initial_volume, "m**3", "initial_volume", positive=True)
        vf = quantity(final_volume, "m**3", "final_volume", positive=True)
        vol_term = n * GAS_CONSTANT * Q_(math.log(vf.magnitude / vi.magnitude), "")
        delta_s += vol_term.to("J/K")
    else:
        pi = quantity(initial_pressure, "Pa", "initial_pressure", positive=True)
        pf = quantity(final_pressure, "Pa", "final_pressure", positive=True)
        # -nR ln(P_f/P_i) = nR ln(P_i/P_f)
        press_term = n * GAS_CONSTANT * Q_(math.log(pi.magnitude / pf.magnitude), "")
        delta_s += press_term.to("J/K")

    return delta_s.to("J/K")


def entropy_change_phase_change(heat, temperature):
    r"""Return the entropy change for a phase transition at constant temperature.

    $\Delta S = Q/T$

    This is the same formula as the isothermal case, but is provided
    separately for clarity since phase transitions are a common use case.

    Parameters
    ----------
    heat : Quantity
        Latent heat of the phase transition (Q = m * L), in joules.
        Positive for melting/vaporization, negative for freezing/condensation.
    temperature : Quantity
        Phase transition temperature, in kelvin. Must be positive.

    Returns
    -------
    Quantity
        Entropy change in J/K.
    """
    return entropy_change_isothermal(heat, temperature)


def entropy_change_temperature_change(mass, specific_heat, initial_temperature, final_temperature):
    r"""Return the entropy change for an object heated/cooled reversibly.

    For an object with constant specific heat c, heated reversibly
    from T_i to T_f:

    $\Delta S = m c \ln(T_f/T_i)$

    Parameters
    ----------
    mass : Quantity
        Mass of the object, in kg. Must be positive.
    specific_heat : Quantity
        Specific heat capacity, in J/(kg·K). Must be positive.
    initial_temperature, final_temperature : Quantity
        Initial and final temperatures, in kelvin. Must be positive.

    Returns
    -------
    Quantity
        Entropy change in J/K.
    """
    m = quantity(mass, "kg", "mass", positive=True)
    c = quantity(specific_heat, "J/(kg*K)", "specific_heat", positive=True)
    ti = quantity(initial_temperature, "K", "initial_temperature", positive=True)
    tf = quantity(final_temperature, "K", "final_temperature", positive=True)

    if ti.magnitude <= 0 or tf.magnitude <= 0:
        raise PhyscriptsError("temperatures must be positive (in kelvin)")

    return (m * c * Q_(math.log(tf.magnitude / ti.magnitude), "")).to("J/K")


__all__ = [
    "entropy_change_ideal_gas",
    "entropy_change_isothermal",
    "entropy_change_phase_change",
    "entropy_change_temperature_change",
]
