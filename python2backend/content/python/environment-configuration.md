# Environment configuration

## Concept
Environment configuration keeps settings that change between machines, such as passwords and database addresses, outside your code.

## Real-world analogy
A hotel room key card: the door is the same, but each guest gets different access.

## Why it matters
Secrets committed to Git get leaked, and hardcoded settings make deployment painful.

## Code demonstration
    # .env (never commit this file)
    DJANGO_SECRET_KEY=change-me
    DEBUG=False
    DATABASE_URL=postgres://user:pass@localhost:5432/school

    # settings.py
    import os

    SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]
    DEBUG = os.environ.get("DEBUG", "False") == "True"

    # .gitignore
    .env

## Step-by-step
1. Put settings that differ per environment in environment variables.
2. Load a local `.env` file during development (for example with `python-dotenv`).
3. Add `.env` to `.gitignore` and commit a `.env.example` with fake values.
4. Fail loudly if a required variable is missing.
5. If a secret was ever committed, treat it as leaked and replace it.

## Challenge
Move the secret key and database password of one of your projects into environment variables.

## Further reading
https://12factor.net/config
