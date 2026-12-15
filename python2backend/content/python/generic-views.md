# Generic views

## Concept
Generic views are ready-made classes that implement common API patterns, so you write almost no code.

## Real-world analogy
A form template: you fill in the blanks instead of designing the form every time.

## Why it matters
Most endpoints are list, create, read, update or delete. Generic views do each in a few lines.

## Code demonstration
    from rest_framework import generics

    class StudentListCreate(generics.ListCreateAPIView):
        queryset = Student.objects.all()
        serializer_class = StudentSerializer

    class StudentDetail(generics.RetrieveUpdateDestroyAPIView):
        queryset = Student.objects.all()
        serializer_class = StudentSerializer

    # urls.py
    urlpatterns = [
        path("students/", StudentListCreate.as_view()),
        path("students/<int:pk>/", StudentDetail.as_view()),
    ]

## Step-by-step
1. Set `queryset` (which objects) and `serializer_class` (how to convert them).
2. `ListCreateAPIView` handles GET (list) and POST (create).
3. `RetrieveUpdateDestroyAPIView` handles GET, PUT, PATCH and DELETE for one object.
4. Override `get_queryset()` when you need to filter per user.

## Challenge
Rebuild your `StudentList` and `StudentDetail` from the last lesson using generic views.

## Further reading
https://www.django-rest-framework.org/api-guide/generic-views/