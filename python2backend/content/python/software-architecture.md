# Software architecture

## Concept
Software architecture is how a system is divided into parts, and the rules for how those parts talk to each other.

## Real-world analogy
A city plan: districts, roads and utilities decided before the buildings go up.

## Why it matters
Good structure lets many people change a large codebase without breaking it. Poor structure makes every change risky.

## Code demonstration
    # keep business rules out of views and models
    # services.py
    def enroll_student(student, course):
        if course.is_full():
            raise ValueError("Course is full")
        return Enrollment.objects.create(student=student, course=course)

    # views.py: thin, only handles HTTP
    def enroll(request, course_id):
        enroll_student(request.user.student, get_object_or_404(Course, pk=course_id))
        return redirect("course-detail", course_id)

## Step-by-step
1. Separate concerns: HTTP handling, business rules and data access.
2. Each module should have one clear job.
3. Depend on stable interfaces (abstraction), not on details.
4. Start simple. A well-organised monolith beats premature microservices.
5. Record big decisions and their reasons, so others know why.

## Challenge
Take one fat view from a project and move its business logic into a service function with a test.

## Further reading
https://docs.djangoproject.com/en/stable/intro/reusable-apps/
