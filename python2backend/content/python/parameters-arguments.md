# Parameters and arguments

## Concept
Parameters are the inputs a function expects. Arguments are the values you pass in.

## Real-world analogy
An order form: the blanks are parameters, what you write in them are arguments.

## Why it matters
Parameters make one function work for many different values.

## Code demonstration
    def greet(name, greeting="Hello"):
        print(greeting, name)

    greet("Amina")
    greet("Eric", "Welcome")
    greet(name="Grace", greeting="Hi")

## Step-by-step
1. `name` and `greeting` are parameters.
2. `greeting="Hello"` is a default, used when no value is given.
3. Arguments can be passed by position or by name.

## Challenge
Write a function `power(base, exponent=2)` that prints the result.

## Further reading
https://docs.python.org/3/tutorial/controlflow.html#more-on-defining-functions
