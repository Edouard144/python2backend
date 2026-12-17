# CI/CD

## Concept
Continuous Integration runs your tests automatically on every change. Continuous Deployment ships passing changes automatically.

## Real-world analogy
An assembly line with a quality check at every station.

## Why it matters
Bugs are caught within minutes, and releases stop being scary manual events.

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
              python-version: "3.12"
          - run: pip install -r requirements.txt
          - run: python manage.py test

## Step-by-step
1. A push or pull request triggers the workflow.
2. GitHub starts a clean machine and runs each step.
3. A failing step shows a red cross on the pull request.
4. A deploy job can run only when the test job passes and the branch is `main`.
5. Store credentials in repository secrets, never in the file.

## Challenge
Add a workflow to one of your repositories that runs your tests, then break a test on purpose and watch it fail.

## Further reading
https://docs.github.com/en/actions
