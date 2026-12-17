# Deployment

## Concept
Deployment is the repeatable process of running your backend on a server that real users can reach.

## Real-world analogy
Opening a shop: the stock, the staff, the address and the opening hours all have to be ready.

## Why it matters
A good deployment is automated, secure and easy to roll back when something goes wrong.

## Code demonstration
    # typical production stack
    Client -> Nginx (HTTPS, static files) -> Gunicorn (Django) -> PostgreSQL

    # on the server
    git pull
    docker compose pull
    docker compose up -d --build
    docker compose exec web python manage.py migrate
    docker compose exec web python manage.py collectstatic --noinput

## Step-by-step
1. Get a server (a cloud VM or a platform service) and point your domain to it with DNS.
2. Run the app with Gunicorn behind Nginx, which handles HTTPS.
3. Provide secrets through environment variables.
4. Run migrations and collect static files on every release.
5. Keep a way back: tagged releases and database backups.

## Challenge
Deploy a small Django app to any free or cheap host and open it from your phone.

## Further reading
https://docs.djangoproject.com/en/stable/howto/deployment/
