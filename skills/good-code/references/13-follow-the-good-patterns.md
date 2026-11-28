# 13. Follow the good patterns

Be consistent with the patterns worth keeping. Agents will happily copy a bad one because it's everywhere.

## The rule

Find two or three existing examples and follow the best (documented, recent, or in the healthiest code). If they disagree, or the only example breaks a higher principle, don't silently copy or diverge: name both, say which you picked and why, and flag it as uncertain.

## While writing

**1. Look before you write.** Before adding an endpoint, job, handler, model or test, find how the repository already does the same kind of thing. Search for a sibling: `grep -rn "def .*_handler\|authorize\|class .*Job" .`

**2. Reuse the shared check, not a copy of its logic.** Flag re-implementing a permission, validation or formatting rule inline when a helper already owns it, even when the inline version is one line.

*Flag* — the money rule copied inline:
```python
label = f"£{invoice.total_pence / 100:.2f}"
```

*Write instead* — the helper the rest of the codebase calls:
```python
label = format_money(invoice.total_pence, invoice.currency)
```

**3. Fix a bad pattern only out loud.** If the nearby pattern is bad (it breaks a higher principle), write the better way and say so in your report or the PR, so it can become the standard. Flag a quiet third way of doing something.

## When reviewing

- Does it follow the pattern we've actually chosen (documented, recent, or in the healthiest code)?
- If the existing pattern is bad, does the new code do it the better way and say so?
- Is it adding a third way of doing something without saying which one wins?
