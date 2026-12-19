"""Temperature scales and temperature differences (ch. 1.2).

Absolute temperatures may be supplied in kelvin, degrees Celsius, or degrees
Fahrenheit. Internally they are converted to kelvin; this is important because
Celsius and Fahrenheit have offsets. A difference, in contrast, is returned in
kelvin and has the same magnitude in kelvin and degrees Celsius.
"""

from ..errors import PhyscriptsError, UnreachableError
from ..units import q

_SCALE_UNITS = {
    "k": "K",
    "kelvin": "K",
    "c": "degC",
    "°c": "degC",
    "degc": "degC",
    "celsius": "degC",
    "degree_celsius": "degC",
    "f": "degF",
    "°f": "degF",
    "degf": "degF",
    "fahrenheit": "degF",
    "degree_fahrenheit": "degF",
}


def _scale_unit(scale):
    if not isinstance(scale, str):
        raise PhyscriptsError("target scale must be K, Celsius, or Fahrenheit")
    try:
        return _SCALE_UNITS[scale.strip().lower()]
    except KeyError:
        raise PhyscriptsError(
            f"unknown temperature scale {scale!r}; use K, Celsius, or Fahrenheit"
        ) from None


def _absolute_kelvin(value, name):
    try:
        result = q(value)
    except PhyscriptsError:
        raise
    if "delta_degree" in str(result.units):
        raise PhyscriptsError(f"{name} must be an absolute temperature, not a difference")
    try:
        result = result.to("K")
    except Exception as exc:
        raise PhyscriptsError(
            f"{name} must be a temperature in K, °C, or °F, got {value!r}"
        ) from exc
    if result.magnitude < 0:
        raise UnreachableError(
            f"{name} is below absolute zero: {result:~P}"
        )
    return result


def to_kelvin(temperature):
    """Convert an absolute temperature to kelvin.

    Celsius and Fahrenheit inputs are interpreted as temperatures on their
    respective scales, not as temperature intervals.
    """
    return _absolute_kelvin(temperature, "temperature")


def from_kelvin(temperature, scale="K"):
    """Express an absolute temperature in ``scale`` (K, Celsius, or Fahrenheit)."""
    value = _absolute_kelvin(temperature, "temperature")
    return value.to(_scale_unit(scale))


def convert(temperature, target_scale):
    """Convert an absolute temperature between K, Celsius, and Fahrenheit."""
    return from_kelvin(to_kelvin(temperature), target_scale)


def difference(final_temperature, initial_temperature):
    """Return ``final_temperature - initial_temperature`` as a quantity in K."""
    return (to_kelvin(final_temperature) - to_kelvin(initial_temperature)).to("K")


__all__ = ["to_kelvin", "from_kelvin", "convert", "difference"]
