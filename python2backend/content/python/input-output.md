# Input and output

## Concept
`input()` reads text from the user. `print()` shows output.

## Real-world analogy
A conversation: the program asks a question, the user answers, the program responds.

## Why it matters
Programs become useful when they react to the user.

## Code demonstration
    name = input("Your name: ")
    age = int(input("Your age: "))
    print("Hello", name, "you will be", age + 1, "next year")

## Step-by-step
1. `input()` always returns text.
2. `int(...)` converts the age to a number.
3. `print()` accepts several values separated by commas.

## Challenge
Ask for two numbers and print their sum.

## Further reading
https://docs.python.org/3/tutorial/inputoutput.html
