# Inheritance

## Concept
A class can reuse and extend the behaviour of another class.

## Real-world analogy
A child inherits family traits but can also have their own.

## Why it matters
It avoids repeating code across similar classes.

## Code demonstration
    class Person:
        def __init__(self, name):
            self.name = name

    class Teacher(Person):
        def __init__(self, name, subject):
            super().__init__(name)
            self.subject = subject

    t = Teacher("Eric", "Python")
    print(t.name, t.subject)

## Step-by-step
1. `Teacher(Person)` makes Teacher a child of Person.
2. `super().__init__` runs the parent's constructor.
3. The child gets everything from the parent, plus its own extras.

## Challenge
Create `Animal` and `Dog`, where Dog adds a `bark` method.

## Further reading
https://docs.python.org/3/tutorial/classes.html#inheritance
