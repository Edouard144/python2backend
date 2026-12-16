# Searching and ordering

## Concept
Search finds records containing a word. Ordering sorts results by a field.

## Real-world analogy
The search box and "sort by price" dropdown on a shop website.

## Why it matters
Users need to find things fast in large lists.

## Code demonstration
    from rest_framework import filters

    class StudentViewSet(viewsets.ModelViewSet):
        queryset = Student.objects.all()
        serializer_class = StudentSerializer
        filter_backends = [filters.SearchFilter, filters.OrderingFilter]
        search_fields = ["name", "email"]
        ordering_fields = ["name", "age", "created_at"]
        ordering = ["name"]

    # requests
    GET /api/students/?search=amina
    GET /api/students/?ordering=-age

## Step-by-step
1. `search_fields` lists the fields that `?search=` looks in.
2. `ordering_fields` lists which fields clients may sort by.
3. A minus sign, like `-age`, sorts from highest to lowest.
4. `ordering` sets the default order.
5. If you set `filter_backends` on a view, include `DjangoFilterBackend` too when you also want field filters.

## Challenge
Add search and ordering to your books API and find all books with "python" in the title, newest first.

## Further reading
https://www.django-rest-framework.org/api-guide/filtering/#searchfilter
