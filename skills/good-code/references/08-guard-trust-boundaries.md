# 8. Guard trust boundaries

Permissions checked in one predictable place. Never trust input. No secrets in code.

## While writing

**1. Every read and write of someone's data checks access, the way the codebase already does.** Flag an endpoint or function that fetches a record by id and returns or changes it without the shared permission check. Changing an id in a URL must never reach another user's data.

*Flag:*
```python
def get_invoice(current_user, raw_id):
    return INVOICES[parse_id(raw_id)]
```

*Write instead:*
```python
def get_invoice(current_user, raw_id):
    invoice = find_invoice(parse_id(raw_id))
    authorize(current_user, invoice)
    return invoice
```

**2. Verify untrusted messages before acting on them.** Webhooks, callbacks and signed links are verified (signature, token, origin) before any parsing or state change, in one place every handler passes through, so the next handler can't forget it. Flag a handler that parses or acts on a message it hasn't verified.

**3. Untrusted input never reaches queries, shell commands, HTML or file paths raw.** Params, uploads, webhook bodies and model output are parsed and checked first. Flag string-built SQL, `shell=True` with input, and paths joined from user input.

**4. No secrets or personal data in code, logs or errors.** Flag keys in source, tokens in log lines and raw user data in exception messages.

## When reviewing

- Is the permission check in the usual place, so the next endpoint can't forget it?
- Can someone reach another user's data by changing an id?
- Is untrusted input (params, webhooks, uploads, LLM output) checked before it touches queries, shell commands, HTML or file paths?
- Are secrets and personal data kept out of code, logs and error messages?
- Is access actually locked down by the environment, or only asked for in config?
- Agents: least-privilege tools, sandboxed, model output treated as untrusted input.
