"""Connected-object problems from chapter 6.1.

The pulleys and strings are ideal: massless, inextensible, and frictionless.
Angles for :func:`suspended_tensions` are measured above the horizontal, with
the two wires pulling outward and upward from the suspended object.
"""

import math

from ..errors import PhyscriptsError
from ..results import ResultTable
from ._validate import angle, gravity, positive


def _wire_angle(value, name):
    theta = angle(value, name)
    if theta.magnitude == 0:
        raise PhyscriptsError(f"{name} must be greater than 0 degrees")
    return theta


def suspended_tensions(mass, left_angle, right_angle, g=None):
    """Tensions in two wires supporting a stationary mass.

    ``left_angle`` and ``right_angle`` are the wires' angles above the
    horizontal. The left wire pulls to the left and the right wire to the
    right. Returns a dictionary with ``left`` and ``right`` tension quantities.
    """
    m = positive(mass, "mass").to("kg")
    left = _wire_angle(left_angle, "left_angle")
    right = _wire_angle(right_angle, "right_angle")
    denominator = math.sin(left.magnitude + right.magnitude)
    if denominator <= 0:
        raise PhyscriptsError("the two wire angles cannot support the mass")
    weight = m * gravity(g)
    left_tension = weight * math.cos(right.magnitude) / denominator
    right_tension = weight * math.cos(left.magnitude) / denominator
    return ResultTable({
        "left": left_tension.to_base_units(),
        "right": right_tension.to_base_units(),
    })


def attached_blocks(surface_mass, hanging_mass, g=None):
    """Motion of a frictionless horizontal block connected to a hanging block.

    The surface block is pulled by an ideal string over a pulley; the hanging
    block descends. Returns ``acceleration`` (magnitude) and ``tension``.
    """
    m_surface = positive(surface_mass, "surface_mass").to("kg")
    m_hanging = positive(hanging_mass, "hanging_mass").to("kg")
    g_q = gravity(g)
    acceleration = m_hanging * g_q / (m_surface + m_hanging)
    tension = m_surface * acceleration
    return ResultTable({
        "acceleration": acceleration.to("m/s**2"),
        "tension": tension.to_base_units(),
    })


def atwood_machine(mass1, mass2, g=None):
    """Acceleration magnitude and string tension for an Atwood machine.

    The heavier mass descends; equal masses give zero acceleration and a
    tension equal to either weight.
    """
    m1 = positive(mass1, "mass1").to("kg")
    m2 = positive(mass2, "mass2").to("kg")
    g_q = gravity(g)
    acceleration = abs(m1 - m2) * g_q / (m1 + m2)
    tension = 2 * m1 * m2 * g_q / (m1 + m2)
    return ResultTable({
        "acceleration": acceleration.to("m/s**2"),
        "tension": tension.to_base_units(),
    })
