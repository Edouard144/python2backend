# Django security

## Concept
Django includes protections against common attacks. You must use them correctly and leave them turned on.

## Real-world analogy
A house with good locks: they only help if you actually close the door.

## Why it matters
Most breaches come from skipped protections, weak settings and leaked secrets.

## Code demonstration
    # settings.py (production)
    DEBUG = False
    ALLOWED_HOSTS = ["example.com"]
    SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True

    # check your project
    python manage.py check --deploy

## Step-by-step
1. Never run with `DEBUG = True` in production.
2. Keep `SECRET_KEY` out of Git and load it from the environment.
3. Always include `{% csrf_token %}` in POST forms.
4. The ORM and templates already guard against SQL injection and XSS, so avoid raw SQL and `|safe`.

## Challenge
Run `python manage.py check --deploy` on a project and fix two of the warnings.

## Further reading
https://docs.djangoproject.com/en/stable/topics/security/