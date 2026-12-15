# Introduction to Django REST Framework

## Concept
Django REST Framework (DRF) is a toolkit on top of Django for building web APIs that send and receive JSON.

## Real-world analogy
Django is a restaurant with a dining room (HTML pages). DRF adds a takeaway counter for other programs.

## Why it matters
Mobile apps, frontends and other services need an API, and DRF is the standard way to build one in Django.

## Code demonstration
    pip install djangorestframework

    # settings.py
    INSTALLED_APPS = [
        # ...
        "rest_framework",
    ]

    # students/views.py
    from rest_framework.decorators import api_view
    from rest_framework.response import Response

    @api_view(["GET"])
    def hello(request):
        return Response({"message": "Hello from DRF"})

## Step-by-step
1. Install DRF and add `rest_framework` to `INSTALLED_APPS`.
2. `@api_view` turns a function into an API endpoint.
3. `Response` returns JSON and handles content types for you.
4. Open the URL in a browser to see DRF's built-in browsable API.

## Challenge
Create an endpoint `/api/time/` that returns the current time as JSON.

## Further reading
https://www.django-rest-framework.org/tutorial/quickstart/