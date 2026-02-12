# Task 1: Functions
# Goal: Create, modify, and use functions in Python


def math_operations(a, b, power_exp=2, include_advanced=False):
    """
    Perform math operations on two numbers.

    Args:
        a (float): The first number.
        b (float): The second number.
        power_exp (int, optional): Exponent for power operation. Defaults to 2.
        include_advanced (bool, optional): Include modulo and floor division. Defaults to False.

    Returns:
        dict: A dictionary containing operation results.

    Raises:
        ValueError: If b is zero for division operations.

    Examples:
        >>> math_operations(10, 5)
        {'sum': 15, 'difference': 5, 'product': 50, 'division': 2.0, 'power': 100}
        >>> math_operations(10, 3, include_advanced=True)
        {'sum': 13, 'difference': 7, 'product': 30, 'division': 3.33, 'power': 100, 'modulo': 1, 'floor_div': 3}
    """
    if b == 0:
        raise ValueError("Second number cannot be zero for division operations")

    results = {
        'sum': a + b,
        'difference': a - b,
        'product': a * b,
        'division': round(a / b, 2),
        'power': a ** power_exp
    }

    if include_advanced:
        results['modulo'] = a % b
        results['floor_div'] = a // b

    return results


def calculate_average(*numbers, precision=2):
    """
    Calculate the average of any number of values.

    Args:
        *numbers: Variable number of numeric arguments.
        precision (int, optional): Decimal places to round to. Defaults to 2.

    Returns:
        float: The average of all provided numbers.

    Examples:
        >>> calculate_average(10, 20, 30)
        20.0
        >>> calculate_average(1, 2, 3, 4, 5, precision=0)
        3.0
    """
    if not numbers:
        return 0
    return round(sum(numbers) / len(numbers), precision)


def compare_numbers(a, b):
    """
    Compare two numbers and return their relationship.

    Args:
        a: First number to compare.
        b: Second number to compare.

    Returns:
        str: Description of the relationship between the numbers.
    """
    if a > b:
        return f"{a} is greater than {b}"
    elif a < b:
        return f"{a} is less than {b}"
    else:
        return f"{a} is equal to {b}"


if __name__ == "__main__":
    print("=" * 50)
    print("TASK 1: Python Functions Demo")
    print("=" * 50)

    # Basic usage with positional arguments
    print("\n1. Basic math operations (positional args):")
    result = math_operations(10, 5)
    for op, value in result.items():
        print(f"   {op}: {value}")

    # Using keyword arguments
    print("\n2. Using keyword arguments:")
    result = math_operations(b=4, a=20)
    for op, value in result.items():
        print(f"   {op}: {value}")

    # Overriding default arguments
    print("\n3. Custom power exponent (power_exp=3):")
    result = math_operations(2, 3, power_exp=3)
    print(f"   2^3 = {result['power']}")

    # Using advanced operations
    print("\n4. Including advanced operations:")
    result = math_operations(17, 5, include_advanced=True)
    for op, value in result.items():
        print(f"   {op}: {value}")

    # Variable arguments with calculate_average
    print("\n5. Variable arguments (*args):")
    avg = calculate_average(85, 90, 78, 92, 88)
    print(f"   Average of test scores: {avg}")

    avg = calculate_average(10, 20, 30, precision=0)
    print(f"   Average with precision=0: {avg}")

    # Comparison function
    print("\n6. Number comparison:")
    print(f"   {compare_numbers(10, 5)}")
    print(f"   {compare_numbers(3, 7)}")
    print(f"   {compare_numbers(5, 5)}")

    print("\n" + "=" * 50)
    print("Demo complete!")
