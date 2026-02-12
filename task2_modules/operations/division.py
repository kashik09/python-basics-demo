# Division operations module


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
