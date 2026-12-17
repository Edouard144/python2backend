# Performance optimization

## Concept
Performance optimization means measuring where your backend is slow and improving the biggest bottleneck first.

## Real-world analogy
A doctor who runs tests before prescribing, instead of guessing.

## Why it matters
Slow responses lose users and cost money, but guessing wastes time and adds complexity.

## Code demonstration
    # 1. measure
    import cProfile
    cProfile.run("slow_function()", sort="cumtime")

    # 2. fix the usual suspects
    Book.objects.select_related("author")      # fewer queries
    cache.set("report", data, timeout=300)     # reuse results
    paginator = PageNumberPagination           # smaller responses
    send_report.delay(user.id)                 # move work to Celery

## Step-by-step
1. Measure first: profile, count queries and time requests.
2. Fix the largest cost before anything else.
3. The usual wins: fewer queries, indexes, caching, pagination and background tasks.
4. Measure again to confirm the change helped.
5. Stop when the speed is good enough for your users.

## Challenge
Pick your slowest endpoint, measure it, make one change and report the before and after times.

## Further reading
https://docs.djangoproject.com/en/stable/topics/performance/
