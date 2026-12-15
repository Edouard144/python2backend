# HTTP and HTTPS

## Concept
HTTP is the set of rules clients and servers use to exchange web data. HTTPS is HTTP with encryption.

## Real-world analogy
HTTP is a postcard that anyone can read on the way. HTTPS is a sealed, locked envelope.

## Why it matters
Passwords and personal data must never travel over plain HTTP.

## Code demonstration
    import urllib.request

    with urllib.request.urlopen("https://example.com") as response:
        print(response.status)
        print(response.read()[:100])

## Step-by-step
1. The client sends an HTTP request to the server.
2. The server sends back an HTTP response.
3. With HTTPS, a certificate proves the server's identity and the data is encrypted.
4. Use HTTPS everywhere in production.

## Challenge
Visit three websites. Which use HTTPS? What does your browser show when one does not?

## Further reading
https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview