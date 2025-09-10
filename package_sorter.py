"""
Package Sorting System for Thoughtful's Robotic Automation Factory

This module provides functionality to sort packages based on their dimensions
and mass into appropriate stacks for automated handling.
"""

def sort(width, height, length, mass):
    """
    Sort packages into appropriate stacks based on their dimensions and mass.
    
    Args:
        width (float): Width of the package in centimeters
        height (float): Height of the package in centimeters
        length (float): Length of the package in centimeters
        mass (float): Mass of the package in kilograms
    
    Returns:
        str: The name of the stack where the package should go:
             - "STANDARD": For standard packages (not bulky or heavy)
             - "SPECIAL": For packages that are either heavy or bulky (but not both)
             - "REJECTED": For packages that are both heavy and bulky
    
    Rules:
        - A package is bulky if:
          * Its volume (Width x Height x Length) >= 1,000,000 cm³, OR
          * Any dimension >= 150 cm
        - A package is heavy if:
          * Its mass >= 20 kg
    """
    # Calculate volume
    volume = width * height * length
    
    # Check if package is bulky
    is_bulky = (volume >= 1_000_000) or (width >= 150) or (height >= 150) or (length >= 150)
    
    # Check if package is heavy
    is_heavy = mass >= 20
    
    # Determine the appropriate stack
    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"


def main():
    """
    Demonstrate the package sorting functionality with example packages.
    """
    # Example packages for demonstration
    test_packages = [
        # (width, height, length, mass, expected_result, description)
        (50, 50, 50, 10, "STANDARD", "Small standard package"),
        (150, 50, 50, 10, "SPECIAL", "Bulky due to width >= 150"),
        (50, 50, 50, 20, "SPECIAL", "Heavy package (20kg)"),
        (150, 150, 150, 25, "REJECTED", "Both bulky and heavy"),
        (50, 50, 50, 19.9, "STANDARD", "Just under heavy threshold"),
        (99, 99, 99, 19.9, "STANDARD", "Just under all thresholds"),
        (50, 50, 50, 25, "SPECIAL", "Heavy but not bulky"),
        (200, 200, 25, 10, "SPECIAL", "Bulky by volume (1,000,000 cm³)"),
        (100, 100, 100, 10, "SPECIAL", "Bulky by volume (exactly 1,000,000 cm³)"),
        (100, 100, 100, 20, "REJECTED", "Bulky by volume AND heavy"),
    ]
    
    print("Package Sorting System - Demonstration")
    print("=" * 60)
    
    for width, height, length, mass, expected, description in test_packages:
        result = sort(width, height, length, mass)
        status = "✓" if result == expected else "✗"
        print(f"{status} {description}")
        print(f"  Dimensions: {width}x{height}x{length} cm, Mass: {mass} kg")
        print(f"  Result: {result} (Expected: {expected})")
        print()


if __name__ == "__main__":
    main()
