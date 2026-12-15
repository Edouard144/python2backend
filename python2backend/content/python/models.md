# Models

## Concept
A model is a Python class that describes one table in your database.

## Real-world analogy
A blank registration form: it defines which fields every record must have.

## Why it matters
Models are the heart of a Django app. Everything else reads or writes data through them.

## Code demonstration
    # students/models.py
    from django.db import models

    class Student(models.Model):
        name = models.CharField(max_length=100)
        email = models.EmailField(unique=True)
        age = models.PositiveIntegerField(null=True, blank=True)
        created_at = models.DateTimeField(auto_now_add=True)

        def __str__(self):
            return self.name

## Step-by-step
1. Each class attribute becomes a column.
2. Field types such as `CharField` set the data type and rules.
3. Django adds an `id` primary key automatically.
4. `__str__` controls how an object is displayed, for example in the admin.

## Challenge
Create a `Book` model with a title, author and published year.

## Further reading
https://docs.djangoproject.com/en/stable/topics/db/models/