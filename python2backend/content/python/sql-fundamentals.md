# SQL fundamentals

## Concept
SQL is the language you use to ask a database to store, find and change data.

## Real-world analogy
Giving clear written requests to a librarian who never guesses what you meant.

## Why it matters
Even when you use an ORM like Django's, SQL is what runs underneath.

## Code demonstration
    SELECT * FROM students;
    SELECT name, age FROM students;
    SELECT COUNT(*) FROM students;
    SELECT DISTINCT country FROM students;

## Step-by-step
1. `SELECT` chooses which columns to read.
2. `FROM` chooses the table.
3. `*` means all columns.
4. Statements end with a semicolon.
5. Keywords are usually written in capitals by convention.

## Challenge
Write queries that count students and list each country once.

## Further reading
https://www.sqlite.org/lang_select.html