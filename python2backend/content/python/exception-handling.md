# Exception handling

## Concept
Exception handling lets your program deal with errors instead of crashing.

## Real-world analogy
A spare tyre: you hope not to need it, but you are ready if it goes flat.

## Why it matters
Users type wrong input and files go missing. Real programs must survive that.

## Code demonstration
    try:
        age = int(input("Age: "))
        print(10 / age)
    except ValueError:
        print("Please type a number")
    except ZeroDivisionError:
        print("Age cannot be zero")
    finally:
        print("Done")

## Step-by-step
1. Code that might fail goes in `try`.
2. Each `except` handles one kind of error.
3. `finally` always runs.
4. Catch specific errors, not everything.

## Challenge
Keep asking for a number until the user types a valid one.

## Further reading
https://docs.python.org/3/tutorial/errors.html
