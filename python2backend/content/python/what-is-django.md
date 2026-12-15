# What Django is

## Concept
Django is a Python web framework that gives you the main tools for building web applications: URLs, database access, forms, login and an admin site.

## Real-world analogy
Building a house from a kit with walls, plumbing and wiring already made, instead of cutting every plank yourself.

## Why it matters
Django is used by companies of all sizes. It lets you build secure, working backends much faster than starting from scratch.

## Code demonstration
    # What a tiny Django view looks like
    from django.http import HttpResponse

    def home(request):
        return HttpResponse("Hello from Django")

## Step-by-step
1. A request arrives at your Django project.
2. Django finds the function that should handle it.
3. The function returns a response.
4. Django sends the response back to the client.

## Challenge
Write down three things a school website needs (for example login, a database, an admin page) and match each to a Django feature.

## Further reading
https://docs.djangoproject.com/en/stable/intro/overview/