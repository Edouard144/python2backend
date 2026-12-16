# JWT authentication

## Concept
A JSON Web Token (JWT) is a signed token that carries the user's identity, so the server does not need to store sessions.

## Real-world analogy
A concert wristband: staff check the stamp, not a list.

## Why it matters
JWT is the most common login method for APIs used by mobile apps and single-page frontends.

## Code demonstration
    pip install djangorestframework-simplejwt

    # settings.py
    REST_FRAMEWORK = {
        "DEFAULT_AUTHENTICATION_CLASSES": [
            "rest_framework_simplejwt.authentication.JWTAuthentication",
        ],
    }

    # urls.py
    from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

    urlpatterns = [
        path("api/token/", TokenObtainPairView.as_view()),
        path("api/token/refresh/", TokenRefreshView.as_view()),
    ]

    # use it
    curl -X POST http://127.0.0.1:8000/api/token/ \
         -H "Content-Type: application/json" \
         -d '{"username": "amina", "password": "secret"}'
    curl http://127.0.0.1:8000/api/students/ \
         -H "Authorization: Bearer <access-token>"

## Step-by-step
1. Logging in returns an access token (short life) and a refresh token (long life).
2. The client sends the access token as `Bearer` on every request.
3. When it expires, the client trades the refresh token for a new one.
4. Anyone can read a JWT's contents, so never put secrets inside.

## Challenge
Log in to get tokens, call a protected endpoint, then wait for expiry (or shorten the lifetime) and refresh.

## Further reading
https://django-rest-framework-simplejwt.readthedocs.io/
