# Caching and Redis

## Concept
Caching stores the result of expensive work so it can be reused. Redis is a fast in-memory store often used for this.

## Real-world analogy
Writing a frequently asked answer on a sticky note instead of researching it each time.

## Why it matters
Reading from memory is far faster than querying a database or calling another service.

## Code demonstration
    pip install redis

    # settings.py
    CACHES = {
        "default": {
            "BACKEND": "django.core.cache.backends.redis.RedisCache",
            "LOCATION": "redis://127.0.0.1:6379",
        }
    }

    from django.core.cache import cache

    def top_students():
        result = cache.get("top_students")
        if result is None:
            result = list(Student.objects.order_by("-score")[:10])
            cache.set("top_students", result, timeout=300)
        return result

## Step-by-step
1. Look in the cache first.
2. On a miss, do the real work and store the result with a timeout.
3. The timeout (here 300 seconds) limits how stale data can get.
4. Delete the key when the underlying data changes, or accept short staleness.
5. Never cache data that differs per user under a shared key.

## Challenge
Cache a slow query for 60 seconds and time the first and second request.

## Further reading
https://docs.djangoproject.com/en/stable/topics/cache/
