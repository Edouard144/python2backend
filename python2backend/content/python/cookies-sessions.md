# Cookies and sessions

## Concept
Cookies are small pieces of data a browser stores and sends back. Sessions use them to remember a user.

## Real-world analogy
A cloakroom ticket: the ticket (cookie) is just a number, and the coats (your data) stay with the staff (server).

## Why it matters
HTTP forgets every request. Sessions are how a site knows you are still logged in.

## Code demonstration
    Server response:
    Set-Cookie: sessionid=abc123; HttpOnly; Secure

    Next request from the browser:
    Cookie: sessionid=abc123

## Step-by-step
1. After login, the server creates a session and stores it.
2. It sends the session ID in a cookie.
3. The browser attaches the cookie to every later request.
4. `HttpOnly` hides the cookie from JavaScript and `Secure` sends it only over HTTPS.

## Challenge
Open your browser developer tools, find the cookies of a site you are logged into and identify the session cookie.

## Further reading
https://developer.mozilla.org/en-US/docs/Web/HTTP/Cookies