# Code readability and PEP 8

## Concept
PEP 8 is the official style guide for writing readable Python.

## Real-world analogy
Punctuation and paragraphs: the meaning is the same without them, but nobody wants to read it.

## Why it matters
Code is read far more often than it is written, especially in teams.

## Code demonstration
    # Hard to read
    def f(x,y):return x*y

    # PEP 8 style
    def multiply(first, second):
        return first * second

## Step-by-step
1. Use 4 spaces for indentation.
2. `snake_case` for functions and variables, `PascalCase` for classes.
3. Choose names that explain themselves.
4. Keep lines under about 79 characters.

## Challenge
Rewrite an old program of yours so every name is clear and PEP 8 compliant.

## Further reading
https://peps.python.org/pep-0008/