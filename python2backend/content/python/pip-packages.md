# pip and package management

## Concept
pip installs third-party Python packages written by other people.

## Real-world analogy
An app store for code: you download what you need instead of writing it yourself.

## Why it matters
Frameworks like Django are installed with pip. Real projects depend on dozens of packages.

## Code demonstration
    pip install requests
    pip list
    pip freeze > requirements.txt
    pip install -r requirements.txt
    pip uninstall requests

## Step-by-step
1. Always activate your virtual environment first.
2. `pip freeze` lists exact installed versions.
3. `requirements.txt` lets anyone recreate your setup.
4. Install only packages you trust.

## Challenge
Install `requests`, fetch a web page with it, then save your dependencies to `requirements.txt`.

## Further reading
https://pip.pypa.io/en/stable/getting-started/