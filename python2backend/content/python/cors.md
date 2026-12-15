# CORS

## Concept
CORS is a browser rule that blocks a web page from calling a different website unless that website allows it.

## Real-world analogy
A building guard who only lets in visitors named on the approved list.

## Why it matters
Your frontend and backend often live on different addresses, so the backend must explicitly allow the frontend.

## Code demonstration
    Request from https://myapp.com to https://api.example.com

    Response header from the server:
    Access-Control-Allow-Origin: https://myapp.com

## Step-by-step
1. The browser adds an `Origin` header to cross-site requests.
2. The server answers with the origins it allows.
3. If the origin is not allowed, the browser blocks the response.
4. CORS is enforced by browsers only, so it does not protect your API from other programs.

## Challenge
Explain why allowing every origin with `*` is risky for an API that uses cookies.

## Further reading
https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS