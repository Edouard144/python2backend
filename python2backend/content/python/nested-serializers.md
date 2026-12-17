# Nested serializers

## Concept
A nested serializer shows related objects inside another object's JSON.

## Real-world analogy
A class register that lists each student's details under the class, not just their ID numbers.

## Why it matters
Clients often need an object and its relations in one request.

## Code demonstration
    class BookSerializer(serializers.ModelSerializer):
        class Meta:
            model = Book
            fields = ["id", "title"]

    class AuthorSerializer(serializers.ModelSerializer):
        books = BookSerializer(many=True, read_only=True)

        class Meta:
            model = Author
            fields = ["id", "name", "books"]

    # viewset: avoid one query per author
    queryset = Author.objects.prefetch_related("books")

## Step-by-step
1. Declare the related serializer as a field. Use `many=True` for lists.
2. `read_only=True` keeps it simple. Writable nesting needs custom `create` and `update`.
3. The related name (`books`) must match the model relation.
4. `prefetch_related` and `select_related` prevent the N+1 query problem.

## Challenge
Return each class with its list of students, then count the queries with and without `prefetch_related`.

## Further reading
https://www.django-rest-framework.org/api-guide/relations/#nested-relationships
