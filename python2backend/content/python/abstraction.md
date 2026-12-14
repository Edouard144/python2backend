# Abstraction

## Concept
Abstraction shows what an object does and hides how it does it.

## Real-world analogy
Driving a car: you use the pedals and wheel without knowing the engine details.

## Why it matters
Simple interfaces make large systems easier to use and change.

## Code demonstration
    from abc import ABC, abstractmethod

    class Payment(ABC):
        @abstractmethod
        def pay(self, amount):
            ...

    class MobileMoney(Payment):
        def pay(self, amount):
            print(f"Paid {amount} by mobile money")

    MobileMoney().pay(5000)

## Step-by-step
1. `Payment` defines what every payment type must do.
2. You cannot create a `Payment` object directly.
3. Child classes must implement `pay`.

## Challenge
Create an abstract `Shape` with `area`, then implement it in two classes.

## Further reading
https://docs.python.org/3/library/abc.html
