# Django installation

## Concept
Django is a third-party package. You install it with pip inside a virtual environment.

## Real-world analogy
Installing a tool into one job's toolbox, not into every toolbox in the house.

## Why it matters
Each project can use its own Django version without breaking the others.

## Code demonstration
    python -m venv .venv
    source .venv/bin/activate      # Windows Git Bash: source .venv/Scripts/activate
    pip install django
    python -m django --version

## Step-by-step
1. Create and activate a virtual environment.
2. `pip install django` downloads Django into it.
3. `python -m django --version` confirms it works.
4. Save your dependencies with `pip freeze > requirements.txt`.

## Challenge
Create a new folder, set up a virtual environment, install Django and write down the version it installed.

## Further reading
https://docs.djangoproject.com/en/stable/intro/install/