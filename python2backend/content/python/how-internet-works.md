# How the internet works

## Concept
The internet is a worldwide network of computers that send each other small pieces of data called packets.

## Real-world analogy
The postal system: your message is split into parcels, each travels through many sorting offices, and they are reassembled at the destination.

## Why it matters
Every backend you build lives on this network. Understanding it explains speed, errors and security.

## Code demonstration
    import socket

    print(socket.gethostname())
    print(socket.gethostbyname("python.org"))

## Step-by-step
1. Every device on the network has an IP address.
2. Data is split into packets and routed through many machines.
3. The receiving computer puts the packets back in order.
4. `gethostbyname` asks the network for the address of a name.

## Challenge
Run `ping python.org` in your terminal. What do the times in milliseconds mean?

## Further reading
https://developer.mozilla.org/en-US/docs/Learn/Common_questions/Web_mechanics/How_does_the_Internet_work