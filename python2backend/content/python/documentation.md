# Documentation

## Concept
Documentation explains what your code does and how to use it.

## Real-world analogy
The instruction leaflet in a medicine box: it is useless if it is missing or wrong.

## Why it matters
Future you, teammates and users all depend on it.

## Code demonstration
    def divide(a, b):
        """Return a divided by b.

        Raises ValueError if b is zero.
        """
        if b == 0:
            raise ValueError("b cannot be zero")
        return a / b

    help(divide)

## Step-by-step
1. A docstring is the text in triple quotes right under `def`.
2. Describe what the function does, not how.
3. A README explains what the project is, how to install it and how to use it.
4. Comments should explain why, not repeat the code.

## Challenge
Add docstrings to every function in one of your projects and write a README for it.

## Further reading
https://peps.python.org/pep-0257/