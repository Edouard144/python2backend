# Indexes

## Concept
An index is a lookup structure that lets the database find rows without scanning the whole table.

## Real-world analogy
The index at the back of a book: you jump to the page instead of reading every page.

## Why it matters
On large tables, a missing index is the most common cause of slow queries.

## Code demonstration
    CREATE INDEX idx_students_email ON students(email);

    SELECT * FROM students WHERE email = 'amina@example.com';

    DROP INDEX idx_students_email;

## Step-by-step
1. Without an index, the database reads every row.
2. With one, it jumps straight to the match.
3. Primary keys and unique columns are indexed automatically.
4. Indexes speed up reads but slow down writes and use space, so add them where you search often.

## Challenge
Create a table with 100,000 rows, time a search, add an index and time it again.

## Further reading
https://www.postgresql.org/docs/current/indexes-intro.html