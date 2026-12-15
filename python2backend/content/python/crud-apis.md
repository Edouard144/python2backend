# CRUD APIs

## Concept
A CRUD API lets clients create, read, update and delete a resource through HTTP.

## Real-world analogy
A library desk that lets you register, look up, edit and remove your membership card.

## Why it matters
Almost every backend feature is a CRUD API underneath, and this lesson ties together everything in Stage 7 so far.

## Code demonstration
    # models, serializer, viewset and router together
    class StudentViewSet(viewsets.ModelViewSet):
        queryset = Student.objects.all()
        serializer_class = StudentSerializer

    # trying it from the terminal
    curl http://127.0.0.1:8000/api/students/
    curl -X POST http://127.0.0.1:8000/api/students/ \
         -H "Content-Type: application/json" \
         -d '{"name": "Amina", "email": "amina@example.com"}'
    curl -X PATCH http://127.0.0.1:8000/api/students/1/ \
         -H "Content-Type: application/json" -d '{"age": 18}'
    curl -X DELETE http://127.0.0.1:8000/api/students/1/

## Step-by-step
1. `GET` lists or reads and returns 200.
2. `POST` creates and returns 201.
3. `PUT` or `PATCH` updates and returns 200.
4. `DELETE` removes and returns 204 with no body.
5. Invalid data returns 400 with the validation errors.

## Challenge
Build a complete API for books with all five operations, and try each with `curl`.

## Further reading
https://www.django-rest-framework.org/tutorial/6-viewsets-and-routers/