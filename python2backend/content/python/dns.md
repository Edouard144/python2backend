# DNS fundamentals

## Concept
DNS translates human-friendly names like `python.org` into the IP addresses computers use.

## Real-world analogy
A phone book: you look up a name to find the number.

## Why it matters
Deploying a backend means pointing a domain name to your server's address through DNS.

## Code demonstration
    import socket

    for name in ["python.org", "github.com"]:
        print(name, "->", socket.gethostbyname(name))

## Step-by-step
1. You type a domain name.
2. Your computer asks a DNS server for its IP address.
3. The answer is cached so the next lookup is faster.
4. Common records: `A` (name to IPv4 address), `CNAME` (alias to another name).

## Challenge
Run `nslookup github.com` in your terminal and identify the IP address in the answer.

## Further reading
https://developer.mozilla.org/en-US/docs/Glossary/DNS