# Docker

## Concept
Docker packages your application and everything it needs into a container that runs the same way on any machine.

## Real-world analogy
A shipping container: whatever is inside, every ship and truck handles it the same way.

## Why it matters
It ends "it works on my machine" and makes deployment repeatable.

## Code demonstration
    # Dockerfile
    FROM python:3.12-slim
    WORKDIR /app
    COPY requirements.txt .
    RUN pip install --no-cache-dir -r requirements.txt
    COPY . .
    CMD ["gunicorn", "school.wsgi:application", "--bind", "0.0.0.0:8000"]

    # docker-compose.yml
    services:
      web:
        build: .
        ports: ["8000:8000"]
        env_file: .env
        depends_on: [db]
      db:
        image: postgres:16
        environment:
          POSTGRES_PASSWORD: ${DB_PASSWORD}

    # commands
    docker compose up --build

## Step-by-step
1. A `Dockerfile` describes how to build the image.
2. Copying `requirements.txt` first lets Docker reuse the install step when only code changes.
3. `docker-compose.yml` runs several containers together, such as your app and its database.
4. Keep secrets in an `.env` file that is not committed to Git.
5. Containers are disposable, so store data in volumes.

## Challenge
Containerize one of your Django projects and start it together with PostgreSQL using Docker Compose.

## Further reading
https://docs.docker.com/get-started/
