# Forms

## Concept
Django forms collect user input, check that it is valid and show clear errors.

## Real-world analogy
A receptionist who checks every form is filled in correctly before accepting it.

## Why it matters
User input can never be trusted. Forms validate it before it reaches your database.

## Code demonstration
    # students/forms.py
    from django import forms
    from .models import Student

    class StudentForm(forms.ModelForm):
        class Meta:
            model = Student
            fields = ["name", "email", "age"]

    # views.py
    def student_create(request):
        form = StudentForm(request.POST or None)
        if form.is_valid():
            form.save()
            return redirect("student-list")
        return render(request, "students/form.html", {"form": form})

## Step-by-step
1. `ModelForm` builds a form from a model automatically.
2. `is_valid()` runs every validation rule.
3. `save()` writes the data to the database.
4. In the template, include `{% csrf_token %}` inside every POST form.

## Challenge
Build a form to add a book, and show an error message when the title is empty.

## Further reading
https://docs.djangoproject.com/en/stable/topics/forms/