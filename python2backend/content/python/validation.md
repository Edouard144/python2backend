# Validation

## Concept
Validation checks incoming data and rejects it, with clear messages, before it is saved.

## Real-world analogy
A teacher who checks homework is complete before accepting it.

## Why it matters
Clients send wrong, missing or malicious data. Validation keeps your database clean.

## Code demonstration
    from rest_framework import serializers

    class StudentSerializer(serializers.ModelSerializer):
        class Meta:
            model = Student
            fields = ["id", "name", "email", "age"]

        def validate_age(self, value):
            if value < 5:
                raise serializers.ValidationError("Student must be at least 5.")
            return value

        def validate(self, data):
            if data["name"].lower() in data["email"].lower():
                raise serializers.ValidationError("Email must not contain the name.")
            return data

## Step-by-step
1. `validate_<field>` checks one field.
2. `validate` checks several fields together.
3. Raise `ValidationError` with a helpful message.
4. DRF returns a 400 response listing every error.

## Challenge
Add a rule that a book's published year cannot be in the future.

## Further reading
https://www.django-rest-framework.org/api-guide/serializers/#validation
