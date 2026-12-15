# Testing Django applications

## Concept
Django gives you a test framework that creates a temporary database and a test client for your views.

## Real-world analogy
A crash-test dummy: you try dangerous situations without risking real users.

## Why it matters
Tests let you change code, upgrade Django and deploy with confidence.

## Code demonstration
    # students/tests.py
    from django.test import TestCase
    from django.urls import reverse
    from .models import Student

    class StudentTests(TestCase):
        def setUp(self):
            Student.objects.create(name="Amina", email="amina@example.com")

        def test_list_page_shows_student(self):
            response = self.client.get(reverse("student-list"))
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, "Amina")

    # run
    python manage.py test

## Step-by-step
1. Tests use a separate, empty database, so your real data is safe.
2. `setUp` prepares data for each test.
3. `self.client` pretends to be a browser.
4. Test success cases and failure cases, such as a missing page or a forbidden user.

## Challenge
Write a test that checks a logged-out user is redirected away from a protected page.

## Further reading
https://docs.djangoproject.com/en/stable/topics/testing/