# Sets

## Concept
A set is a collection of unique values with no order.

## Real-world analogy
A guest list: each person appears once, however many times you write the name.

## Why it matters
Sets remove duplicates and check membership very quickly.

## Code demonstration
    tags = {"python", "django", "python"}
    tags.add("sql")
    print(tags)
    print("django" in tags)
    print(set([1, 1, 2, 3]))

## Step-by-step
1. Sets use curly brackets, and duplicates are dropped automatically.
2. `add` inserts a value.
3. `in` checks if a value exists.
4. `set(list)` removes duplicates from a list.

## Challenge
Given a list of names with repeats, print how many different names there are.

## Further reading
https://docs.python.org/3/tutorial/datastructures.html#sets
