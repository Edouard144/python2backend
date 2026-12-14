# Production deployment

## Concept
Deployment is the process of making your backend available to users on the internet.

## Real-world analogy
Opening a restaurant: the kitchen (code) is ready, now you need a building (server) and customers (users).

## Why it matters
Code on your laptop helps no one. Deployment puts your work in users' hands.

## Code demonstration
    # Dockerfile
    FROM python:3.12-slim
    WORKDIR /app
    COPY requirements.txt .
    RUN pip install --no-cache-dir -r requirements.txt
    COPY . .
    CMD ["python", "main.py"]

    # Build and run
    docker build -t my-api .
    docker run -p 8000:8000 my-api

## Step-by-step
1. Write a `Dockerfile` that describes how to run your app.
2. Build a Docker image with `docker build`.
3. Run the container locally with `docker run` to test.
4. Push the image to a registry (Docker Hub, GHCR, etc.).
5. Deploy to a cloud provider (Fly.io, Render, AWS, etc.).

## Challenge
Containerise a simple Python web app with Docker and run it locally.

## Further reading
https://docs.docker.com/get-started/