# Encapsulation

## Concept
Encapsulation keeps an object's data protected and controlled.

## Real-world analogy
A bank account: you cannot edit the balance directly, only deposit or withdraw.

## Why it matters
It prevents invalid data and accidental changes.

## Code demonstration
    class Account:
        def __init__(self):
            self._balance = 0

        def deposit(self, amount):
            if amount > 0:
                self._balance += amount

        @property
        def balance(self):
            return self._balance

    acc = Account()
    acc.deposit(100)
    print(acc.balance)

## Step-by-step
1. A leading underscore means "internal, do not touch".
2. Methods control how data changes.
3. `@property` lets you read a value safely.

## Challenge
Add a `withdraw` method that refuses to go below zero.

## Further reading
https://docs.python.org/3/tutorial/classes.html#private-variables
