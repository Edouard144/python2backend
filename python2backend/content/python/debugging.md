# Debugging

## Concept
Debugging is finding out why code does not behave as you expected, and fixing it.

## Real-world analogy
A doctor diagnosing: observe symptoms, form a theory, test it, then treat the cause.

## Why it matters
Even experienced developers spend a large part of their time debugging.

## Code demonstration
    def average(numbers):
        total = sum(numbers)
        print("DEBUG total:", total)
        return total / len(numbers)

    print(average([]))

## Step-by-step
1. Read the error message from the bottom up. The last line says what failed.
2. The traceback shows the file and line.
3. Use `print` or `breakpoint()` to inspect values.
4. Change one thing at a time and re-test.

## Challenge
The code above crashes. Find out why and fix it so an empty list returns 0.

## Further reading
https://docs.python.org/3/library/pdb.html