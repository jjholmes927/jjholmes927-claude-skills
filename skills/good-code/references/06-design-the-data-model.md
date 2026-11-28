# 6. Design the data model on purpose

Data outlives code. One owner, real constraints, migrations that are safe to run.

## While writing

**1. New code reads what the last release saved.** Persisted data includes tables, saved JSON, files, queue messages, cached values and ids stored in other systems. When you add a field, old records don't have it: give it a default on read, or migrate on purpose. Test with a real old record, not a hand-made one.

*Flag* — a new required field that breaks every record saved yesterday:
```python
def load_profile(raw):
    return Profile(**json.loads(raw))
```
…after adding `Profile.pronouns` with no default.

*Write instead* — a default that old records pick up, and a test that loads a record saved by the previous version:
```python
@dataclass
class Profile:
    name: str
    pronouns: str = DEFAULT_PRONOUNS
```

**2. Back assumptions with constraints.** Flag code that assumes uniqueness, presence or a valid foreign key without a database constraint (or the store's equivalent) behind it.

**3. Migrations are safe on a live system.** Flag a migration that locks a large table, drops a column the running code still reads, or backfills in the same step as the schema change.

**4. One owner per table or saved format.** Flag a second module writing the same records.

## When reviewing

- Does each table have one owner, one module that writes to it? Is each fact stored once?
- Do constraints (not null, unique, foreign keys) back up what the code assumes?
- Is the migration safe with the old code still running, without long locks, with backfills done separately?
- Can the new code read what the last release wrote? Is it tested with real old output?
- Is saved state versioned or checked when read back, so a bad record fails loudly?
- Will it hold up at the expected volume: indexes for its queries, no huge fan-out?
