# Decorators

## Concept
A decorator adds behaviour to a function without changing its code.

## Real-world analogy
Gift wrapping: the gift stays the same, the wrapping adds something around it.

## Why it matters
Frameworks like Django use decorators for login checks, caching and more.

## Code demonstration
    def shout(func):
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs).upper()
        return wrapper

    @shout
    def greet(name):
        return f"hello {name}"

    print(greet("amina"))

## Step-by-step
1. `shout` receives a function and returns a new one.
2. `@shout` above `greet` means `greet = shout(greet)`.
3. `*args, **kwargs` lets the wrapper accept any arguments.

## Challenge
Write a decorator that prints "Starting" before and "Finished" after a function runs.

## Further reading
https://docs.python.org/3/glossary.html#term-decorator
