# Relational databases

## Concept
A relational database stores data in tables, and tables can be linked through shared values.

## Real-world analogy
Separate spreadsheets for students, classes and teachers, linked by ID numbers instead of repeating names everywhere.

## Why it matters
Most backend systems use relational databases, including Django's default setup.

## Code demonstration
    students: id | name
              1  | Amina
              2  | Eric

    enrollments: student_id | class
                 1          | Python
                 1          | SQL
                 2          | Python

## Step-by-step
1. Each table describes one kind of thing.
2. `student_id` in `enrollments` points to `id` in `students`.
3. Amina's name is stored once, not on every enrollment.
4. Changing her name in one place updates it everywhere.

## Challenge
Design (on paper) the tables for a library: books, members and loans. Which columns link them?

## Further reading
https://www.postgresql.org/docs/current/tutorial-concepts.html