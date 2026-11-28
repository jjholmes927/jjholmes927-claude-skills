# 12. Generic core, domain edges

Shared mechanics live in one core. Each feature plugs its own rules in through a small interface.

## While writing

**1. Use the existing mechanic, don't build a second one.** Before writing a retry loop, API client, export, scheduler or notification sender, find the one the codebase already has and call it.

*Flag* — a second retry loop beside the shared one:
```python
for attempt in range(3):
    try:
        mailer.send(message)
        break
    except ConnectionError:
        time.sleep(1)
```

*Write instead:*
```python
with_retries(lambda: mailer.send(message))
```

**2. The core knows no feature.** Flag `if feature == "invoices"` inside shared code. Pass the rule in through the interface.

**3. Consolidate on the second or third real case, not before.** Flag a generic layer built "for later" with one user. When the third case arrives, move the mechanics into the core and move the existing copies over in the same piece of work.

| Situation | Do |
|---|---|
| It already exists in the codebase or a solid library | Reuse it |
| The same business rule lives in two places | Merge it |
| Features share mechanics but have different rules | Consolidate the mechanics; each feature brings its rules |
| Two pieces just look alike but change for different reasons | Leave them until a third case proves they're the same |

## When reviewing

- Is the same mechanic (retry loop, API client, export, notification) built in more than one place?
- Does the core mention a specific feature or business rule?
- Is a shared method sprouting flags and branches? Pass the rule in, or it's two things wearing one name.
- Can a new feature use the core without editing it? Is a hook with one user too early?
