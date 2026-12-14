# Polymorphism

## Concept
Different objects can respond to the same method name in their own way.

## Real-world analogy
Pressing "play" works on a phone, a TV and a radio, each in its own way.

## Why it matters
Your code can work with many types without knowing each one.

## Code demonstration
    class Cat:
        def speak(self):
            return "Meow"

    class Dog:
        def speak(self):
            return "Woof"

    for animal in [Cat(), Dog()]:
        print(animal.speak())

## Step-by-step
1. Both classes have a `speak` method.
2. The loop does not care which class each object is.
3. Each object runs its own version.

## Challenge
Create `Circle` and `Square` classes with an `area` method, and print both areas in a loop.

## Further reading
https://docs.python.org/3/tutorial/classes.html#inheritance
