# Celery

## Concept
Celery is a task queue for Python. It runs background and scheduled jobs in separate worker processes.

## Real-world analogy
A dispatcher who hands jobs to a team of workers and keeps track of them.

## Why it matters
Celery is the standard tool for email, reports, imports and periodic jobs in Django projects.

## Code demonstration
    pip install celery redis

    # school/celery.py
    import os
    from celery import Celery

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "school.settings")
    app = Celery("school", broker="redis://127.0.0.1:6379/0")
    app.config_from_object("django.conf:settings", namespace="CELERY")
    app.autodiscover_tasks()

    # students/tasks.py
    from celery import shared_task

    @shared_task
    def send_welcome_email(user_id):
        ...

    # in a view
    send_welcome_email.delay(user.id)

    # start a worker
    celery -A school worker --loglevel=info

## Step-by-step
1. The broker (here Redis) holds the queue of jobs.
2. `.delay()` puts a job on the queue and returns at once.
3. A worker started with the `celery` command runs it.
4. Celery Beat can run tasks on a schedule, such as every night.
5. Import `app` in `school/__init__.py` so Django loads it at start.

## Challenge
Create a task that sleeps 10 seconds then prints a message, call it from a view and confirm the view still responds instantly.

## Further reading
https://docs.celeryq.dev/en/stable/django/first-steps-with-django.html
