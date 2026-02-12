# Main script demonstrating module imports
# Task 2: Using modules

# Method 1: Import entire module
import math_operations

# Method 2: Import specific functions from a module
from math_operations import maximum, minimum

# Method 3: Import from package with multiple modules
from operations import add, subtract, multiply, divide, power

# Method 4: Import with alias
from operations import multiplication as mult

# Method 5: Import specific functions from submodules
from operations.division import percentage, divmod_result


def demo_single_module():
    """Demonstrate using the single math_operations module."""
    print("=" * 55)
    print("Method 1: Import entire module (import math_operations)")
    print("=" * 55)
    print(f"math_operations.add(10, 5) = {math_operations.add(10, 5)}")
    print(f"math_operations.subtract(10, 5) = {math_operations.subtract(10, 5)}")
    print(f"math_operations.multiply(10, 5) = {math_operations.multiply(10, 5)}")
    print(f"math_operations.divide(10, 5) = {math_operations.divide(10, 5)}")
    print(f"math_operations.power(10) = {math_operations.power(10)}")
    print(f"math_operations.modulo(17, 5) = {math_operations.modulo(17, 5)}")
    print()


def demo_specific_imports():
    """Demonstrate importing specific functions."""
    print("=" * 55)
    print("Method 2: Import specific functions")
    print("=" * 55)
    print(f"maximum(3, 7, 2, 9, 5) = {maximum(3, 7, 2, 9, 5)}")
    print(f"minimum(3, 7, 2, 9, 5) = {minimum(3, 7, 2, 9, 5)}")
    print()


def demo_package_imports():
    """Demonstrate using refactored package modules."""
    print("=" * 55)
    print("Method 3: Import from package (from operations import ...)")
    print("=" * 55)
    print(f"add(20, 8) = {add(20, 8)}")
    print(f"subtract(20, 8) = {subtract(20, 8)}")
    print(f"multiply(20, 8) = {multiply(20, 8)}")
    print(f"divide(20, 8) = {divide(20, 8)}")
    print(f"power(2, 10) = {power(2, 10)}")
    print()


def demo_alias_imports():
    """Demonstrate importing with aliases."""
    print("=" * 55)
    print("Method 4: Import with alias (import ... as ...)")
    print("=" * 55)
    print(f"mult.square(7) = {mult.square(7)}")
    print(f"mult.cube(3) = {mult.cube(3)}")
    print(f"mult.factorial(5) = {mult.factorial(5)}")
    print()


def demo_submodule_imports():
    """Demonstrate importing from submodules."""
    print("=" * 55)
    print("Method 5: Import from submodule (from operations.division)")
    print("=" * 55)
    print(f"percentage(25, 200) = {percentage(25, 200)}%")
    print(f"divmod_result(17, 5) = {divmod_result(17, 5)} (quotient, remainder)")
    print()


def explain_module_benefits():
    """Explain why modules are beneficial."""
    print("=" * 55)
    print("Why Organize Code Into Modules?")
    print("=" * 55)
    benefits = [
        ("Reusability", "Write once, import anywhere in your project"),
        ("Organization", "Group related functions logically"),
        ("Maintainability", "Easier to find, update, and debug code"),
        ("Namespace", "Avoid naming conflicts between functions"),
        ("Collaboration", "Team members can work on different modules"),
        ("Testing", "Test individual modules in isolation"),
        ("Scalability", "Large projects remain manageable"),
    ]
    for benefit, description in benefits:
        print(f"  {benefit}: {description}")


if __name__ == "__main__":
    print("\n" + "=" * 55)
    print("TASK 2: Python Modules Demo")
    print("=" * 55 + "\n")

    demo_single_module()
    demo_specific_imports()
    demo_package_imports()
    demo_alias_imports()
    demo_submodule_imports()
    explain_module_benefits()

    print("\n" + "=" * 55)
    print("Demo complete!")
    print("=" * 55)
