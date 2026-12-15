# Basic web security

## Concept
Web security means protecting your application and its users from common attacks.

## Real-world analogy
Locking doors, checking visitors and not leaving keys under the doormat.

## Why it matters
One mistake can leak every user's data.

## Code demonstration
    # Dangerous: user input pasted into SQL
    query = f"SELECT * FROM users WHERE name = '{name}'"

    # Safe: parameters
    conn.execute("SELECT * FROM users WHERE name = ?", (name,))

## Step-by-step
1. SQL injection: never build queries from raw input. Use parameters.
2. XSS: escape user text before showing it in a page.
3. CSRF: protect forms with tokens.
4. Hash passwords, use HTTPS, keep secrets out of Git and never trust user input.

## Challenge
Write a query that is vulnerable to SQL injection, then rewrite it safely with parameters.

## Further reading
https://owasp.org/www-project-top-ten/