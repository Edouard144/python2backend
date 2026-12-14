# Tables, rows and columns

## Concept
A table has columns (the kind of data) and rows (the individual records).

## Real-world analogy
A class register: the headings are columns, and each student is a row.

## Why it matters
Every piece of data you store lives in this structure.

## Code demonstration
    CREATE TABLE students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        age INTEGER,
        country TEXT
    );

## Step-by-step
1. Each column has a name and a data type.
2. Each row is one student.
3. Common types: `INTEGER`, `TEXT`, `REAL`, `BOOLEAN`, `DATE`.
4. A missing value is stored as `NULL`.

## Challenge
Write the `CREATE TABLE` statement for a `products` table with a name, price and quantity.

## Further reading
https://www.sqlite.org/lang_createtable.html