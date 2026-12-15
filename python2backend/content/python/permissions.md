# Authorization and permissions

## Concept
Permissions decide what each logged-in user is allowed to do.

## Real-world analogy
A school badge: students open classrooms, teachers also open the staff room.

## Why it matters
Being logged in is not enough. Users must only reach what they are allowed to.

## Code demonstration
    from django.contrib.auth.decorators import permission_required

    @permission_required("students.delete_student", raise_exception=True)
    def student_delete(request, pk):
        ...

    # in a template
    {% if perms.students.add_student %}
      <a href="{% url 'student-create' %}">Add student</a>
    {% endif %}

## Step-by-step
1. Django creates add, change, delete and view permissions for every model.
2. Assign them to users or to groups, such as "Teachers".
3. `raise_exception=True` returns a 403 instead of redirecting to login.
4. Check permissions in views and in templates.

## Challenge
Create a "Teachers" group that can add students, and test with a user inside and outside the group.

## Further reading
https://docs.djangoproject.com/en/stable/topics/auth/default/#permissions-and-authorization