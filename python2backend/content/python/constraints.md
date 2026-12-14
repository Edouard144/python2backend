# Constraints

## Concept
Constraints are rules the database enforces so invalid data cannot get in.

## Real-world analogy
A form that refuses to submit if the email field is empty.

## Why it matters
Validation in code can be bypassed or forgotten. Constraints protect your data always.

## Code demonstration
    CREATE TABLE users (
        id INTEGER PRIMARY KEY,
        email TEXT NOT NULL UNIQUE,
        age INTEGER CHECK (age >= 0),
        role TEXT DEFAULT 'student'
    );

## Step-by-step
1. `NOT NULL` forbids empty values.
2. `UNIQUE` forbids duplicates.
3. `CHECK` enforces a condition.
4. `DEFAULT` fills a value when none is given.
5. Foreign keys are constraints too.

## Challenge
Try to insert two users with the same email, then a user with age -5. Read both errors.

## Further reading
https://www.postgresql.org/docs/current/ddl-constraints.html