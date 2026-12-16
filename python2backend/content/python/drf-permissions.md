# API permissions

## Concept
Permissions decide whether an identified user may perform a request on an endpoint.

## Real-world analogy
Your library card lets you borrow books, but only staff can remove them from the catalogue.

## Why it matters
Authentication says who you are. Permissions protect data from users who should not touch it.

## Code demonstration
    from rest_framework.permissions import IsAuthenticated, IsAdminUser, IsAuthenticatedOrReadOnly

    class StudentViewSet(viewsets.ModelViewSet):
        queryset = Student.objects.all()
        serializer_class = StudentSerializer
        permission_classes = [IsAuthenticatedOrReadOnly]

    # project-wide default
    REST_FRAMEWORK = {
        "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticated"],
    }

## Step-by-step
1. `IsAuthenticated` requires login.
2. `IsAuthenticatedOrReadOnly` lets anyone read but only users write.
3. `IsAdminUser` requires a staff account.
4. Unauthenticated users get 401, authenticated but not allowed users get 403.
5. Set a strict default in settings and loosen it per view.

## Challenge
Make a books endpoint readable by everyone, writable by logged-in users and deletable only by admins.

## Further reading
https://www.django-rest-framework.org/api-guide/permissions/
