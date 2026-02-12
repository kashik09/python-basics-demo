# Makes 'operations' a Python package
"""
Operations package - Mathematical operations organized by category.

This package demonstrates how to split related code into multiple modules
and combine them into a cohesive package.

Modules:
    addition: Addition-related operations
    subtraction: Subtraction-related operations
    multiplication: Multiplication and power operations
    division: Division and modulo operations
"""

from .addition import add, add_many, increment
from .subtraction import subtract, decrement, difference
from .multiplication import multiply, power, square, cube, factorial
from .division import divide, floor_divide, modulo, divmod_result, percentage

__all__ = [
    'add', 'add_many', 'increment',
    'subtract', 'decrement', 'difference',
    'multiply', 'power', 'square', 'cube', 'factorial',
    'divide', 'floor_divide', 'modulo', 'divmod_result', 'percentage',
]
