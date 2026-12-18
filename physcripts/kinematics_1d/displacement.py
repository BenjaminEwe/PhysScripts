"""Position, displacement, and distance traveled (ch. 3.1).

Displacement is the signed change of position; distance traveled is always
positive and counts every leg of the trip.
"""


from ..units import Q_


def total_displacement(legs):
    """Total displacement from an iterable of individual displacements.

    Each leg is a signed :class:`pint.Quantity` of length; positive and
    negative legs may be mixed. Returns a signed quantity.
    """
    legs = [Q_(leg) for leg in legs]
    if not legs:
        raise ValueError("at least one displacement leg is required")
    total = legs[0]
    for leg in legs[1:]:
        total = total + leg
    return total


def displacement_magnitude(legs):
    """Magnitude (absolute value) of the total displacement — always positive."""
    return abs(total_displacement(legs))


def distance_traveled(legs):
    """Total distance traveled: the sum of the magnitudes of the legs."""
    legs = [Q_(leg) for leg in legs]
    if not legs:
        raise ValueError("at least one displacement leg is required")
    total = abs(legs[0])
    for leg in legs[1:]:
        total = total + abs(leg)
    return total
