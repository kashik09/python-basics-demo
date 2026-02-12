# Multiplication operations module
"""Functions related to multiplication and power operations."""


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def power(base, exponent=2):
    """Return base raised to exponent."""
    return base ** exponent


def square(n):
    """Return the square of a number."""
    return n ** 2


def cube(n):
    """Return the cube of a number."""
    return n ** 3


def factorial(n):
    """Return the factorial of a non-negative integer."""
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
