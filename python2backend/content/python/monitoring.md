# Monitoring

## Concept
Monitoring watches your running system and alerts you when it is unhealthy.

## Real-world analogy
A hospital monitor: it tracks vital signs and sounds an alarm before the patient collapses.

## Why it matters
You should learn about an outage from an alert, not from angry users.

## Code demonstration
    # a simple health-check endpoint
    from django.db import connection
    from django.http import JsonResponse

    def health(request):
        try:
            connection.ensure_connection()
            return JsonResponse({"status": "ok"})
        except Exception:
            return JsonResponse({"status": "database down"}, status=503)

## Step-by-step
1. Track the basics: uptime, error rate, response time, CPU, memory and disk.
2. A health endpoint lets tools check that the app and database are alive.
3. Error trackers such as Sentry report exceptions with context.
4. Alert on symptoms users feel, and avoid alerts so frequent that people ignore them.

## Challenge
Add a health endpoint to a project and check it every minute with a free uptime monitor.

## Further reading
https://docs.sentry.io/platforms/python/integrations/django/
