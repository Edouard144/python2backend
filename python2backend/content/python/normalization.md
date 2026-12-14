# Database normalization

## Concept
Normalization organises tables so each fact is stored only once.

## Real-world analogy
Writing a teacher's phone number once in a staff directory, instead of on every timetable.

## Why it matters
Duplicated data gets out of sync. Normalized data stays consistent.

## Code demonstration
    -- Before: teacher details repeated on every row
    classes: id | title  | teacher_name | teacher_phone

    -- After: teacher stored once
    teachers: id | name | phone
    classes:  id | title | teacher_id

## Step-by-step
1. First normal form: every cell holds one value, no lists.
2. Second normal form: every column depends on the whole primary key.
3. Third normal form: columns depend on the key, not on other columns.
4. Split tables whenever you see repeated groups of data.

## Challenge
Normalize a table with columns: order_id, customer_name, customer_email, product, price.

## Further reading
https://www.postgresql.org/docs/current/ddl.html