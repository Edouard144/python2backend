# Conditional statements

## Concept
Conditionals let your program choose what to do based on a condition.

## Real-world analogy
"If it rains, take an umbrella. Otherwise, wear sunglasses."

## Why it matters
Login checks, validation and permissions are all decisions.

## Code demonstration
    age = 17
    if age >= 18:
        print("Adult")
    elif age >= 13:
        print("Teenager")
    else:
        print("Child")

## Step-by-step
1. Python checks each condition from top to bottom.
2. The first True condition runs, the rest are skipped.
3. Indentation (4 spaces) shows which lines belong to the block.

## Challenge
Ask for a score from 0 to 100 and print a grade: A, B, C or F.

## Further reading
https://docs.python.org/3/tutorial/controlflow.html#if-statements
