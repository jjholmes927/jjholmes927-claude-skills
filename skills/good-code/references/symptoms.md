# What bad code looks like

You usually notice the symptom before you can name the cause. Find the symptom; the principle it points at tells you the fix.

| Symptom | What you see | Principles |
|---|---|---|
| Hard to follow | Vague names, long methods, deep nesting, three other files open to understand it | 1, 2 |
| Overcomplicated | Clever tricks, layers of indirection, a framework bigger than the problem | 1, 12 |
| Reinvents the wheel | Custom dates, retries, parsing, auth, caching or queues | 3 |
| Brittle | A small change touches many files; fixing one thing breaks another | 4, 5, 11 |
| Implicit | Behaviour hidden in callbacks, magic values, globals or metaprogramming | 1, 4, 7 |
| Fails quietly | Swallowed errors, `None` instead of raising, bad data turning up weeks later | 7, 10 |
| Messy data | Everything nullable, no constraints, one fact in two places, locking migrations | 6, 7 |
| Unsafe | Missing or scattered permission checks, raw input in queries or shells, secrets in the repo | 8 |
| Breaks on retry | A retried job charges twice; a crash halfway leaves half-written data | 9 |
| Hard to extend | Every new case is another `if` in shared code, or a copy of a whole feature | 12 |
| Tests you can't trust | They break on every refactor, or pass while the feature is broken | 11 |
| Tested but never wired up | A module with green tests and no caller | 11 |
| Forgets the last release | New code can't read what the previous version saved | 6, 9 |

**Simple wins over clever.** Complexity is fine with a real reason (a measured performance problem, a real scale limit, a genuine domain rule), written in the PR description. "More elegant" and "we might need it later" don't count.
