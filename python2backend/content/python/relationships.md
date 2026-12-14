# Relationships

## Concept
Relationships describe how rows in one table connect to rows in another.

## Real-world analogy
A mother and her children (one-to-many), students and classes (many-to-many), a person and their passport (one-to-one).

## Why it matters
Choosing the wrong relationship leads to duplicated data and awkward queries.

## Code demonstration
    -- one-to-many: one author, many books
    CREATE TABLE books (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        author_id INTEGER NOT NULL REFERENCES authors(id)
    );

    -- many-to-many: needs a middle table
    CREATE TABLE enrollments (
        student_id INTEGER REFERENCES students(id),
        class_id INTEGER REFERENCES classes(id),
        PRIMARY KEY (student_id, class_id)
    );

## Step-by-step
1. One-to-many: put the foreign key on the "many" side.
2. Many-to-many: create a middle table holding two foreign keys.
3. One-to-one: a foreign key that is also unique.

## Challenge
Decide the relationship between teachers and subjects, and write the tables.

## Further reading
https://www.postgresql.org/docs/current/tutorial-fk.html