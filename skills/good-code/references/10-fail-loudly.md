# 10. Fail loudly, with context

Never swallow errors. A failure says what broke, where, and with which input.

## While writing

**1. Never swallow and carry on.** Flag `except: pass`, `except Exception: return None`, `rescue => e; log; nil`, and an early `return` on a lookup that found nothing. Raise the repository's error, with the id that failed.

*Flag* — an unknown subscription vanishes silently:
```python
def renew(subscription_id):
    subscription = SUBSCRIPTIONS.get(subscription_id)
    if subscription is None:
        return
```

*Write instead:*
```python
def renew(subscription_id):
    subscription = SUBSCRIPTIONS.get(subscription_id)
    if subscription is None:
        raise SubscriptionNotFound(f"unknown subscription {subscription_id}")
```

**2. Errors carry context, never secrets.** Include safe ids, the stage and the error class. Flag raw user input, tokens or model text in messages and logs.

**3. Decide what each failure does.** Stop, retry, degrade, skip or hand to a person, on purpose. Flag a blanket catch that treats a typo and an outage the same way.

**4. One bad item fails on its own.** In batches, record the failed item and keep going only if the rest is still correct, then report the failures.

## When reviewing

- Any catch that swallows, logs and carries on, or returns nothing to hide a failure?
- Could you debug it at 2am from the error alone, without reproducing it?
- Can you tell a blip from something that needs a human?
