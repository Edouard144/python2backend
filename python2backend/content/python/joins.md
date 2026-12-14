# Joins

## Concept
A join combines rows from two tables using a matching value.

## Real-world analogy
Matching a list of ID numbers with a list of names to see who is who.

## Why it matters
Data is split across tables, so you need joins to see it together.

## Code demonstration
    SELECT students.name, classes.title
    FROM enrollments
    JOIN students ON enrollments.student_id = students.id
    JOIN classes ON enrollments.class_id = classes.id;

    SELECT students.name, enrollments.class_id
    FROM students
    LEFT JOIN enrollments ON enrollments.student_id = students.id;

## Step-by-step
1. `JOIN ... ON` matches the foreign key to the primary key.
2. `JOIN` (inner) keeps only rows that match on both sides.
3. `LEFT JOIN` keeps every row from the left table, even without a match.

## Challenge
List every student with the number of classes they take, including students with none.

## Further reading
https://www.postgresql.org/docs/current/tutorial-join.html