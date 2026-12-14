# Filtering and sorting

## Concept
`WHERE` keeps only the rows you want. `ORDER BY` puts them in order.

## Real-world analogy
Searching a shop website: filter by price, then sort from cheapest.

## Why it matters
Real tables hold thousands of rows. You rarely need all of them.

## Code demonstration
    SELECT * FROM students WHERE age >= 17;
    SELECT * FROM students WHERE country = 'Rwanda' AND age < 20;
    SELECT * FROM students WHERE name LIKE 'A%';
    SELECT * FROM students ORDER BY age DESC LIMIT 5;

## Step-by-step
1. `WHERE` accepts conditions, combined with `AND`, `OR`, `NOT`.
2. `LIKE 'A%'` matches text starting with A.
3. `ORDER BY ... DESC` sorts from highest to lowest.
4. `LIMIT` keeps only the first rows.

## Challenge
Find the 3 oldest students whose names contain the letter "e".

## Further reading
https://www.sqlite.org/lang_select.html#whereclause