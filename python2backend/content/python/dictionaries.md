# Dictionaries

## Concept
A dictionary stores data as key and value pairs.

## Real-world analogy
A phone book: you look up a name (key) to get a number (value).

## Why it matters
JSON, APIs and database rows all look like dictionaries.

## Code demonstration
    student = {"name": "Amina", "age": 17}
    student["school"] = "RCA"
    print(student["name"])
    print(student.get("grade", "unknown"))
    for key, value in student.items():
        print(key, value)

## Step-by-step
1. Keys are unique and point to values.
2. `student["school"] = "RCA"` adds or updates a pair.
3. `get` returns a default instead of an error when the key is missing.
4. `items()` gives every key and value for a loop.

## Challenge
Build a dictionary of 3 products and prices, then print the total price.

## Further reading
https://docs.python.org/3/tutorial/datastructures.html#dictionaries
