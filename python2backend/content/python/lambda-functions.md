# Lambda functions

## Concept
A lambda is a small function written in one line, without a name.

## Real-world analogy
A sticky note instruction: quick, short, used once.

## Why it matters
Sorting and filtering often need a tiny function on the spot.

## Code demonstration
    square = lambda x: x * x
    print(square(4))

    people = [("Amina", 17), ("Eric", 15)]
    people.sort(key=lambda p: p[1])
    print(people)

## Step-by-step
1. `lambda x: x * x` takes `x` and returns `x * x`.
2. `key=` tells `sort` what to compare.
3. If the logic needs more than one line, use a normal `def`.

## Challenge
Sort a list of words by their length using a lambda.

## Further reading
https://docs.python.org/3/tutorial/controlflow.html#lambda-expressions
