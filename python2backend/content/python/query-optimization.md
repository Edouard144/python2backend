# Query optimization

## Concept
Query optimization means finding slow or wasteful queries in your application and rewriting them.

## Real-world analogy
Making one trip to the shop with a full list, instead of walking there once for every item.

## Why it matters
The most common cause of slow Django apps is making far too many database queries.

## Code demonstration
    # N+1 problem: one query for books, then one per book for its author
    for book in Book.objects.all():
        print(book.author.name)

    # fixed: one joined query
    for book in Book.objects.select_related("author"):
        print(book.author.name)

    # many-to-many or reverse relations
    Author.objects.prefetch_related("books")

    # fetch only what you need
    Book.objects.only("title")
    Book.objects.values_list("title", flat=True)

    # see the queries
    from django.db import connection
    print(len(connection.queries))

## Step-by-step
1. `select_related` joins single-valued relations (foreign keys).
2. `prefetch_related` runs one extra query for many-valued relations.
3. `only`, `values` and `values_list` avoid loading unused columns.
4. Use `.exists()` and `.count()` instead of loading whole lists.
5. In development, `connection.queries` (with `DEBUG = True`) shows every query run.

## Challenge
Write a view with an N+1 problem, count its queries, fix it and count again.

## Further reading
https://docs.djangoproject.com/en/stable/topics/db/optimization/
