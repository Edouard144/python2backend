# Type conversion

## Concept
Type conversion changes a value from one type to another.

## Real-world analogy
Converting currency: the amount is the same idea, but written in a different form.

## Why it matters
Data from users arrives as text. You must convert it before doing maths.

## Code demonstration
    text = "25"
    number = int(text)
    print(number + 5)
    print(str(number) + " years")

## Step-by-step
1. `int("25")` turns text into the whole number 25.
2. `number + 5` gives 30.
3. `str(number)` turns it back into text so it can join other text.

## Challenge
Convert "3.14" to a float and multiply it by 2. What happens if you try int("hello")?

## Further reading
https://docs.python.org/3/library/functions.html#int
