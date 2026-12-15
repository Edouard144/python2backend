# Django admin

## Concept
The admin is a ready-made website for managing your data, generated from your models.

## Real-world analogy
A control room for your application, built for you for free.

## Why it matters
You can add, edit and delete records from day one, without writing any interface.

## Code demonstration
    python manage.py createsuperuser

    # students/admin.py
    from django.contrib import admin
    from .models import Student

    @admin.register(Student)
    class StudentAdmin(admin.ModelAdmin):
        list_display = ("name", "email", "age")
        search_fields = ("name", "email")

## Step-by-step
1. `createsuperuser` makes an administrator account.
2. `register` shows the model in the admin.
3. `list_display` and `search_fields` customise the list page.
4. Open http://127.0.0.1:8000/admin/ and log in.

## Challenge
Register your `Book` model, add five books in the admin and search for one.

## Further reading
https://docs.djangoproject.com/en/stable/ref/contrib/admin/