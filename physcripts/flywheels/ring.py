r"""Thin-ring flywheel relations.

A flywheel modeled as a thin ring (radial thickness $\ll$ radius $R$) has all
its mass at linear speed $v=R\omega$.  Rotation puts the ring in tension:

$$\sigma = \rho v^2 = \rho R^2 \omega^2$$

where $\rho$ is the material density and $\sigma$ the tensile stress.  The ring
breaks when $\sigma$ reaches the ultimate tensile strength $\sigma_{max}$.
The kinetic energy and its limits follow directly:

$$E = \tfrac{1}{2} m v^2, \qquad
\frac{E}{V} = \frac{\sigma}{2}, \qquad
\frac{E}{m} = \frac{\sigma}{2\rho}$$

All functions accept Pint quantities or quantity strings (e.g. `"7850 kg/m^3"`,
`"1 GPa"`, `"5000 rpm"`) and return Pint quantities.
"""

from .._validate import quantity
from ..errors import InconsistentDataError
from ..units import Q_

_TWO_PI = 2.0 * 3.141592653589793


# ------------------------------------------------------------- stress -----


def stress_from_speed(density, linear_speed):
    r"""Return the tensile stress $\sigma=\rho v^2$ in a thin rotating ring.

    Parameters
    ----------
    density : density of the ring material (e.g. `"7850 kg/m^3"`).
    linear_speed : tangential speed of the ring (e.g. `"500 m/s"`).

    Returns
    -------
    Pint Quantity in pascal.
    """
    rho = quantity(density, "kg/m**3", "density", positive=True)
    v = quantity(linear_speed, "m/s", "linear_speed", nonnegative=True)
    return (rho * v**2).to("pascal")


def stress_from_angular_velocity(density, radius, angular_velocity):
    r"""Return the tensile stress $\sigma=\rho R^2\omega^2$ in a thin ring.

    Parameters
    ----------
    density : density of the ring material (e.g. `"7850 kg/m^3"`).
    radius : ring radius $R$ (e.g. `"0.5 m"`).
    angular_velocity : angular velocity $\omega$ (e.g. `"5000 rpm"`).

    Returns
    -------
    Pint Quantity in pascal.
    """
    rho = quantity(density, "kg/m**3", "density", positive=True)
    R = quantity(radius, "meter", "radius", positive=True)
    omega = quantity(angular_velocity, "radian/second", "angular_velocity")
    return (rho * R**2 * omega**2).to("pascal")


def linear_speed_from_stress(density, stress):
    r"""Return the linear speed $v=\sqrt{\sigma/\rho}$ at a given stress.

    This is also the maximum speed before failure when `stress` is the
    material's ultimate tensile strength.
    """
    rho = quantity(density, "kg/m**3", "density", positive=True)
    sigma = quantity(stress, "pascal", "stress", nonnegative=True)
    ratio = (sigma / rho).to("m**2/s**2")
    return Q_(ratio.magnitude ** 0.5, "m/s")


def angular_velocity_from_stress(density, radius, stress):
    r"""Return the angular velocity $\omega=\sqrt{\sigma/(\rho R^2)}$.

    This is also the maximum angular velocity before failure when `stress`
    is the material's ultimate tensile strength.
    """
    rho = quantity(density, "kg/m**3", "density", positive=True)
    R = quantity(radius, "meter", "radius", positive=True)
    sigma = quantity(stress, "pascal", "stress", nonnegative=True)
    ratio = (sigma / (rho * R**2)).to("1/s**2")
    return Q_(ratio.magnitude ** 0.5, "radian/second")


def max_linear_speed(max_stress, density):
    r"""Return the failure speed $v_{max}=\sqrt{\sigma_{max}/\rho}$.

    Above this tangential speed the ring tension exceeds the material's
    ultimate tensile strength.
    """
    sigma_max = quantity(max_stress, "pascal", "max_stress", positive=True)
    rho = quantity(density, "kg/m**3", "density", positive=True)
    ratio = (sigma_max / rho).to("m**2/s**2")
    return Q_(ratio.magnitude ** 0.5, "m/s")


def max_angular_velocity(max_stress, density, radius):
    r"""Return the failure angular velocity $\omega_{max}=\sqrt{\sigma_{max}/(\rho R^2)}$.

    Above this angular velocity the ring breaks.
    """
    sigma_max = quantity(max_stress, "pascal", "max_stress", positive=True)
    rho = quantity(density, "kg/m**3", "density", positive=True)
    R = quantity(radius, "meter", "radius", positive=True)
    ratio = (sigma_max / (rho * R**2)).to("1/s**2")
    return Q_(ratio.magnitude ** 0.5, "radian/second")


# ------------------------------------------------------------- tension ----


def tension_from_rotation(mass, radius, angular_velocity):
    r"""Return the total tension $T=m R\omega^2/(2\pi)$ in a thin ring.

    The tension force carried by the ring material as it rotates.
    """
    m = quantity(mass, "kilogram", "mass", positive=True)
    R = quantity(radius, "meter", "radius", positive=True)
    omega = quantity(angular_velocity, "radian/second", "angular_velocity")
    return (m * R * omega**2 / _TWO_PI).to("newton")


def tension_from_stress(stress, cross_section):
    r"""Return the tension $T=\sigma A$ from stress and cross-section.

    Parameters
    ----------
    stress : tensile stress $\sigma$ in the ring material.
    cross_section : cross-sectional area $A$ of the ring material.
    """
    sigma = quantity(stress, "pascal", "stress", nonnegative=True)
    A = quantity(cross_section, "m**2", "cross_section", positive=True)
    return (sigma * A).to("newton")


def cross_section_from_mass(mass, density, radius):
    r"""Return the cross-section $A=m/(\rho\,2\pi R)$ of a thin ring.

    Given the total mass, material density, and ring radius, find the
    cross-sectional area of the ring material.
    """
    m = quantity(mass, "kilogram", "mass", positive=True)
    rho = quantity(density, "kg/m**3", "density", positive=True)
    R = quantity(radius, "meter", "radius", positive=True)
    return (m / (rho * _TWO_PI * R)).to("m**2")


# -------------------------------------------------------------- energy ----


def kinetic_energy(mass, linear_speed):
    r"""Return the kinetic energy $E=\tfrac{1}{2}mv^2$ of the ring."""
    m = quantity(mass, "kilogram", "mass", positive=True)
    v = quantity(linear_speed, "m/s", "linear_speed", nonnegative=True)
    return (0.5 * m * v**2).to("joule")


def kinetic_energy_from_rotation(mass, radius, angular_velocity):
    r"""Return the kinetic energy $E=\tfrac{1}{2}mR^2\omega^2$ of a thin ring."""
    m = quantity(mass, "kilogram", "mass", positive=True)
    R = quantity(radius, "meter", "radius", positive=True)
    omega = quantity(angular_velocity, "radian/second", "angular_velocity")
    return (0.5 * m * R**2 * omega**2).to("joule")


def specific_energy_limit(max_stress, density):
    r"""Return the maximum energy per unit mass $(E/m)_{max}=\sigma_{max}/(2\rho)$.

    This is the theoretical upper bound on specific energy storage for a
    thin-ring flywheel made of a material with ultimate tensile strength
    $\sigma_{max}$ and density $\rho$.  Real designs use a safety factor and
    store less.
    """
    sigma_max = quantity(max_stress, "pascal", "max_stress", positive=True)
    rho = quantity(density, "kg/m**3", "density", positive=True)
    return (sigma_max / (2 * rho)).to("joule/kilogram")


def energy_density_limit(max_stress):
    r"""Return the maximum energy per unit volume $(E/V)_{max}=\sigma_{max}/2$.

    This is the theoretical upper bound on energy density for a thin-ring
    flywheel made of a material with ultimate tensile strength $\sigma_{max}$.
    """
    sigma_max = quantity(max_stress, "pascal", "max_stress", positive=True)
    return (sigma_max / 2).to("joule/m**3")


def max_kinetic_energy(mass, max_stress, density):
    r"""Return the maximum kinetic energy $E_{max}=\tfrac{1}{2}m\sigma_{max}/\rho$.

    The most energy a thin ring of the given mass can store before the
    material reaches its ultimate tensile strength.
    """
    m = quantity(mass, "kilogram", "mass", positive=True)
    sigma_max = quantity(max_stress, "pascal", "max_stress", positive=True)
    rho = quantity(density, "kg/m**3", "density", positive=True)
    return (0.5 * m * sigma_max / rho).to("joule")


def safety_factor(max_stress, operating_stress):
    r"""Return the safety factor $\sigma_{max}/\sigma$ for an operating stress.

    A value below 1.0 means the ring would already have failed.
    """
    sigma_max = quantity(max_stress, "pascal", "max_stress", positive=True)
    sigma = quantity(operating_stress, "pascal", "operating_stress", nonnegative=True)
    if sigma.magnitude == 0:
        raise InconsistentDataError("operating_stress must be positive for a safety factor")
    return (sigma_max / sigma).to("dimensionless")


__all__ = [
    "stress_from_speed",
    "stress_from_angular_velocity",
    "linear_speed_from_stress",
    "angular_velocity_from_stress",
    "max_linear_speed",
    "max_angular_velocity",
    "tension_from_rotation",
    "tension_from_stress",
    "cross_section_from_mass",
    "kinetic_energy",
    "kinetic_energy_from_rotation",
    "specific_energy_limit",
    "energy_density_limit",
    "max_kinetic_energy",
    "safety_factor",
]
