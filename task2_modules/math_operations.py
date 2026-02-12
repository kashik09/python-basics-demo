# Task 2: Modules - Single module version
# All math operations in one file

"""
math_operations module

A collection of basic mathematical functions demonstrating
how to organize related functionality in a single module.

Usage:
    import math_operations
    result = math_operations.add(5, 3)

    # Or import specific functions:
    from math_operations import add, multiply
"""


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference of two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Return the division of two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(base, exponent=2):
    """Return base raised to exponent (default: squared)."""
    return base ** exponent


def modulo(a, b):
    """Return the remainder of a divided by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a % b


def floor_divide(a, b):
    """Return the floor division of a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a // b


def absolute(n):
    """Return the absolute value of a number."""
    return abs(n)


def maximum(*args):
    """Return the maximum of the given values."""
    if not args:
        raise ValueError("At least one argument required")
    return max(args)


def minimum(*args):
    """Return the minimum of the given values."""
    if not args:
        raise ValueError("At least one argument required")
    return min(args)
