# Requests and responses

## Concept
Every web interaction is a request from the client followed by a response from the server.

## Real-world analogy
Filling in a form (request) and receiving a stamped reply (response).

## Why it matters
When you build APIs you read requests and craft responses all day.

## Code demonstration
    GET /students/1 HTTP/1.1
    Host: api.example.com
    Accept: application/json

    HTTP/1.1 200 OK
    Content-Type: application/json

    {"id": 1, "name": "Amina"}

## Step-by-step
1. A request has a method, a path, headers and sometimes a body.
2. A response has a status code, headers and usually a body.
3. The first block above is the request, the second is the response.
4. Each request is independent. The server does not remember the previous one by default.

## Challenge
Open your browser developer tools (F12), go to the Network tab, load a page and inspect one request and its response.

## Further reading
https://developer.mozilla.org/en-US/docs/Web/HTTP/Messages