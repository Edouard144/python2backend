# Clients and servers

## Concept
A client asks for something. A server listens and answers.

## Real-world analogy
A customer and a waiter: the customer orders, the waiter brings the food.

## Why it matters
Your backend is the server. Browsers, mobile apps and other programs are its clients.

## Code demonstration
    from http.server import HTTPServer, BaseHTTPRequestHandler

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Hello from my server")

    HTTPServer(("localhost", 8000), Handler).serve_forever()

## Step-by-step
1. Run the code. Your computer is now a server on port 8000.
2. Open http://localhost:8000 in a browser. The browser is the client.
3. The server runs `do_GET` for each request.
4. Press Ctrl+C to stop it.

## Challenge
Change the message, then make the server return different text for the paths `/about` and `/contact`.

## Further reading
https://developer.mozilla.org/en-US/docs/Learn/Server-side/First_steps/Client-Server_overview