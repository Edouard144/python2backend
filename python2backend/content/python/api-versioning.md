# API versioning

## Concept
Versioning lets you change your API while old clients keep working.

## Real-world analogy
Publishing a second edition of a textbook without recalling the first.

## Why it matters
Mobile apps in users' hands cannot be updated instantly, so breaking changes would break them.

## Code demonstration
    # settings.py
    REST_FRAMEWORK = {
        "DEFAULT_VERSIONING_CLASS": "rest_framework.versioning.URLPathVersioning",
        "DEFAULT_VERSION": "v1",
        "ALLOWED_VERSIONS": ["v1", "v2"],
    }

    # urls.py
    urlpatterns = [
        path("api/<str:version>/", include("students.urls")),
    ]

    # views.py
    class StudentViewSet(viewsets.ModelViewSet):
        def get_serializer_class(self):
            if self.request.version == "v2":
                return StudentSerializerV2
            return StudentSerializer

## Step-by-step
1. The version appears in the URL: `/api/v1/students/`.
2. `request.version` tells the view which one was asked for.
3. Choose a serializer or behaviour per version.
4. Announce deprecations early and remove old versions only when nobody uses them.

## Challenge
Add a v2 where students include a `full_name` field, and keep v1 unchanged.

## Further reading
https://www.django-rest-framework.org/api-guide/versioning/
