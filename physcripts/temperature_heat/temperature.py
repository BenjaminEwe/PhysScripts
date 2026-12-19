"""Temperature scales and temperature differences (ch. 1.2).

Absolute temperatures may be supplied in kelvin, degrees Celsius, or degrees
Fahrenheit. Internally they are converted to kelvin; this is important because
Celsius and Fahrenheit have offsets. A difference, in contrast, is returned in
kelvin and has the same magnitude in kelvin and degrees Celsius.

The :func:`state` function parses a temperature string and returns a
:class:`TemperatureState` that exposes the value in any supported scale via
attribute access (``.kelvin``, ``.celsius``, ``.fahrenheit``).
"""

from ..errors import PhyscriptsError, UnreachableError
from ..units import q

# Attribute names exposed on TemperatureState, mapped to pint units.
_STATE_SCALES = {
    "kelvin": "K",
    "celsius": "degC",
    "fahrenheit": "degF",
}


class TemperatureState:
    """An absolute temperature accessible in any supported scale.

    Created by :func:`state`. Access the value via ``.kelvin``, ``.celsius``,
    or ``.fahrenheit``. Any other attribute raises
    :class:`~physcripts.errors.PhyscriptsError` listing the valid scales.
    """

    def __init__(self, kelvin):
        self._kelvin = kelvin

    @property
    def kelvin(self):
        """The temperature in kelvin."""
        return self._kelvin

    @property
    def celsius(self):
        """The temperature in degrees Celsius."""
        return self._kelvin.to("degC")

    @property
    def fahrenheit(self):
        """The temperature in degrees Fahrenheit."""
        return self._kelvin.to("degF")

    def __getattr__(self, name):
        valid = ", ".join(_STATE_SCALES)
        raise PhyscriptsError(
            f"unknown temperature scale {name!r}; valid scales: {valid}"
        )

    def __repr__(self):
        return f"TemperatureState({self._kelvin:~P})"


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
        valid = ", ".join(_STATE_SCALES)
        raise PhyscriptsError(
            f"{name} must be an absolute temperature in {valid}, got {value!r}"
        ) from exc
    if result.magnitude < 0:
        raise UnreachableError(
            f"{name} is below absolute zero: {result:~P}"
        )
    return result


def state(value):
    """Parse a temperature string and return a :class:`TemperatureState`.

    The input string must specify an absolute temperature in kelvin,
    degrees Celsius, or degrees Fahrenheit (e.g. ``"20 °C"``, ``"293.15 K"``,
    ``"68 °F"``). Access the result via ``.kelvin``, ``.celsius``, or
    ``.fahrenheit``. Invalid scales in the input or attribute access raise
    :class:`~physcripts.errors.PhyscriptsError` listing the valid options.
    """
    kelvin = _absolute_kelvin(value, "temperature")
    return TemperatureState(kelvin)


def difference(final_temperature, initial_temperature):
    """Return ``final_temperature - initial_temperature`` as a quantity in K."""
    final = _absolute_kelvin(final_temperature, "final_temperature")
    initial = _absolute_kelvin(initial_temperature, "initial_temperature")
    return (final - initial).to("K")


__all__ = ["TemperatureState", "state", "difference"]
