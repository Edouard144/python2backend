# URL routing

## Concept
URL routing connects an address like `/books/` to the Python code that handles it.

## Real-world analogy
A receptionist who reads the visitor's request and sends them to the right office.

## Why it matters
Every page and API endpoint in your project starts with a URL route.

## Code demonstration
    # students/urls.py
    from django.urls import path
    from . import views

    urlpatterns = [
        path("", views.student_list, name="student-list"),
        path("<int:pk>/", views.student_detail, name="student-detail"),
    ]

    # school/urls.py
    from django.urls import include, path

    urlpatterns = [
        path("students/", include("students.urls")),
    ]

## Step-by-step
1. Each `path` has a pattern, a view and a name.
2. `<int:pk>` captures a number and passes it to the view.
3. `include` lets each app keep its own `urls.py`.
4. Names let you refer to a route without hardcoding the address.

## Challenge
Add a route `/students/5/` and make the view print the number 5.

## Further reading
https://docs.djangoproject.com/en/stable/topics/http/urls/