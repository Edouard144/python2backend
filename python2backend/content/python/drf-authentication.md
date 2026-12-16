# API authentication

## Concept
API authentication identifies who is calling your API, using credentials sent with each request.

## Real-world analogy
Showing your membership card at the library desk every time you borrow a book.

## Why it matters
Without it, anyone can read or change anyone's data.

## Code demonstration
    # settings.py
    REST_FRAMEWORK = {
        "DEFAULT_AUTHENTICATION_CLASSES": [
            "rest_framework.authentication.SessionAuthentication",
            "rest_framework.authentication.TokenAuthentication",
        ],
    }

    INSTALLED_APPS = [
        # ...
        "rest_framework.authtoken",
    ]

    # call the API with a token
    curl http://127.0.0.1:8000/api/students/ \
         -H "Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"

## Step-by-step
1. Session authentication suits browsers that are already logged in.
2. Token authentication suits mobile apps and other programs.
3. The token travels in the `Authorization` header.
4. Always use HTTPS, or tokens can be stolen in transit.
5. Run `python manage.py migrate` after adding `rest_framework.authtoken`.

## Challenge
Create a token for a user in the admin, then call a protected endpoint with and without it. Compare the status codes.

## Further reading
https://www.django-rest-framework.org/api-guide/authentication/
