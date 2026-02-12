# test_modules.py - Tests for Task 2 modules
# Run with: python -m pytest tests/

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from task2_modules.math_operations import (
    add, subtract, multiply, divide, power,
    modulo, floor_divide, absolute, maximum, minimum
)

from task2_modules.operations import (
    add_many, increment, decrement, difference,
    square, cube, factorial, divmod_result, percentage
)


# ===== TESTS FOR BASIC OPERATIONS =====

def test_add():
    """Test addition"""
    assert add(5, 3) == 8
    assert add(-5, 3) == -2
    assert add(0, 0) == 0


def test_subtract():
    """Test subtraction"""
    assert subtract(10, 4) == 6
    assert subtract(4, 10) == -6


def test_multiply():
    """Test multiplication"""
    assert multiply(6, 7) == 42
    assert multiply(-3, 4) == -12


def test_divide():
    """Test division"""
    assert divide(10, 2) == 5.0
    assert divide(7, 2) == 3.5


def test_power():
    """Test power operation"""
    assert power(2) == 4       # 2^2
    assert power(2, 3) == 8    # 2^3
    assert power(5, 0) == 1    # 5^0


# ===== TESTS FOR ADVANCED OPERATIONS =====

def test_modulo():
    """Test modulo operation"""
    assert modulo(17, 5) == 2
    assert modulo(10, 3) == 1


def test_floor_divide():
    """Test floor division"""
    assert floor_divide(17, 5) == 3
    assert floor_divide(10, 3) == 3


def test_absolute():
    """Test absolute value"""
    assert absolute(-5) == 5
    assert absolute(5) == 5
    assert absolute(0) == 0


def test_maximum():
    """Test maximum"""
    assert maximum(1, 5, 3) == 5
    assert maximum(-1, -5, -3) == -1


def test_minimum():
    """Test minimum"""
    assert minimum(1, 5, 3) == 1
    assert minimum(-1, -5, -3) == -5


# ===== TESTS FOR PACKAGE OPERATIONS =====

def test_add_many():
    """Test adding multiple numbers"""
    assert add_many(1, 2, 3, 4, 5) == 15
    assert add_many(10) == 10


def test_increment():
    """Test increment"""
    assert increment(5) == 6
    assert increment(5, 3) == 8


def test_decrement():
    """Test decrement"""
    assert decrement(5) == 4
    assert decrement(5, 3) == 2


def test_difference():
    """Test absolute difference"""
    assert difference(10, 3) == 7
    assert difference(3, 10) == 7


def test_square():
    """Test square"""
    assert square(4) == 16
    assert square(-3) == 9


def test_cube():
    """Test cube"""
    assert cube(3) == 27
    assert cube(-2) == -8


def test_factorial():
    """Test factorial"""
    assert factorial(5) == 120
    assert factorial(0) == 1
    assert factorial(1) == 1


def test_divmod_result():
    """Test divmod"""
    assert divmod_result(17, 5) == (3, 2)


def test_percentage():
    """Test percentage calculation"""
    assert percentage(25, 100) == 25.0
    assert percentage(1, 4) == 25.0


# Run tests if this file is executed directly
if __name__ == "__main__":
    print("Running module tests...\n")

    tests = [
        test_add, test_subtract, test_multiply, test_divide, test_power,
        test_modulo, test_floor_divide, test_absolute, test_maximum, test_minimum,
        test_add_many, test_increment, test_decrement, test_difference,
        test_square, test_cube, test_factorial, test_divmod_result, test_percentage
    ]

    for test in tests:
        test()
        print(f"✓ {test.__name__} passed")

    print(f"\nAll {len(tests)} tests passed! ✓")
