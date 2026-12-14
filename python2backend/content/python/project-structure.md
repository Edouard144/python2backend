# Python project structures

## Concept
A good project layout puts every kind of file in a predictable place.

## Real-world analogy
A well-organised kitchen: you know where the knives, plates and spices are without searching.

## Why it matters
Clear structure makes projects easier to test, share and publish.

## Code demonstration
    my_project/
    ├── my_project/
    │   ├── __init__.py
    │   └── main.py
    ├── tests/
    │   └── test_main.py
    ├── README.md
    ├── requirements.txt
    └── .gitignore

## Step-by-step
1. Source code lives in a package folder.
2. Tests live in a separate `tests/` folder.
3. `README.md` explains what the project does.
4. `.gitignore` keeps junk like `.venv/` out of Git.

## Challenge
Take one of your earlier projects and reorganise it using this structure.

## Further reading
https://packaging.python.org/en/latest/tutorials/packaging-projects/