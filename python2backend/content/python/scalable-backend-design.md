# Scalable backend design

## Concept
Scalable design means building a system that keeps working well as users and data grow.

## Real-world analogy
A restaurant that can add more cooks and more tables, instead of one chef doing everything.

## Why it matters
Success should not crash your app. Growth is much cheaper to plan for than to rescue.

## Code demonstration
    Users
      |
    Load balancer
      |------------|------------|
    web 1        web 2        web 3      (stateless app servers)
      |------------|------------|
      Redis cache      Celery workers
              \          /
            PostgreSQL (primary + read replica)
              |
         Object storage for uploaded files

## Step-by-step
1. Keep app servers stateless, so you can run as many copies as you need.
2. Store sessions, cache and files in shared services, not on one server's disk.
3. Move slow work to background workers.
4. Cache reads, paginate lists and index your queries.
5. The database is usually the hardest part to scale, so optimise it first.
6. Add monitoring, so you know what to scale before users complain.

## Challenge
Draw the architecture of a project of yours for 100,000 users, and mark its single points of failure.

## Further reading
https://docs.djangoproject.com/en/stable/topics/performance/
