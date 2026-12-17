# Security practices

## Concept
Security practices are the habits and settings that harden your backend against real attacks.

## Real-world analogy
Layers of protection around a bank: locks, cameras, guards and a safe.

## Why it matters
One weak spot is enough to expose every user's data.

## Code demonstration
    # settings.py
    SECURE_SSL_REDIRECT = True
    SECURE_HSTS_SECONDS = 31536000
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True

    # throttle abusive clients
    REST_FRAMEWORK = {
        "DEFAULT_THROTTLE_CLASSES": ["rest_framework.throttling.AnonRateThrottle"],
        "DEFAULT_THROTTLE_RATES": {"anon": "100/hour"},
    }

    # keep dependencies patched
    pip install pip-audit
    pip-audit

## Step-by-step
1. Use HTTPS everywhere and keep secrets out of code.
2. Give each user and service the least permissions it needs.
3. Rate-limit login and other sensitive endpoints.
4. Validate every input and use the ORM instead of raw SQL.
5. Update dependencies regularly and scan them for known vulnerabilities.
6. Back up your database and test that you can restore it.

## Challenge
Run `python manage.py check --deploy` and `pip-audit` on a project and fix what they report.

## Further reading
https://owasp.org/www-project-top-ten/
