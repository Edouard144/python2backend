# Serializers

## Concept
A serializer converts model objects to JSON, and converts incoming JSON back into validated data.

## Real-world analogy
A translator who turns your database records into a language every client understands, and back again.

## Why it matters
Serializers are the core of every DRF API: they control what you expose and what you accept.

## Code demonstration
    # students/serializers.py
    from rest_framework import serializers
    from .models import Student

    class StudentSerializer(serializers.ModelSerializer):
        class Meta:
            model = Student
            fields = ["id", "name", "email", "age"]

    # in the Django shell
    student = Student.objects.first()
    print(StudentSerializer(student).data)

## Step-by-step
1. `ModelSerializer` builds fields from your model automatically.
2. `fields` lists exactly what is exposed. Never leak passwords or private fields.
3. `Serializer(obj).data` gives a dictionary ready for JSON.
4. `Serializer(data=...)` with `is_valid()` checks incoming data.

## Challenge
Write a serializer for a `Book` model that exposes only the title and author.

## Further reading
https://www.django-rest-framework.org/api-guide/serializers/