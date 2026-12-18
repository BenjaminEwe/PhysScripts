"""Shared pint unit registry."""


from pint import UnitRegistry

ureg = UnitRegistry()
Q_ = ureg.Quantity
