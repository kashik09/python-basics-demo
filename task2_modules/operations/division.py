# Division operations module
"""Functions related to division operations."""


def divide(a, b):
    """Return the division of two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def floor_divide(a, b):
    """Return the floor division of two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a // b


def modulo(a, b):
    """Return the remainder of division."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a % b


def divmod_result(a, b):
    """Return both quotient and remainder as a tuple."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return divmod(a, b)


def percentage(part, whole):
    """Calculate what percentage 'part' is of 'whole'."""
    if whole == 0:
        raise ValueError("Whole cannot be zero")
    return (part / whole) * 100
