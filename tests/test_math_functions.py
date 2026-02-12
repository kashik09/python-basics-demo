# test_math_functions.py - Tests for Task 1 functions
# Run with: python -m pytest tests/

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from task1_functions.math_functions import (
    math_operations,
    calculate_average,
    compare_numbers
)


# ===== TESTS FOR math_operations =====

def test_math_operations_basic():
    """Test basic math operations"""
    result = math_operations(10, 5)

    assert result['sum'] == 15
    assert result['difference'] == 5
    assert result['product'] == 50
    assert result['division'] == 2.0
    assert result['power'] == 100  # 10^2


def test_math_operations_with_custom_power():
    """Test with custom power exponent"""
    result = math_operations(2, 3, power_exp=3)

    assert result['power'] == 8  # 2^3


def test_math_operations_with_advanced():
    """Test with advanced operations enabled"""
    result = math_operations(17, 5, include_advanced=True)

    assert result['modulo'] == 2      # 17 % 5 = 2
    assert result['floor_div'] == 3   # 17 // 5 = 3


def test_math_operations_negative_numbers():
    """Test with negative numbers"""
    result = math_operations(-10, 5)

    assert result['sum'] == -5
    assert result['difference'] == -15
    assert result['product'] == -50


# ===== TESTS FOR calculate_average =====

def test_calculate_average_basic():
    """Test basic average calculation"""
    result = calculate_average(10, 20, 30)

    assert result == 20.0


def test_calculate_average_with_precision():
    """Test average with custom precision"""
    result = calculate_average(10, 20, 33, precision=1)

    assert result == 21.0


def test_calculate_average_single_number():
    """Test average of single number"""
    result = calculate_average(42)

    assert result == 42.0


def test_calculate_average_empty():
    """Test average with no numbers"""
    result = calculate_average()

    assert result == 0


# ===== TESTS FOR compare_numbers =====

def test_compare_numbers_greater():
    """Test when first number is greater"""
    result = compare_numbers(10, 5)

    assert "greater" in result


def test_compare_numbers_less():
    """Test when first number is less"""
    result = compare_numbers(3, 7)

    assert "less" in result


def test_compare_numbers_equal():
    """Test when numbers are equal"""
    result = compare_numbers(5, 5)

    assert "equal" in result


# Run tests if this file is executed directly
if __name__ == "__main__":
    print("Running math function tests...")

    test_math_operations_basic()
    print("✓ test_math_operations_basic passed")

    test_math_operations_with_custom_power()
    print("✓ test_math_operations_with_custom_power passed")

    test_math_operations_with_advanced()
    print("✓ test_math_operations_with_advanced passed")

    test_math_operations_negative_numbers()
    print("✓ test_math_operations_negative_numbers passed")

    test_calculate_average_basic()
    print("✓ test_calculate_average_basic passed")

    test_calculate_average_with_precision()
    print("✓ test_calculate_average_with_precision passed")

    test_calculate_average_single_number()
    print("✓ test_calculate_average_single_number passed")

    test_calculate_average_empty()
    print("✓ test_calculate_average_empty passed")

    test_compare_numbers_greater()
    print("✓ test_compare_numbers_greater passed")

    test_compare_numbers_less()
    print("✓ test_compare_numbers_less passed")

    test_compare_numbers_equal()
    print("✓ test_compare_numbers_equal passed")

    print("\nAll tests passed! ✓")
