# Return values

## Concept
`return` sends a result back from a function to the code that called it.

## Real-world analogy
A vending machine: you give a coin, you get a snack back to use later.

## Why it matters
Printing only shows a value. Returning lets you store it, test it and reuse it.

## Code demonstration
    def add(a, b):
        return a + b

    total = add(3, 4)
    print(total * 2)

## Step-by-step
1. `add(3, 4)` runs the function and produces 7.
2. `return` ends the function immediately.
3. The result is stored in `total` and can be used again.
4. A function with no `return` gives back `None`.

## Challenge
Write `is_even(n)` that returns True or False, then use it in an `if`.

## Further reading
https://docs.python.org/3/tutorial/controlflow.html#defining-functions
