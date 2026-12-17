# API documentation

## Concept
API documentation describes your endpoints so other developers can use them without reading your code.

## Real-world analogy
The manual that comes with a machine.

## Why it matters
An undocumented API is hard to adopt and easy to misuse.

## Code demonstration
    pip install drf-spectacular

    # settings.py
    INSTALLED_APPS = [
        # ...
        "drf_spectacular",
    ]
    REST_FRAMEWORK = {
        "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    }

    # urls.py
    from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

    urlpatterns = [
        path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
        path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema")),
    ]

## Step-by-step
1. The schema is a machine-readable description following the OpenAPI standard.
2. Swagger UI turns it into an interactive page where you can try requests.
3. Serializers, views and permissions feed the schema automatically.
4. Docstrings and decorators add descriptions and examples.

## Challenge
Open `/api/docs/`, then send a request to one of your endpoints from the page.

## Further reading
https://drf-spectacular.readthedocs.io/
