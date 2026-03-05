# Python Utility Module Testing

This project demonstrates comprehensive unit testing in Python using the `unittest` framework. It covers all major assertion methods and testing patterns, inspired by Jest's matcher system but implemented with Python best practices.

## Project Structure

```
├── utils.py              # Python utility module with 6 functions
├── test_utils.py         # Comprehensive unittest test suite
├── .gitignore           # Python-specific gitignore
└── README.md            # This documentation
```

## Python Testing Framework

### Setup and Running Tests
```bash
# Run all tests
python test_utils.py

# Run with verbose output
python -m unittest test_utils.TestUtils -v

# Run with pytest (if installed)
python -m pytest test_utils.py -v

# Run specific test method
python -m unittest test_utils.TestUtils.test_sum_exact_equality_pass
```

## Utility Functions

The `utils.py` module provides 6 utility functions for testing:

1. **sum_numbers(a, b)** - Adds two numbers
2. **create_user(name, age)** - Creates user dictionary with timestamp
3. **filter_adults(users)** - Filters users 18 years and older
4. **find_in_list(lst, value)** - Checks if value exists in list
5. **parse_json(json_string)** - Parses JSON with error handling
6. **approximate_division(a, b)** - Performs division (for floating-point tests)

## Testing Patterns Covered

### 1. Equality Testing
- **assertEqual** - Basic value equality
- **assertDictEqual** - Dictionary comparison with detailed diff
- **assertListEqual** - List comparison with detailed diff
- **assertIs** - Identity comparison (same object)

### 2. Negation Testing
- **assertNotEqual** - Value inequality
- **assertIsNot** - Identity inequality
- **assertNotIn** - Membership negation

### 3. Truthiness Testing
- **assertIsNone** - None value checking
- **assertIsNotNone** - Not None checking
- **assertTrue** - Truthiness validation
- **assertFalse** - Falsiness validation

### 4. Numeric Comparisons
- **assertGreater** - Greater than comparison
- **assertGreaterEqual** - Greater than or equal
- **assertLess** - Less than comparison
- **assertLessEqual** - Less than or equal
- **assertAlmostEqual** - Floating-point precision comparison

### 5. String Pattern Matching
- **assertRegex** - Regex pattern matching
- **assertNotRegex** - Negated regex matching

### 6. Container/Membership Testing
- **assertIn** - Membership in lists, sets, strings
- **assertNotIn** - Negated membership testing

### 7. Exception Testing
- **assertRaises** - Exception type validation
- **assertRaisesRegex** - Exception with message pattern matching

## Key Features

- **Comprehensive Coverage**: 44 test methods covering all major unittest assertions
- **Deterministic Testing**: Uses `@patch` decorator to mock datetime for consistent results
- **Educational Design**: Each test clearly documents what it's testing
- **Real-world Patterns**: Demonstrates common testing scenarios
- **Error Demonstration**: Shows both successful assertions and failure cases
- **Best Practices**: Proper test organization, naming, and documentation

## Test Organization

Tests are organized into logical groups:
- **Exact Equality Tests** - assertEqual, assertDictEqual, assertIs
- **Negation Tests** - assertNotEqual, assertIsNot, assertNotIn
- **Truthiness Tests** - assertIsNone, assertTrue, assertFalse
- **Number Tests** - assertGreater, assertLess, assertAlmostEqual
- **String Tests** - assertRegex, assertNotRegex
- **Container Tests** - assertIn, assertNotIn
- **Exception Tests** - assertRaises, assertRaisesRegex

## Example Test Output

```
test_sum_exact_equality_pass (test_utils.TestUtils.test_sum_exact_equality_pass)
Tests assertEqual (like Jest's toBe) ... ok

test_create_user_dict_equality_pass (test_utils.TestUtils.test_create_user_dict_equality_pass)
Tests assertDictEqual (like Jest's toEqual) ... ok

test_raises_pass (test_utils.TestUtils.test_raises_pass)
Tests assertRaises (like Jest's toThrow) ... ok
```

## Running Tests

```bash
# Basic test run
python test_utils.py

# Verbose output with test descriptions
python -m unittest test_utils.TestUtils -v

# Run with pytest for better output (if installed)
python -m pytest test_utils.py -v

# Run specific test category
python -m unittest test_utils.TestUtils.test_sum_exact_equality_pass

# Run all tests with coverage (if coverage.py installed)
python -m coverage run test_utils.py
python -m coverage report
```

## Learning Objectives

This project demonstrates:

1. **Comprehensive unittest usage** - All major assertion methods
2. **Test organization** - Logical grouping and clear naming
3. **Mocking techniques** - Using `@patch` for deterministic testing
4. **Exception testing** - Proper error handling validation
5. **Real-world patterns** - Common testing scenarios in production
6. **Documentation** - Clear test descriptions and comments

## Installation Requirements

```bash
# No external dependencies required - uses Python standard library
python --version  # Requires Python 3.6+

# Optional: Install pytest for better test output
pip install pytest

# Optional: Install coverage for test coverage reports
pip install coverage
```

## Notes

- **Educational Focus**: Tests include both successful assertions and failure demonstrations
- **Deterministic Results**: Uses mocking to ensure consistent test results across runs
- **Production Ready**: Follows Python testing best practices and conventions
- **Well Documented**: Each test method includes clear docstrings explaining its purpose