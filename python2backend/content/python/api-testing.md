# API testing

## Concept
API tests call your endpoints and check the status codes and data that come back.

## Real-world analogy
A mystery shopper who tries every service and reports what happened.

## Why it matters
Tests catch broken endpoints and permission mistakes before users do.

## Code demonstration
    from django.contrib.auth.models import User
    from rest_framework.test import APITestCase

    class StudentAPITests(APITestCase):
        def setUp(self):
            self.user = User.objects.create_user("amina", password="secret123")

        def test_anonymous_cannot_create(self):
            response = self.client.post("/api/students/", {"name": "Eric"})
            self.assertEqual(response.status_code, 401)

        def test_user_can_create(self):
            self.client.force_authenticate(self.user)
            data = {"name": "Eric", "email": "eric@example.com"}
            response = self.client.post("/api/students/", data, format="json")
            self.assertEqual(response.status_code, 201)

## Step-by-step
1. `APITestCase` provides `self.client`, which acts like an API consumer.
2. `force_authenticate` logs in without a password or token.
3. Use `format="json"` to send a JSON body.
4. Test failures too: bad data, missing login, forbidden users.

## Challenge
Write tests that check a user cannot delete another user's task.

## Further reading
https://www.django-rest-framework.org/api-guide/testing/
