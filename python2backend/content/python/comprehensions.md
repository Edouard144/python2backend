# Comprehensions

## Concept
A comprehension builds a list, dictionary or set in a single readable line.

## Real-world analogy
Instead of "take each apple, wash it, put it in a bowl", you say "a bowl of washed apples".

## Why it matters
Cleaner code and fewer lines for common loops.

## Code demonstration
    squares = [n * n for n in range(5)]
    evens = [n for n in range(10) if n % 2 == 0]
    lengths = {w: len(w) for w in ["go", "python"]}
    unique = {c for c in "hello"}

## Step-by-step
1. Pattern: `[expression for item in collection if condition]`.
2. The `if` part is optional.
3. Curly brackets with `key: value` make a dictionary.
4. If it becomes hard to read, use a normal loop.

## Challenge
Build a list of the lengths of the words in a sentence.

## Further reading
https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions
