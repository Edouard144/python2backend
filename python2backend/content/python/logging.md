# Logging

## Concept
Logging records what your application is doing, so you can understand problems after they happen.

## Real-world analogy
A flight recorder: you hope never to need it, but you cannot investigate a crash without it.

## Why it matters
In production you cannot attach a debugger. Logs are often your only evidence.

## Code demonstration
    import logging

    logger = logging.getLogger(__name__)

    def transfer(from_id, to_id, amount):
        logger.info("Transfer started: %s -> %s (%s)", from_id, to_id, amount)
        try:
            ...
        except Exception:
            logger.exception("Transfer failed")
            raise

## Step-by-step
1. Use `logging`, not `print`.
2. Levels from least to most serious: DEBUG, INFO, WARNING, ERROR, CRITICAL.
3. `logger.exception` records the full traceback.
4. Never log passwords, tokens or personal data.
5. In containers, write logs to the console and let the platform collect them.

## Challenge
Configure Django's `LOGGING` setting to write errors to a file and trigger one on purpose.

## Further reading
https://docs.python.org/3/howto/logging.html
