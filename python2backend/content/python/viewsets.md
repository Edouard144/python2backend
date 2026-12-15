# Viewsets

## Concept
A viewset groups all the actions for one resource (list, create, retrieve, update, delete) into a single class.

## Real-world analogy
One department handling everything about students, instead of five separate desks.

## Why it matters
Less code, consistent behaviour, and it pairs with routers to generate URLs for you.

## Code demonstration
    from rest_framework import viewsets

    class StudentViewSet(viewsets.ModelViewSet):
        queryset = Student.objects.all()
        serializer_class = StudentSerializer

    # read-only version
    class ReportViewSet(viewsets.ReadOnlyModelViewSet):
        queryset = Report.objects.all()
        serializer_class = ReportSerializer

## Step-by-step
1. `ModelViewSet` provides all six standard actions.
2. `ReadOnlyModelViewSet` provides only list and retrieve.
3. Add custom actions with the `@action` decorator.
4. Use a viewset when you need the full set of actions, and a generic view when you need just one or two.

## Challenge
Create a `BookViewSet` and a read-only `AuthorViewSet`.

## Further reading
https://www.django-rest-framework.org/api-guide/viewsets/