# APIs

## Concept
An API is a defined way for one program to ask another program for data or actions.

## Real-world analogy
A restaurant menu: it lists what you can order and how, without showing the kitchen.

## Why it matters
Mobile apps, websites and other services all talk to your backend through its API.

## Code demonstration
    import json
    import urllib.request

    url = "https://api.github.com/users/octocat"
    with urllib.request.urlopen(url) as response:
        user = json.load(response)

    print(user["login"], user["public_repos"])

## Step-by-step
1. The program sends a request to a URL.
2. The server replies with JSON.
3. `json.load` turns it into a dictionary.
4. Public APIs often limit how many requests you can make.

## Challenge
Pick a free public API, fetch one resource and print three fields from the result.

## Further reading
https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Client-side_web_APIs/Introduction