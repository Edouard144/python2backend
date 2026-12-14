# Contributing to python2backend

Thanks for helping beginners learn backend development.

## Setup

    git clone https://github.com/Edouard144/python2backend.git
    cd python2backend
    python -m venv .venv
    source .venv/Scripts/activate   # Windows (Git Bash)
    pip install -e ".[dev]"
    pytest

## Ways to contribute

- Write or improve a lesson in `python2backend/content/`
- Fix bugs or improve the CLI
- Add tests

## Lesson standards

- Start from zero: never assume prior knowledge
- Use simple language and a real-world analogy
- Include a small code example, an exercise and a challenge
- Link to official documentation for further reading

## Commit style

Use short prefixes: `feat:`, `fix:`, `docs:`, `test:`, `chore:`.

## Pull requests

1. Create a branch from `main`
2. Make one focused change
3. Run `pytest`
4. Open a pull request describing what changed and why