# Unit testing

## Concept
Unit testing verifies that individual parts of your code work correctly in isolation.

## Real-world analogy
A quality check on each component before assembling the final product.

## Why it matters
Tests catch bugs early, document expected behaviour, and enable safe refactoring.

## Code demonstration
    import pytest

    def add(a, b):
        return a + b

    def test_add():
        assert add(2, 3) == 5
        assert add(-1, 1) == 0
        assert add(0, 0) == 0

## Step-by-step
1. Write a function you want to test.
2. Create a test file named `test_*.py`.
3. Write test functions that call your code and `assert` the results.
4. Run `pytest` to execute all tests.

## Challenge
Write a `divide(a, b)` function and tests for normal division, division by zero (expecting an exception), and negative numbers.

## Further reading
https://docs.pytest.org/en/stable/getting-started.html