# Deployment fundamentals

## Concept
Deployment means moving your application from your computer to a server where real users can reach it.

## Real-world analogy
Moving a restaurant from your home kitchen to a public building with a licence, staff and opening hours.

## Why it matters
An app nobody can reach helps nobody. Deployment is also where many security mistakes happen.

## Code demonstration
    pip install gunicorn psycopg2-binary
    pip freeze > requirements.txt

    python manage.py collectstatic
    python manage.py migrate
    gunicorn school.wsgi:application --bind 0.0.0.0:8000

## Step-by-step
1. Set `DEBUG = False` and configure `ALLOWED_HOSTS`.
2. Move secrets and database credentials into environment variables.
3. Use PostgreSQL instead of SQLite.
4. Run Django with a production server such as Gunicorn, behind a web server like Nginx.
5. Serve static files separately, and use HTTPS.

## Challenge
Write a checklist of everything you would change before deploying one of your projects.

## Further reading
https://docs.djangoproject.com/en/stable/howto/deployment/checklist/