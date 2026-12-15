# Understanding Django architecture

## Concept
Django splits a web app into three parts: Models (data), Templates (what the user sees) and Views (the logic connecting them). This pattern is called MTV.

## Real-world analogy
A restaurant: the pantry (models), the dining table presentation (templates) and the chef taking the order (views).

## Why it matters
Knowing where each piece of code belongs makes projects easy to navigate and debug.

## Code demonstration
    Browser request
        -> urls.py        (which view?)
        -> views.py       (logic)
        -> models.py      (database)
        -> template.html  (page)
        -> Browser response

## Step-by-step
1. `urls.py` matches the requested address to a view.
2. The view asks the models for data.
3. The view passes the data to a template.
4. The rendered page is returned to the browser.

## Challenge
For the request "show all books", write which file handles each step.

## Further reading
https://docs.djangoproject.com/en/stable/faq/general/#django-appears-to-be-a-mvc-framework-but-you-call-the-controller-the-view-and-the-view-the-template-how-come-you-don-t-use-the-standard-names