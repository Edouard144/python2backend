# Loops

## Concept
A loop repeats a block of code.

## Real-world analogy
Washing a pile of dishes: the same action, repeated for each dish.

## Why it matters
Processing many records or retrying an action needs loops.

## Code demonstration
    for i in range(1, 4):
        print("Round", i)

    count = 3
    while count > 0:
        print(count)
        count -= 1

## Step-by-step
1. `for` repeats a known number of times.
2. `range(1, 4)` gives 1, 2, 3 (the end is excluded).
3. `while` repeats as long as the condition is True.
4. If the condition never becomes False, the loop never stops.

## Challenge
Print the multiplication table of 7 from 1 to 10.

## Further reading
https://docs.python.org/3/tutorial/controlflow.html#for-statements
