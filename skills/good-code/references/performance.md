# Performance hygiene

Not optimisation, just cheap habits for changes that add queries, lists or external calls.

**1. No queries inside loops.** Fetch related records in one query (a join, `WHERE id IN (…)`, or the repository's batch helper).

*Flag:*
```python
for loan in open_loans:
    member = db.member(loan.member_id)
```

*Write instead:*
```python
members = db.members_by_id([loan.member_id for loan in open_loans])
```

**2. Nothing unbounded.** Paginate lists, cap batches, index the queries the change adds.

**3. Slow work goes to the background:** emails, exports, third-party calls.

**4. A timeout on every external call.**
