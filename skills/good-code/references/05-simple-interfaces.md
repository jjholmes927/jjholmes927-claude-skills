# 5. Simple interfaces, hidden complexity

A module can do a lot, as long as it's hard to use wrong from the outside.

## While writing

**1. No steps the caller must remember.** Flag an API that only works if the caller calls `open()` before `write()` or `validate()` before `save()`. Do the steps inside, or make the wrong order impossible.

**2. No boolean that flips behaviour.** Flag `send(message, True)`. Two behaviours are two functions, or one function with a named option.

**3. A wrapper must hide something.** Flag a thin layer that passes every argument straight through.

*Flag:*
```python
def fetch_invoice(client, invoice_id, raw, retry, timeout):
    return client.get(f"/invoices/{invoice_id}", raw, retry, timeout)
```

*Write instead* — the module decides retry and timeout, the caller says what it wants:
```python
def fetch_invoice(invoice_id):
    return INVOICE_API.get_json(f"/invoices/{invoice_id}")
```

## When reviewing

- Could a caller use this wrong: wrong order, a forgotten step, a boolean that flips behaviour?
- Is it a thin wrapper that adds a layer without hiding anything?
