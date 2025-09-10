#!/usr/bin/env python3
"""
Interactive example runner for the Package Sorting System.
Run this file to see the solution in action with various test cases.
"""

from package_sorter import sort

def print_header():
    """Print a formatted header."""
    print("\n" + "="*60)
    print("PACKAGE SORTING SYSTEM - THOUGHTFUL ROBOTICS")
    print("="*60)
    print("\nThis system sorts packages into three categories:")
    print("  • STANDARD: Normal packages (not bulky or heavy)")
    print("  • SPECIAL: Packages that are either bulky OR heavy")
    print("  • REJECTED: Packages that are BOTH bulky AND heavy")
    print("\nCriteria:")
    print("  • Bulky: Volume ≥ 1,000,000 cm³ OR any dimension ≥ 150 cm")
    print("  • Heavy: Mass ≥ 20 kg")
    print("\n" + "="*60)

def run_examples():
    """Run a series of example package sortings."""
    examples = [
        {
            "name": "Small Electronics Package",
            "dims": (30, 20, 15),
            "mass": 2,
            "note": "Typical small package"
        },
        {
            "name": "Large TV Box",
            "dims": (160, 100, 20),
            "mass": 15,
            "note": "Bulky due to width ≥ 150 cm"
        },
        {
            "name": "Heavy Server Equipment",
            "dims": (60, 60, 40),
            "mass": 25,
            "note": "Heavy (25 kg) but compact"
        },
        {
            "name": "Industrial Machinery",
            "dims": (180, 120, 100),
            "mass": 50,
            "note": "Both bulky and heavy"
        },
        {
            "name": "Boundary Case - Just Under",
            "dims": (99.9, 99.9, 99.9),
            "mass": 19.9,
            "note": "Just under all thresholds"
        },
        {
            "name": "Boundary Case - Volume",
            "dims": (100, 100, 100),
            "mass": 10,
            "note": "Exactly 1,000,000 cm³"
        },
    ]
    
    print("\nEXAMPLE PACKAGES:")
    print("-" * 60)
    
    for i, example in enumerate(examples, 1):
        width, height, length = example["dims"]
        mass = example["mass"]
        volume = width * height * length
        
        result = sort(width, height, length, mass)
        
        print(f"\n{i}. {example['name']}")
        print(f"   Note: {example['note']}")
        print(f"   Dimensions: {width} × {height} × {length} cm")
        print(f"   Volume: {volume:,.0f} cm³")
        print(f"   Mass: {mass} kg")
        print(f"   → Result: {result}")
        
        # Add color/emoji based on result
        if result == "STANDARD":
            print("   ✓ Can be handled normally")
        elif result == "SPECIAL":
            print("   ⚠ Requires special handling")
        else:
            print("   ✗ Package rejected")

def interactive_mode():
    """Allow user to input custom package dimensions."""
    print("\n" + "="*60)
    print("INTERACTIVE MODE")
    print("="*60)
    print("\nEnter package dimensions to see how it would be sorted.")
    print("Type 'quit' to exit.\n")
    
    while True:
        try:
            user_input = input("Enter width (cm) or 'quit': ").strip()
            if user_input.lower() == 'quit':
                break
            width = float(user_input)
            
            height = float(input("Enter height (cm): "))
            length = float(input("Enter length (cm): "))
            mass = float(input("Enter mass (kg): "))
            
            result = sort(width, height, length, mass)
            volume = width * height * length
            
            print(f"\nPackage Analysis:")
            print(f"  Volume: {volume:,.0f} cm³")
            print(f"  Bulky: {'Yes' if volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150 else 'No'}")
            print(f"  Heavy: {'Yes' if mass >= 20 else 'No'}")
            print(f"  → Classification: {result}")
            print("-" * 40)
            
        except ValueError:
            print("Invalid input. Please enter numeric values.")
        except KeyboardInterrupt:
            print("\nExiting...")
            break

def main():
    """Main function to run the example program."""
    print_header()
    run_examples()
    
    # Ask if user wants to try interactive mode
    print("\n" + "="*60)
    response = input("\nWould you like to try the interactive mode? (y/n): ").strip().lower()
    if response == 'y':
        interactive_mode()
    
    print("\nThank you for using the Package Sorting System!")

if __name__ == "__main__":
    main()
