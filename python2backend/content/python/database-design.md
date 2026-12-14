# Database design

## Concept
Database design turns a real-world problem into tables, keys and relationships.

## Real-world analogy
An architect's plan: you decide the layout on paper before pouring concrete.

## Why it matters
Changing a badly designed database after it holds real data is painful and risky.

## Code demonstration
    Problem: a library lends books to members.

    1. Things: books, members, loans
    2. Columns: books(id, title, isbn), members(id, name), loans(id, book_id, member_id, borrowed_on, returned_on)
    3. Relationships: a member has many loans, a book has many loans
    4. Rules: isbn UNIQUE, borrowed_on NOT NULL

## Step-by-step
1. List the real things (nouns) as tables.
2. List what you need to know about each as columns.
3. Connect them with foreign keys.
4. Add constraints, normalize, then add indexes for common searches.

## Challenge
Design a schema for a school: students, teachers, classes, grades. Draw it, then write the SQL.

## Further reading
https://www.postgresql.org/docs/current/ddl.html