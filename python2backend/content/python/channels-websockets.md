# Django Channels and WebSockets

## Concept
WebSockets keep a connection open so the server and client can send messages to each other at any time. Django Channels adds this to Django.

## Real-world analogy
A phone call, compared with HTTP's letters where you must send a request to get any reply.

## Why it matters
Chat, live notifications and dashboards need the server to push data without being asked.

## Code demonstration
    pip install channels daphne

    # consumers.py
    from channels.generic.websocket import AsyncJsonWebsocketConsumer

    class NotificationConsumer(AsyncJsonWebsocketConsumer):
        async def connect(self):
            await self.channel_layer.group_add("notifications", self.channel_name)
            await self.accept()

        async def disconnect(self, code):
            await self.channel_layer.group_discard("notifications", self.channel_name)

        async def notify(self, event):
            await self.send_json({"message": event["message"]})

    # routing.py
    from django.urls import path
    websocket_urlpatterns = [path("ws/notifications/", NotificationConsumer.as_asgi())]

## Step-by-step
1. A consumer is like a view for WebSocket connections.
2. `connect` runs when a client opens the connection, and `accept` allows it.
3. Groups let you send one message to many connected clients.
4. A channel layer (usually Redis) shares messages between server processes.
5. Run the project with an ASGI server such as Daphne or Uvicorn.
6. Authenticate connections, just like normal requests.

## Challenge
Build a page that shows a message instantly when you send it from another browser tab.

## Further reading
https://channels.readthedocs.io/en/stable/
