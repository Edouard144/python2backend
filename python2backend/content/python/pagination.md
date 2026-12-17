# Pagination

## Concept
Pagination splits a long list into small pages that clients request one at a time.

## Real-world analogy
A book has pages. You do not read it all at once.

## Why it matters
Returning 100,000 rows in one response is slow and can crash clients and servers.

## Code demonstration
    # settings.py
    REST_FRAMEWORK = {
        "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
        "PAGE_SIZE": 20,
    }

    # custom page size
    from rest_framework.pagination import PageNumberPagination

    class StudentPagination(PageNumberPagination):
        page_size = 10
        page_size_query_param = "page_size"
        max_page_size = 100

    # request
    GET /api/students/?page=2

## Step-by-step
1. With pagination on, responses contain `count`, `next`, `previous` and `results`.
2. `?page=2` asks for the second page.
3. `max_page_size` stops clients requesting huge pages.
4. `LimitOffsetPagination` and `CursorPagination` are alternatives for other needs.

## Challenge
Create 50 books, paginate by 10 and follow the `next` link until the end.

## Further reading
https://www.django-rest-framework.org/api-guide/pagination/
