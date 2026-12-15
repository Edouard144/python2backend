# HTTP status codes

## Concept
A status code is a three-digit number telling the client how the request went.

## Real-world analogy
A delivery notice: delivered, address not found, or the courier had an accident.

## Why it matters
Correct codes help clients react properly and make APIs easier to debug.

## Code demonstration
    200 OK                      request succeeded
    201 Created                 a new resource was created
    204 No Content              success, nothing to return
    400 Bad Request             the client sent invalid data
    401 Unauthorized            not logged in
    403 Forbidden               logged in but not allowed
    404 Not Found               resource does not exist
    500 Internal Server Error   the server failed

## Step-by-step
1. 2xx means success.
2. 3xx means redirection.
3. 4xx means the client made a mistake.
4. 5xx means the server made a mistake.

## Challenge
Which code should an API return when a user tries to delete a book that does not exist? When the user is not logged in?

## Further reading
https://developer.mozilla.org/en-US/docs/Web/HTTP/Status