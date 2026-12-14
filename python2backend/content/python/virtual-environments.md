# Virtual environments

## Concept
A virtual environment is an isolated space with its own Python packages for one project.

## Real-world analogy
A separate toolbox for each job, so tools from one job never get mixed into another.

## Why it matters
Different projects need different package versions. Without isolation they break each other.

## Code demonstration
    python -m venv .venv
    source .venv/bin/activate      # Windows Git Bash: source .venv/Scripts/activate
    pip install requests
    deactivate

## Step-by-step
1. `python -m venv .venv` creates the environment in a folder.
2. Activating it makes `python` and `pip` use that folder.
3. Packages you install stay inside it.
4. Add `.venv/` to `.gitignore`, never commit it.

## Challenge
Create a virtual environment, install one package, and confirm it is missing outside the environment.

## Further reading
https://docs.python.org/3/tutorial/venv.html