# Database transactions

## Concept
A transaction groups several database changes so that either all of them happen or none do.

## Real-world analogy
Moving money between accounts: taking it from one and adding it to the other must both succeed, or neither.

## Why it matters
Without transactions, a crash halfway leaves your data inconsistent.

## Code demonstration
    from django.db import transaction

    def transfer(from_account, to_account, amount):
        with transaction.atomic():
            from_account.balance -= amount
            from_account.save()
            if from_account.balance < 0:
                raise ValueError("Insufficient funds")
            to_account.balance += amount
            to_account.save()

    # lock rows to prevent two requests changing the same balance at once
    with transaction.atomic():
        account = Account.objects.select_for_update().get(pk=1)

## Step-by-step
1. `transaction.atomic()` starts a transaction.
2. If an exception is raised inside, every change is rolled back.
3. If the block finishes normally, the changes are committed.
4. `select_for_update` locks rows until the transaction ends.
5. Keep transactions short, because they hold locks.

## Challenge
Write a transfer function, make it fail halfway on purpose and confirm no balance changed.

## Further reading
https://docs.djangoproject.com/en/stable/topics/db/transactions/
