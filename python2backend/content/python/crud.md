# CRUD operations

## Concept
CRUD stands for Create, Read, Update, Delete: the four basic things you do with data.

## Real-world analogy
Managing contacts on your phone: add, view, edit and remove.

## Why it matters
Almost every backend feature is built from these four operations.

## Code demonstration
    INSERT INTO students (name, age) VALUES ('Grace', 16);
    SELECT * FROM students;
    UPDATE students SET age = 17 WHERE name = 'Grace';
    DELETE FROM students WHERE name = 'Grace';

## Step-by-step
1. `INSERT` creates a row.
2. `SELECT` reads rows.
3. `UPDATE` changes rows.
4. `DELETE` removes rows.
5. Always use `WHERE` with `UPDATE` and `DELETE`, or every row is changed.

## Challenge
Create a `books` table, insert 3 books, update one title and delete one book.

## Further reading
https://www.sqlite.org/lang_insert.html