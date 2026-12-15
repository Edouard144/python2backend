# Static and media files

## Concept
Static files are files you ship with your code (CSS, JavaScript, logos). Media files are files users upload.

## Real-world analogy
Static files are the posters on a school wall. Media files are the photos students hand in.

## Why it matters
Almost every real site needs styling and uploaded images, and Django treats the two differently.

## Code demonstration
    # settings.py
    STATIC_URL = "static/"
    STATIC_ROOT = BASE_DIR / "staticfiles"
    MEDIA_URL = "media/"
    MEDIA_ROOT = BASE_DIR / "media"

    # models.py
    photo = models.ImageField(upload_to="photos/")

    <!-- template -->
    {% load static %}
    <link rel="stylesheet" href="{% static 'css/site.css' %}">

## Step-by-step
1. Put your CSS and images in a `static/` folder inside an app.
2. `{% static %}` builds the correct URL.
3. Uploaded files are saved under `MEDIA_ROOT`.
4. In production, a web server or storage service serves these files, not Django.
5. `ImageField` needs the Pillow package: `pip install pillow`.

## Challenge
Add a stylesheet to one of your pages, then add an image upload field to a model.

## Further reading
https://docs.djangoproject.com/en/stable/howto/static-files/