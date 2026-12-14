# Recursion

## Concept
Recursion is when a function calls itself to solve a smaller version of the same problem.

## Real-world analogy
Russian nesting dolls: open one, find a smaller one, repeat until the smallest.

## Why it matters
Trees, folders and some algorithms are naturally recursive.

## Code demonstration
    def factorial(n):
        if n <= 1:
            return 1
        return n * factorial(n - 1)

    print(factorial(5))

## Step-by-step
1. Every recursive function needs a base case that stops it (`n <= 1`).
2. Each call works on a smaller problem (`n - 1`).
3. Without a base case, Python raises a RecursionError.

## Challenge
Write a recursive function that adds the numbers from 1 to n.

## Further reading
https://docs.python.org/3/tutorial/controlflow.html#defining-functions
