# Headers and request bodies

## Concept
Headers carry information about a request or response. The body carries the actual data.

## Real-world analogy
The envelope (sender, type of mail) versus the letter inside.

## Why it matters
Authentication tokens, content types and caching are all controlled through headers.

## Code demonstration
    import json
    import urllib.request

    data = json.dumps({"name": "Amina"}).encode()
    request = urllib.request.Request(
        "https://httpbin.org/post",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request) as response:
        print(json.load(response))

## Step-by-step
1. `Content-Type` says what format the body is in.
2. `Authorization` carries credentials or tokens.
3. The body is only used with methods like `POST`, `PUT` and `PATCH`.
4. `httpbin.org` echoes back what you send, which is useful for testing.

## Challenge
Send a POST request with your own JSON, then read the echoed headers in the reply.

## Further reading
https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers