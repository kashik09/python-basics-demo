# Addition operations module
"""Functions related to addition operations."""


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def add_many(*args):
    """Return the sum of multiple numbers."""
    return sum(args)


def increment(n, step=1):
    """Increment a number by a step value (default 1)."""
    return n + step
