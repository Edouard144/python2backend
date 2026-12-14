# Modules and packages

## Concept
A module is a Python file you can import. A package is a folder of modules.

## Real-world analogy
Books in a library: you borrow only the ones you need.

## Why it matters
Big programs are split into files so they stay organised and reusable.

## Code demonstration
    import math
    from random import randint

    print(math.sqrt(16))
    print(randint(1, 6))

    # your own module: save as tools.py
    # def double(n): return n * 2
    # then: from tools import double

## Step-by-step
1. `import math` loads the whole module.
2. `from random import randint` loads one name.
3. Any `.py` file in your project can be imported.
4. A folder with `__init__.py` is a package.

## Challenge
Create `tools.py` with two functions, then import and use them from another file.

## Further reading
https://docs.python.org/3/tutorial/modules.html
