# 4. Keep change local

Things that change together live together. Things that don't, don't know about each other.

## While writing

**1. Put a rule in the module that owns the concept.** Flag business rules added to controllers, API handlers, views or jobs when a model or service owns that concept. The handler stays thin and calls the owner.

*Flag* — the API handler learns a pricing rule:
```python
def post_booking(request):
    if request["party_size"] > 8 and request["time"].hour >= 19:
        raise BadRequest("large evening bookings need a deposit")
```

*Write instead* — the rule lives with bookings, the handler only translates errors:
```python
def post_booking(request):
    return create_booking(request)
```

**2. Don't edit modules the change doesn't need.** Flag touching an unrelated file to make one feature work, such as widening an error catch in a caller instead of raising the error the caller already expects.

**3. Make side effects visible at the call site.** Flag database writes, network calls or emails hidden inside a function whose name doesn't say so.

## When reviewing

- If this feature changes next month, how many files need touching?
- Is business logic leaking into controllers, views or jobs?
- Can you see side effects (DB writes, network calls, emails) from the call site?
