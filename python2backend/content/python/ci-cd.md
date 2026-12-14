# CI/CD pipelines

## Concept
CI/CD (Continuous Integration / Continuous Deployment) automates testing and deploying your code.

## Real-world analogy
A conveyor belt that automatically checks each product and ships it if it passes.

## Why it matters
Automation catches bugs before they reach users and makes releases reliable.

## Code demonstration
    # .github/workflows/ci.yml
    name: CI
    on: [push, pull_request]
    jobs:
      test:
        runs-on: ubuntu-latest
        steps:
          - uses: actions/checkout@v4
          - uses: actions/setup-python@v5
            with:
              python-version: '3.12'
          - run: pip install -r requirements.txt
          - run: pytest

## Step-by-step
1. Create a `.github/workflows/` folder in your repo.
2. Add a YAML file defining the workflow.
3. Use `actions/checkout` to get your code.
4. Set up Python, install dependencies, run tests.
5. Push to GitHub - the workflow runs automatically.

## Challenge
Add a GitHub Actions workflow to one of your projects that runs `pytest` on every push.

## Further reading
https://docs.github.com/en/actions