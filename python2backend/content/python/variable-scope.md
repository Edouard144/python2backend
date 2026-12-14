# Variable scope

## Concept
Scope is the part of a program where a variable can be used.

## Real-world analogy
Notes pinned inside a room: people in the room can read them, people outside cannot.

## Why it matters
Scope bugs cause confusing errors and values that change unexpectedly.

## Code demonstration
    message = "global"

    def show():
        message = "local"
        print(message)

    show()
    print(message)

## Step-by-step
1. A variable created inside a function is local to it.
2. The `message` outside is a different variable.
3. The function prints "local", the last line prints "global".
4. Prefer passing values in and returning them out, instead of changing globals.

## Challenge
Write a function that creates a local variable, then try to print it outside. Read the error.

## Further reading
https://docs.python.org/3/tutorial/classes.html#python-scopes-and-namespaces
