# Background tasks

## Concept
A background task is slow work that runs outside the request, so the user does not wait for it.

## Real-world analogy
A restaurant takes your order quickly, then the kitchen works on it while you sit down.

## Why it matters
Sending emails, resizing images or generating reports inside a request makes your API slow and fragile.

## Code demonstration
    # bad: the user waits for the email to send
    def register(request):
        user = create_user(request.data)
        send_welcome_email(user)      # takes 3 seconds
        return Response(status=201)

    # better: queue it and respond immediately
    def register(request):
        user = create_user(request.data)
        queue.enqueue(send_welcome_email, user.id)
        return Response(status=201)

## Step-by-step
1. The request handler does the quick part and responds.
2. The slow job is placed on a queue.
3. A separate worker process takes jobs from the queue and runs them.
4. Pass IDs to tasks, not whole objects, and re-load the data in the worker.
5. Tasks can fail, so they must be safe to retry.

## Challenge
List three features of a school system that should run in the background, and say why.

## Further reading
https://docs.djangoproject.com/en/stable/topics/async/
