# Filtering

## Concept
Filtering lets clients narrow a list using query parameters, like `?age=17`.

## Real-world analogy
Ticking filters on a shopping site instead of scrolling through every product.

## Why it matters
Returning everything wastes bandwidth and forces clients to filter data themselves.

## Code demonstration
    pip install django-filter

    # settings.py
    INSTALLED_APPS = [
        # ...
        "django_filters",
    ]
    REST_FRAMEWORK = {
        "DEFAULT_FILTER_BACKENDS": ["django_filters.rest_framework.DjangoFilterBackend"],
    }

    # views.py
    class StudentViewSet(viewsets.ModelViewSet):
        queryset = Student.objects.all()
        serializer_class = StudentSerializer
        filterset_fields = ["age", "country"]

    # request
    GET /api/students/?country=Rwanda&age=17

## Step-by-step
1. Install `django-filter` and register the backend.
2. `filterset_fields` lists which fields clients may filter on.
3. Query parameters map to the fields automatically.
4. For per-user data, override `get_queryset()` instead.

## Challenge
Add filtering by author and published year to your books API, then test several combinations.

## Further reading
https://www.django-rest-framework.org/api-guide/filtering/
