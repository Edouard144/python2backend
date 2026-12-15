# Templates

## Concept
A template is an HTML file with placeholders that Django fills with real data.

## Real-world analogy
A printed certificate with blank spaces for the name and date.

## Why it matters
Templates keep HTML separate from Python code, so designers and developers can work independently.

## Code demonstration
    # views.py
    from django.shortcuts import render

    def student_list(request):
        students = [{"name": "Amina"}, {"name": "Eric"}]
        return render(request, "students/list.html", {"students": students})

    <!-- templates/students/list.html -->
    <h1>Students</h1>
    <ul>
      {% for s in students %}
        <li>{{ s.name }}</li>
      {% empty %}
        <li>No students yet</li>
      {% endfor %}
    </ul>

## Step-by-step
1. `render` combines a template with a dictionary of data.
2. `{{ variable }}` prints a value.
3. `{% ... %}` runs logic such as loops and conditions.
4. Django escapes values automatically, which helps prevent XSS.

## Challenge
Create a template that lists three books and shows "No books" when the list is empty.

## Further reading
https://docs.djangoproject.com/en/stable/topics/templates/