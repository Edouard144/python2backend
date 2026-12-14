# Classes, objects and constructors

## Concept
A class is a blueprint. An object is something built from it.

## Real-world analogy
A house plan (class) and the actual houses built from it (objects).

## Why it matters
Real software models things: users, orders, products.

## Code demonstration
    class Student:
        def __init__(self, name, age):
            self.name = name
            self.age = age

        def introduce(self):
            print(f"I am {self.name}, {self.age} years old")

    amina = Student("Amina", 17)
    amina.introduce()

## Step-by-step
1. `__init__` is the constructor and runs when an object is created.
2. `self` is the object itself.
3. Variables on `self` are the object's data.
4. Functions inside a class are called methods.

## Challenge
Create a `Book` class with a title and author, and a method that prints them.

## Further reading
https://docs.python.org/3/tutorial/classes.html
