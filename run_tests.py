#!/usr/bin/env python3
"""
Test runner script for the agricultural monitoring pipeline.
"""

import subprocess
import sys
from pathlib import Path


def run_command(command, description):
    """Run a command and handle errors."""
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"Command: {' '.join(command)}")
    print('='*60)
    
    try:
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        print("✅ SUCCESS")
        if result.stdout:
            print("Output:")
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print("❌ FAILED")
        print(f"Error: {e}")
        if e.stdout:
            print("Output:")
            print(e.stdout)
        if e.stderr:
            print("Error output:")
            print(e.stderr)
        return False


def main():
    """Run all tests and checks."""
    print("🧪 Agricultural Monitoring Pipeline - Test Suite")
    print("="*60)
    
    # Check if we're in the right directory
    if not Path("src").exists() or not Path("tests").exists():
        print("❌ Error: Please run this script from the project root directory")
        sys.exit(1)
    
    success_count = 0
    total_tests = 0
    
    # Test 1: Code style and linting
    total_tests += 1
    if run_command([sys.executable, "-m", "flake8", "src/", "tests/", "--max-line-length=100"], 
                   "Code Style Check"):
        success_count += 1
    
    # Test 2: Unit tests
    total_tests += 1
    if run_command([sys.executable, "-m", "pytest", "tests/", "-v", "--tb=short"], 
                   "Unit Tests"):
        success_count += 1
    
    # Test 3: Unit tests with coverage
    total_tests += 1
    if run_command([sys.executable, "-m", "pytest", "tests/", "--cov=src", "--cov-report=term-missing"], 
                   "Unit Tests with Coverage"):
        success_count += 1
    
    # Test 4: Integration tests
    total_tests += 1
    if run_command([sys.executable, "-m", "pytest", "tests/test_pipeline_integration.py", "-v"], 
                   "Integration Tests"):
        success_count += 1
    
    # Test 5: Sample data generation
    total_tests += 1
    if run_command([sys.executable, "main.py", "generate", "--days", "1"], 
                   "Sample Data Generation"):
        success_count += 1
    
    # Test 6: Full pipeline test
    total_tests += 1
    if run_command([sys.executable, "main.py", "full", "--days", "1", "--partition-strategy", "none"], 
                   "Full Pipeline Test"):
        success_count += 1
    
    # Summary
    print(f"\n{'='*60}")
    print("📊 TEST SUMMARY")
    print('='*60)
    print(f"Tests Passed: {success_count}/{total_tests}")
    print(f"Success Rate: {(success_count/total_tests)*100:.1f}%")
    
    if success_count == total_tests:
        print("🎉 All tests passed!")
        sys.exit(0)
    else:
        print("❌ Some tests failed. Please check the output above.")
        sys.exit(1)


if __name__ == "__main__":
    main()
