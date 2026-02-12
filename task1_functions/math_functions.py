# Task 1: Functions
# Goal: Create, modify, and use functions in Python


def math_operations(a, b, power_exp=2):
    """
    Perform basic math operations on two numbers.

    Args:
        a (float): The first number.
        b (float): The second number.
        power_exp (int, optional): Exponent for power operation. Defaults to 2.

    Returns:
        tuple: A tuple containing (sum, difference, product, division, power).

    Raises:
        ZeroDivisionError: If b is zero for division.

    Examples:
        >>> math_operations(10, 5)
        (15, 5, 50, 2.0, 100)
        >>> math_operations(4, 2, power_exp=3)
        (6, 2, 8, 2.0, 64)
    """
    total = a + b
    difference = a - b
    product = a * b
    division = a / b if b != 0 else None
    power = a ** power_exp

    return total, difference, product, division, power


# Using keyword arguments
if __name__ == "__main__":
    # Basic usage
    result = math_operations(10, 5)
    print(f"Results for 10 and 5: {result}")

    # Using keyword arguments
    result = math_operations(a=20, b=4)
    print(f"Results for 20 and 4: {result}")

    # Using default argument override
    result = math_operations(3, 2, power_exp=4)
    print(f"Results for 3 and 2 (power=4): {result}")
