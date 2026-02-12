# Main script demonstrating module imports
# Task 2: Using modules

# Method 1: Import entire module
import math_operations

# Method 2: Import from package with multiple modules
from operations import add, subtract, multiply, divide, power


def demo_single_module():
    """Demonstrate using the single module."""
    print("=== Using Single Module (math_operations.py) ===")
    print(f"10 + 5 = {math_operations.add(10, 5)}")
    print(f"10 - 5 = {math_operations.subtract(10, 5)}")
    print(f"10 * 5 = {math_operations.multiply(10, 5)}")
    print(f"10 / 5 = {math_operations.divide(10, 5)}")
    print(f"10 ^ 2 = {math_operations.power(10)}")
    print()


def demo_multiple_modules():
    """Demonstrate using refactored modules."""
    print("=== Using Multiple Modules (operations package) ===")
    print(f"20 + 8 = {add(20, 8)}")
    print(f"20 - 8 = {subtract(20, 8)}")
    print(f"20 * 8 = {multiply(20, 8)}")
    print(f"20 / 8 = {divide(20, 8)}")
    print(f"20 ^ 3 = {power(20, 3)}")


if __name__ == "__main__":
    demo_single_module()
    demo_multiple_modules()

    print("\n=== Why Use Modules? ===")
    print("1. Code Reusability - Write once, use everywhere")
    print("2. Organization - Keep related code together")
    print("3. Maintainability - Easier to update and debug")
    print("4. Namespace - Avoid naming conflicts")
    print("5. Collaboration - Teams can work on different modules")
