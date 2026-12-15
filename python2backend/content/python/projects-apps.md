# Creating projects and applications

## Concept
A Django project is the whole website. An app is one feature inside it, such as blog or accounts.

## Real-world analogy
A school is the project. The library, the canteen and the exam office are apps.

## Why it matters
Splitting features into apps keeps big projects organised and reusable.

## Code demonstration
    django-admin startproject school .
    python manage.py startapp students
    python manage.py runserver

    # school/settings.py
    INSTALLED_APPS = [
        # ...
        "students",
    ]

## Step-by-step
1. `startproject` creates the project settings and `manage.py`.
2. `startapp` creates a folder for one feature.
3. Add the app's name to `INSTALLED_APPS` so Django knows it exists.
4. `runserver` starts a development server at http://127.0.0.1:8000.

## Challenge
Create a project called `library` with two apps, `books` and `members`, and register both.

## Further reading
https://docs.djangoproject.com/en/stable/intro/tutorial01/