# Authentication

## Concept
Django includes a complete system for registering, logging in and logging out users.

## Real-world analogy
A security desk that checks ID and hands out visitor badges.

## Why it matters
Almost every real application needs user accounts, and getting authentication wrong is dangerous.

## Code demonstration
    # school/urls.py
    urlpatterns = [
        path("accounts/", include("django.contrib.auth.urls")),
    ]

    # views.py
    from django.contrib.auth.decorators import login_required

    @login_required
    def dashboard(request):
        return render(request, "dashboard.html", {"user": request.user})

## Step-by-step
1. Django stores users in a built-in `User` model with hashed passwords.
2. `django.contrib.auth.urls` gives you login, logout and password views.
3. `@login_required` redirects anonymous visitors to the login page.
4. `request.user` is the current user in every view.

## Challenge
Protect a page so only logged-in users can see it, then log in and out.

## Further reading
https://docs.djangoproject.com/en/stable/topics/auth/