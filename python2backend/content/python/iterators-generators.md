# Iterators and generators

## Concept
A generator produces values one at a time instead of building everything at once.

## Real-world analogy
A water tap versus a full tank: you get water only when you need it.

## Why it matters
Generators handle huge data using very little memory.

## Code demonstration
    def countdown(n):
        while n > 0:
            yield n
            n -= 1

    for number in countdown(3):
        print(number)

## Step-by-step
1. `yield` gives a value and pauses the function.
2. The next loop step resumes where it stopped.
3. Lists, strings and dictionaries are iterable too.

## Challenge
Write a generator that yields the first n even numbers.

## Further reading
https://docs.python.org/3/tutorial/classes.html#generators
