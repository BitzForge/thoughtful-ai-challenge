"""
Comprehensive test suite for the package sorting system.
"""

import unittest
from package_sorter import sort


class TestPackageSorter(unittest.TestCase):
    """Test cases for the package sorting function."""
    
    def test_standard_packages(self):
        """Test packages that should be classified as STANDARD."""
        # Small package
        self.assertEqual(sort(10, 10, 10, 5), "STANDARD")
        
        # Just under all thresholds (dimensions < 150, volume < 1M, mass < 20)
        self.assertEqual(sort(99, 99, 99, 19), "STANDARD")
        
        # Volume just under 1,000,000
        self.assertEqual(sort(99, 100, 100, 10), "STANDARD")
        
        # Regular sized package
        self.assertEqual(sort(50, 50, 50, 10), "STANDARD")
    
    def test_bulky_packages(self):
        """Test packages that are bulky but not heavy (SPECIAL)."""
        # Bulky due to width >= 150
        self.assertEqual(sort(150, 50, 50, 10), "SPECIAL")
        
        # Bulky due to height >= 150
        self.assertEqual(sort(50, 150, 50, 10), "SPECIAL")
        
        # Bulky due to length >= 150
        self.assertEqual(sort(50, 50, 150, 10), "SPECIAL")
        
        # Bulky due to volume >= 1,000,000
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")
        
        # Exactly 1,000,000 cm³ volume
        self.assertEqual(sort(100, 100, 100, 15), "SPECIAL")
        
        # Large dimensions but light
        self.assertEqual(sort(200, 200, 200, 5), "SPECIAL")
    
    def test_heavy_packages(self):
        """Test packages that are heavy but not bulky (SPECIAL)."""
        # Exactly 20 kg
        self.assertEqual(sort(50, 50, 50, 20), "SPECIAL")
        
        # Heavy but small
        self.assertEqual(sort(10, 10, 10, 25), "SPECIAL")
        
        # Heavy but dimensions under threshold
        self.assertEqual(sort(149, 149, 44, 30), "SPECIAL")
    
    def test_rejected_packages(self):
        """Test packages that are both bulky and heavy (REJECTED)."""
        # Bulky by dimension and heavy
        self.assertEqual(sort(150, 50, 50, 20), "REJECTED")
        
        # Bulky by volume and heavy
        self.assertEqual(sort(100, 100, 100, 20), "REJECTED")
        
        # Multiple dimensions over threshold and heavy
        self.assertEqual(sort(200, 200, 200, 30), "REJECTED")
        
        # Exactly at both thresholds
        self.assertEqual(sort(150, 100, 100, 20), "REJECTED")
    
    def test_edge_cases(self):
        """Test edge cases and boundary conditions."""
        # Just under heavy threshold
        self.assertEqual(sort(50, 50, 50, 19.99), "STANDARD")
        
        # Just at heavy threshold
        self.assertEqual(sort(50, 50, 50, 20), "SPECIAL")
        
        # Just under dimension threshold
        self.assertEqual(sort(149.99, 50, 50, 10), "STANDARD")
        
        # Just at dimension threshold
        self.assertEqual(sort(150, 50, 50, 10), "SPECIAL")
        
        # Volume exactly 1,000,000
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")
        
        # Volume just under 1,000,000
        self.assertEqual(sort(99.99, 100, 100, 10), "STANDARD")
    
    def test_floating_point_values(self):
        """Test with floating point values."""
        # Decimal dimensions
        self.assertEqual(sort(100.5, 100.5, 100.5, 10.5), "SPECIAL")
        
        # Small decimals
        self.assertEqual(sort(10.1, 10.2, 10.3, 5.5), "STANDARD")
        
        # Precise boundary testing
        self.assertEqual(sort(149.999, 149.999, 44.445, 19.999), "STANDARD")
    
    def test_zero_and_negative_handling(self):
        """Test handling of zero and potentially negative values."""
        # Zero dimensions (edge case - would be 0 volume)
        self.assertEqual(sort(0, 100, 100, 10), "STANDARD")
        
        # Very small dimensions
        self.assertEqual(sort(0.1, 0.1, 0.1, 10), "STANDARD")
        
        # Zero mass
        self.assertEqual(sort(100, 100, 100, 0), "SPECIAL")  # Bulky but not heavy
    
    def test_large_values(self):
        """Test with very large values."""
        # Extremely large dimensions
        self.assertEqual(sort(1000, 1000, 1000, 100), "REJECTED")
        
        # Very heavy package
        self.assertEqual(sort(50, 50, 50, 1000), "SPECIAL")
        
        # Massive in all aspects
        self.assertEqual(sort(500, 500, 500, 500), "REJECTED")


class TestPackageSorterIntegration(unittest.TestCase):
    """Integration tests for real-world scenarios."""
    
    def test_typical_ecommerce_packages(self):
        """Test typical e-commerce package scenarios."""
        # Small electronics box
        self.assertEqual(sort(20, 15, 10, 0.5), "STANDARD")
        
        # Large TV box
        self.assertEqual(sort(160, 100, 20, 15), "SPECIAL")
        
        # Heavy furniture
        self.assertEqual(sort(120, 80, 60, 25), "SPECIAL")
        
        # Large and heavy appliance
        self.assertEqual(sort(180, 70, 60, 30), "REJECTED")
    
    def test_shipping_container_scenarios(self):
        """Test various shipping container scenarios."""
        # Standard shipping box
        self.assertEqual(sort(60, 40, 40, 10), "STANDARD")
        
        # Long tube (like for posters)
        self.assertEqual(sort(10, 10, 200, 2), "SPECIAL")
        
        # Heavy machinery part
        self.assertEqual(sort(80, 80, 80, 50), "SPECIAL")
        
        # Large industrial equipment
        self.assertEqual(sort(200, 150, 150, 100), "REJECTED")


def run_tests():
    """Run all tests and display results."""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test cases
    suite.addTests(loader.loadTestsFromTestCase(TestPackageSorter))
    suite.addTests(loader.loadTestsFromTestCase(TestPackageSorterIntegration))
    
    # Run tests with verbose output
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("\n✓ All tests passed successfully!")
    else:
        print("\n✗ Some tests failed. Please review the output above.")
    
    return result.wasSuccessful()


if __name__ == "__main__":
    run_tests()
