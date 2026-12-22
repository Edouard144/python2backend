# python2backend

![Tests](https://github.com/Edouard144/python2backend/actions/workflows/tests.yml/badge.svg)

**From Python Beginner to Backend Developer.**

A free, open-source learning path for Python and Django backend development, delivered as a command-line tool.

## Status

🚀 First release. All 8 stages of the curriculum are written.

## Install

```powershell
pip install python2backend
python2backend start
```

Start with `python2backend topics` to see the lesson IDs, then read the first
lesson with `python2backend learn what-is-programming`. After practising, use
`python2backend mark what-is-programming completed` to unlock later lessons.
Valid progress statuses are `not_started`, `learning`, `practised`,
`completed`, and `needs_revision`. Check your progress with
`python2backend progress`; use `python2backend next` to find a lesson whose
prerequisites are complete.

To work on the project itself:

```
git clone https://github.com/Edouard144/python2backend.git
cd python2backend
pip install -e ".[dev]"
python -m pytest
```

## Commands

| Command                                | What it does                        |
| -------------------------------------- | ----------------------------------- |
| `python2backend start`                 | Introduce the learning journey      |
| `python2backend roadmap`               | Show all learning stages            |
| `python2backend topics`                | List topics                         |
| `python2backend learn <topic>`         | Read a lesson                       |
| `python2backend mark <topic> <status>` | Update your progress                |
| `python2backend progress`              | See your progress                   |
| `python2backend check [topic]`         | Check prerequisites or what is next |
| `python2backend search <word>`         | Search topics                       |
| `python2backend projects`              | See practical projects              |
| `python2backend reset`                 | Delete your progress                |

## Roadmap

1. Python Foundations
2. Intermediate Python
3. Developer Tools
4. Databases and SQL
5. Web Fundamentals
6. Django
7. Django REST Framework
8. Advanced Backend Engineering

## License

MIT
