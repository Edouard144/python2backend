# API views

## Concept
API views receive requests, use serializers and return responses. You can write them as functions or classes.

## Real-world analogy
A clerk who takes a request, checks the form, handles it and replies.

## Why it matters
This is where your API's behaviour lives, and the class-based style is the base for everything after.

## Code demonstration
    from rest_framework.views import APIView
    from rest_framework.response import Response
    from rest_framework import status
    from .models import Student
    from .serializers import StudentSerializer

    class StudentList(APIView):
        def get(self, request):
            students = Student.objects.all()
            return Response(StudentSerializer(students, many=True).data)

        def post(self, request):
            serializer = StudentSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

## Step-by-step
1. Each HTTP method becomes a method on the class.
2. `many=True` serializes a list of objects.
3. `request.data` holds the parsed JSON body.
4. `raise_exception=True` returns a 400 response with the errors automatically.

## Challenge
Add a `StudentDetail` view with `get` that returns one student or a 404.

## Further reading
https://www.django-rest-framework.org/api-guide/views/