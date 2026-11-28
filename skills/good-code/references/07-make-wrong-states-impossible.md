# 7. Make wrong states impossible

Validate at the edges, then let types and structure look after the inside.

## While writing

**1. Validate input once, where it enters.** Strings from URLs, forms, files, queues and other services get parsed into real types at the boundary, with the repository's own error for bad input. The rest of the code receives clean values.

*Flag* — trusting the raw string, so bad input becomes a crash deep inside:
```python
def cancel_booking(raw_id):
    booking = BOOKINGS[int(raw_id)]
```

*Write instead* — the repository's parser and error, so bad input gets a clear "bad request":
```python
def cancel_booking(raw_id):
    booking = find_booking(parse_id(raw_id))
```

**2. Raise the error type callers already handle.** Flag letting a library's exception (`KeyError`, `json.JSONDecodeError`, `decimal.InvalidOperation`) escape where the surrounding code catches `ValueError` or a domain error. Convert it at the boundary.

**3. No half-built objects.** Flag an object that can exist with a missing or contradictory field. Validate in the constructor (or the type), the same way the existing fields are validated.

*Flag* — a new field nobody checks:
```python
@dataclass
class Subscription:
    plan: str
    renews_on: date
    currency: str
```

*Write instead* — checked where the others are:
```python
    def __post_init__(self):
        if self.currency not in SUPPORTED_CURRENCIES:
            raise ValueError(f"unsupported currency {self.currency!r}")
```

**4. Defaults live in one place.** Flag the same default written in the save path, the load path and the API. Put it on the type.

## When reviewing

- Is input validated once at the boundary, rather than defensively everywhere?
- Can an object exist half-built or contradicting itself?
- Can a library's error escape past code that only catches the domain's errors?
