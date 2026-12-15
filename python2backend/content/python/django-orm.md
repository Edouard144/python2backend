# Django ORM

## Concept
The ORM lets you read and write the database using Python instead of writing SQL.

## Real-world analogy
Asking a translator to speak to the database for you.

## Why it matters
You write less code, avoid many SQL mistakes and can switch databases more easily.

## Code demonstration
    # create
    student = Student.objects.create(name="Amina", email="amina@example.com")

    # read
    Student.objects.all()
    Student.objects.filter(age__gte=17).order_by("name")
    Student.objects.get(pk=1)

    # update
    student.age = 18
    student.save()

    # delete
    student.delete()

## Step-by-step
1. `objects` is the manager that talks to the database.
2. `filter` returns many rows, `get` returns exactly one.
3. `age__gte=17` means "age greater than or equal to 17".
4. Queries are lazy: the database runs them only when you use the result.

## Challenge
Using the Django shell (`python manage.py shell`), create three students and print only those older than 16.

## Further reading
https://docs.djangoproject.com/en/stable/topics/db/queries/