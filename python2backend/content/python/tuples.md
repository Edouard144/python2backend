# Tuples

## Concept
A tuple is like a list that cannot be changed after creation.

## Real-world analogy
A date of birth: once written, it should not change.

## Why it matters
Fixed data is safer. Tuples also let functions return several values.

## Code demonstration
    point = (3, 5)
    x, y = point
    print(x, y)
    print(point[0])

## Step-by-step
1. Tuples use round brackets.
2. `x, y = point` unpacks the values into variables.
3. `point[0] = 1` would cause an error because tuples are immutable.

## Challenge
Store a city's latitude and longitude in a tuple and print each part.

## Further reading
https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences
