# What databases are

## Concept
A database is an organised collection of data that programs can store, search and update.

## Real-world analogy
A school registry office: thousands of records, filed so any one can be found in seconds.

## Why it matters
Variables vanish when a program stops, and files get slow and messy as data grows. Databases solve both problems.

## Code demonstration
    import sqlite3

    conn = sqlite3.connect("school.db")
    conn.execute("CREATE TABLE IF NOT EXISTS students (name TEXT, age INTEGER)")
    conn.execute("INSERT INTO students VALUES ('Amina', 17)")
    conn.commit()
    print(conn.execute("SELECT * FROM students").fetchall())

## Step-by-step
1. `sqlite3` is built into Python, so nothing to install.
2. `connect` opens (or creates) a database file.
3. `execute` sends a command to the database.
4. `commit` saves the change permanently.

## Challenge
Run the code twice, then print the rows. Why are there two Aminas, and how could you prevent that?

## Further reading
https://docs.python.org/3/library/sqlite3.html