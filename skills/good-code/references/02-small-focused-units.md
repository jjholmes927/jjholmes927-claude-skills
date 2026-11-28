# 2. Small, focused units

A function does one thing, a class has one job. That is what makes code reusable and easy to test.

## While writing

**1. Add a new rule as its own function, not another branch in a long one.** When the function you're changing already mixes jobs (validating, pricing, formatting, saving), put the new decision in a small, well-named function and call it.

*Flag* — a new rule squeezed into a function that already does four things:
```python
def invoice_summary(lines, coupon=None):
    ...validate lines...
    ...apply coupon...
    late_fee = 0
    if days_overdue > 30:
        late_fee = 1500
    ...format the receipt...
```

*Write instead:*
```python
def late_fee_pence(days_overdue):
    if days_overdue > LATE_AFTER_DAYS:
        return LATE_FEE_PENCE
    return 0
```

**2. One level of detail per function.** Flag business decisions sitting beside string formatting or SQL. Split by responsibility (fetch, decide, format, save), never into `part_1` and `part_2`.

**3. Flatten with early returns.** Flag nesting deeper than three levels. Guard clauses and a named helper usually fix it.

**4. Watch the file that grows in every change.** Flag adding to a file past about 300 lines without asking whether the new code belongs there.

Length is a smell, not a rule: past roughly 20–30 lines for a function, have a second look. A flat list of steps, declarations, config and migrations can be long and fine.

## When reviewing

- Can you say what the function does without using "and"?
- Does it stay at one level of detail?
- Is a class called `Manager`, `Helper` or `Utils` doing several jobs?
