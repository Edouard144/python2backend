# PostgreSQL

## Concept
PostgreSQL is a powerful open-source database server used by many production systems, including Django projects.

## Real-world analogy
SQLite is a notebook you carry. PostgreSQL is a bank vault with staff: more setup, much more capacity and safety.

## Why it matters
It handles many users, large data and advanced features, and it is the usual choice when you deploy Django.

## Code demonstration
    psql -U postgres                 # open the shell
    CREATE DATABASE school;
    \c school                        # connect to it
    \dt                              # list tables
    \q                               # quit

    -- from Python (after: pip install psycopg2-binary)
    import psycopg2
    conn = psycopg2.connect(dbname="school", user="postgres", password="secret")

## Step-by-step
1. Install PostgreSQL and start its server.
2. `psql` is its command-line client.
3. Backslash commands (`\dt`) are psql shortcuts, not SQL.
4. Never hardcode passwords in code. Use environment variables.

## Challenge
Install PostgreSQL, create a database, and recreate your SQLite school tables inside it.

## Further reading
https://www.postgresql.org/docs/current/tutorial.html