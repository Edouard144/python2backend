# Primary and foreign keys

## Concept
A primary key uniquely identifies a row. A foreign key points to a row in another table.

## Real-world analogy
A national ID number identifies a person. Writing that number on a form links the form to the person.

## Why it matters
Keys are how tables connect without repeating data.

## Code demonstration
    CREATE TABLE classes (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL
    );

    CREATE TABLE enrollments (
        id INTEGER PRIMARY KEY,
        student_id INTEGER NOT NULL,
        class_id INTEGER NOT NULL,
        FOREIGN KEY (student_id) REFERENCES students(id),
        FOREIGN KEY (class_id) REFERENCES classes(id)
    );

## Step-by-step
1. A primary key is unique and never empty.
2. A foreign key must match an existing primary key.
3. The database can refuse rows that point to something that does not exist.

## Challenge
Add an `orders` table that references a `customers` table with a foreign key.

## Further reading
https://www.sqlite.org/foreignkeys.html