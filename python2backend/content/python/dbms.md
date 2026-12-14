# Database management systems

## Concept
A database management system (DBMS) is the software that stores your data and answers your queries.

## Real-world analogy
A librarian: you do not walk the shelves yourself, you ask, and they find, add or remove books for you.

## Why it matters
Choosing the right DBMS affects speed, safety and how many users your backend can serve.

## Code demonstration
    SQLite      -> one file, built into Python, great for learning and small apps
    PostgreSQL  -> server-based, powerful, the usual choice for production
    MySQL       -> server-based, very widely used on the web

## Step-by-step
1. Your Python code never reads the data files directly.
2. It sends SQL to the DBMS, which does the work.
3. The DBMS handles many users at once and protects data from corruption.
4. SQLite runs inside your program. PostgreSQL and MySQL run as separate servers.

## Challenge
List two differences between SQLite and PostgreSQL, and say which you would pick for a school with 2,000 users.

## Further reading
https://www.postgresql.org/about/