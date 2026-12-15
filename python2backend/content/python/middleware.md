# Middleware

## Concept
Middleware is code that runs on every request before it reaches a view, and on every response before it leaves.

## Real-world analogy
Security checkpoints at an airport: every passenger goes through them, whatever their destination.

## Why it matters
Sessions, authentication and security headers in Django all work through middleware.

## Code demonstration
    # students/middleware.py
    import time

    class TimingMiddleware:
        def __init__(self, get_response):
            self.get_response = get_response

        def __call__(self, request):
            start = time.time()
            response = self.get_response(request)
            print(f"{request.path} took {time.time() - start:.3f}s")
            return response

    # settings.py
    MIDDLEWARE = [
        # ...
        "students.middleware.TimingMiddleware",
    ]

## Step-by-step
1. Django passes each request through the `MIDDLEWARE` list from top to bottom.
2. `get_response` calls the next layer, and finally the view.
3. The response travels back up through the same layers.
4. Order matters, because some middleware depends on others.

## Challenge
Write a middleware that adds a custom header `X-Powered-By: python2backend` to every response.

## Further reading
https://docs.djangoproject.com/en/stable/topics/http/middleware/