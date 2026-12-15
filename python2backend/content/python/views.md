# Views

## Concept
A view is Python code that receives a request and returns a response.

## Real-world analogy
A shop assistant who listens to what you need, fetches it and hands it over.

## Why it matters
Views hold your application's logic, so almost every feature touches one.

## Code demonstration
    from django.http import HttpResponse, JsonResponse
    from django.shortcuts import get_object_or_404

    def hello(request):
        return HttpResponse("Hello")

    def student_detail(request, pk):
        student = get_object_or_404(Student, pk=pk)
        return JsonResponse({"id": student.pk, "name": student.name})

## Step-by-step
1. The first argument is always `request`.
2. URL captures like `pk` arrive as extra arguments.
3. The view must return a response object.
4. `get_object_or_404` returns a 404 page when nothing matches.

## Challenge
Write a view that returns the current date as JSON and connect it to a URL.

## Further reading
https://docs.djangoproject.com/en/stable/topics/http/views/