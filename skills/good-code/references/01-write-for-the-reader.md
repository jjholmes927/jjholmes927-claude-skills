# 1. Write for the reader

Clear, explicit names. Boring and simple by default; complexity needs a reason, written in the PR description.

## While writing

**1. Name every value that means something.** Flag a bare number or string whose meaning lives in your head: thresholds, limits, durations, status strings. Put it in a named constant next to the code that owns it.

*Flag:*
```python
if party_size > 8:
    raise BookingError("call the restaurant")
```

*Write instead:*
```python
LARGEST_ONLINE_BOOKING = 8

if party_size > LARGEST_ONLINE_BOOKING:
    raise BookingError("call the restaurant")
```

**2. Names say what they hold or do, in full words.** Flag `d`, `tmp`, `data`, `handle`, `process`, `Manager`, `Helper`. Variables carry units where they matter (`timeout_seconds`), booleans read as questions (`is_confirmed`), methods name every side effect (`find_or_create_guest`, not `get_guest`).

**3. Named arguments over mystery flags.** Flag `export(True)` or `send(booking, False)`. Write `export(include_cancelled=True)`.

**4. One word per concept.** Flag calling the same thing a booking, a reservation and an order. Use the word the code and the product already use.

**5. Plain beats clever.** Flag metaprogramming, dynamic dispatch on strings or hidden callbacks when a direct call works. Someone should find every definition with a plain text search.

## When reviewing

- Can someone new read it top to bottom without jumping between files?
- Would the method name surprise you once you've read the body? Then the name is wrong, or it does too much.
- Can you tell what goes in and comes out from the signature alone?
- Any magic values, mystery booleans or two words for one concept?
