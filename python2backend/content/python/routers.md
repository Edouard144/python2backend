# Routers

## Concept
A router generates the URL patterns for a viewset automatically.

## Real-world analogy
A receptionist who assigns room numbers instead of you writing them one by one.

## Why it matters
You never write repetitive URL patterns, and your URLs stay consistent across the API.

## Code demonstration
    # students/urls.py
    from rest_framework.routers import DefaultRouter
    from .views import StudentViewSet

    router = DefaultRouter()
    router.register("students", StudentViewSet, basename="student")

    urlpatterns = router.urls

    # school/urls.py
    urlpatterns = [
        path("api/", include("students.urls")),
    ]

## Step-by-step
1. Create a `DefaultRouter` and register each viewset with a prefix.
2. The router creates `/api/students/` and `/api/students/<pk>/`.
3. `DefaultRouter` also adds an API root page listing all endpoints.
4. `basename` is used for URL names, such as `student-list`.

## Challenge
Register two viewsets on one router and open the API root page in your browser.

## Further reading
https://www.django-rest-framework.org/api-guide/routers/