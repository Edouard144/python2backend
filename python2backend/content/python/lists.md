# Lists

## Concept
A list stores many values in order, and you can change it.

## Real-world analogy
A shopping list: add items, remove items, read them in order.

## Why it matters
Most real data comes in groups: users, products, messages.

## Code demonstration
    fruits = ["mango", "banana"]
    fruits.append("apple")
    fruits.remove("banana")
    print(fruits[0], len(fruits))
    for fruit in fruits:
        print(fruit)

## Step-by-step
1. Lists use square brackets.
2. Positions start at 0.
3. `append` adds to the end, `remove` deletes a value.
4. A `for` loop visits every item.

## Challenge
Create a list of 5 numbers and print their sum without using `sum()`.

## Further reading
https://docs.python.org/3/tutorial/datastructures.html#more-on-lists
