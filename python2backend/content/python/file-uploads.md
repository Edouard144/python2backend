# File uploads

## Concept
File uploads let clients send images and documents to your API using multipart form data.

## Real-world analogy
Handing a document across a desk along with the form.

## Why it matters
Profile pictures, receipts and attachments are common features.

## Code demonstration
    # models.py
    class Profile(models.Model):
        user = models.OneToOneField(User, on_delete=models.CASCADE)
        photo = models.ImageField(upload_to="photos/")

    # serializers.py
    class ProfileSerializer(serializers.ModelSerializer):
        class Meta:
            model = Profile
            fields = ["id", "photo"]

        def validate_photo(self, value):
            if value.size > 2 * 1024 * 1024:
                raise serializers.ValidationError("Image must be under 2 MB.")
            return value

    # upload with curl
    curl -X POST http://127.0.0.1:8000/api/profiles/ \
         -H "Authorization: Bearer <token>" \
         -F "photo=@me.jpg"

## Step-by-step
1. Configure `MEDIA_ROOT` and `MEDIA_URL`.
2. Clients send `multipart/form-data`, not JSON.
3. DRF's default parsers handle multipart requests.
4. Always limit file size and check the type, because uploads are a common attack route.

## Challenge
Build an endpoint that accepts a book cover image and rejects files over 1 MB.

## Further reading
https://www.django-rest-framework.org/api-guide/parsers/
