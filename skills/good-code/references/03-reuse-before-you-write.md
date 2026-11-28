# 3. Reuse before you write

Check the codebase, then a well-maintained library, before building it yourself.

## While writing

**1. Search before you write any mechanic.** Before writing CSV or JSON handling, retries, date maths, money, parsing, validation, authorization, caching or HTTP calls, search the repository for an existing helper (`grep -rn "def .*retry\|csv\|parse_" .`). If one exists, call it.

*Flag* — a hand-rolled CSV writer when the codebase has one:
```python
content = "id,name\n" + "\n".join(f"{r.id},{r.name}" for r in rows)
```

*Write instead:*
```python
content = to_csv(["id", "name"], [[r.id, r.name] for r in rows])
```

**2. Use the standard library or a solid dependency for solved problems.** Flag custom time zone handling, hand-built crypto, home-made retry loops and regex parsers for formats that have a parser.

**3. A new dependency earns its place.** Flag adding a library for one small function, or one that is unmaintained. Say why it's worth it in the PR description.

## When reviewing

- Is there already a helper, service or pattern for this?
- Does it rebuild something a library does better (time zones, retries, parsing, validation, auth, crypto, money)?
- If it adds a library: is it maintained, widely used, and worth the dependency?
