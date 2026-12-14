# Context managers

## Concept
A context manager sets something up and always cleans it up afterwards.

## Real-world analogy
Borrowing a key: you use the room, and the key is always returned when you leave.

## Why it matters
Files, database connections and locks must be closed even when errors happen.

## Code demonstration
    from contextlib import contextmanager

    @contextmanager
    def tag(name):
        print(f"<{name}>")
        yield
        print(f"</{name}>")

    with tag("p"):
        print("Hello")

## Step-by-step
1. Code before `yield` runs on entering the `with` block.
2. Code after `yield` runs on leaving it.
3. `with open(...)` works the same way.

## Challenge
Write a context manager that measures and prints how long a block takes.

## Further reading
https://docs.python.org/3/library/contextlib.html
