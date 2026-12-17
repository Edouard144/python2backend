# Asynchronous programming

## Concept
Async programming lets one program switch to other work while it waits, for example for a network reply.

## Real-world analogy
A waiter serving many tables: while the kitchen cooks one order, they take another.

## Why it matters
Servers spend most of their time waiting on databases and networks. Async lets them handle many connections efficiently.

## Code demonstration
    import asyncio

    async def fetch(name, seconds):
        print(f"{name} started")
        await asyncio.sleep(seconds)
        print(f"{name} finished")
        return name

    async def main():
        results = await asyncio.gather(fetch("a", 2), fetch("b", 2), fetch("c", 2))
        print(results)

    asyncio.run(main())

## Step-by-step
1. `async def` defines a coroutine.
2. `await` pauses it until the result is ready, letting others run.
3. `gather` runs several coroutines together, so this takes about 2 seconds, not 6.
4. Async helps with waiting (input/output), not heavy calculation.
5. Mixing blocking code into async code freezes everything, so use async-friendly libraries.

## Challenge
Change the example so that three tasks of 1, 2 and 3 seconds finish in about 3 seconds total, and print the time taken.

## Further reading
https://docs.python.org/3/library/asyncio.html
