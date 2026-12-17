# Advanced database optimization

## Concept
Database optimization means making your database answer faster and use fewer resources as data grows.

## Real-world analogy
Reorganising a warehouse: the goods are the same, but the shelves are arranged so workers find things quickly.

## Why it matters
A query that is instant with 100 rows can take minutes with 10 million.

## Code demonstration
    -- see how PostgreSQL runs a query
    EXPLAIN ANALYZE SELECT * FROM students WHERE email = 'amina@example.com';

    -- composite index for a common search
    CREATE INDEX idx_enroll_student_class ON enrollments (student_id, class_id);

    -- partial index: only index what you search
    CREATE INDEX idx_active_students ON students (name) WHERE is_active;

## Step-by-step
1. `EXPLAIN ANALYZE` shows whether the database scanned every row or used an index.
2. A "Seq Scan" on a big table is usually a warning sign.
3. Composite indexes help queries that filter on several columns together.
4. Every index slows writes, so keep only the ones you use.
5. Measure before and after every change.

## Challenge
Fill a table with 1 million rows, run `EXPLAIN ANALYZE` on a search, add an index and compare the plans.

## Further reading
https://www.postgresql.org/docs/current/performance-tips.html
