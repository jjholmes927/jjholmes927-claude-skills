# Reviewing against these principles

- **Say which commit you looked at.**
- **Separate what you saw, what you inferred and what you don't know.** "Tests never run these lines" is a fact; "this will reopen the case" is a guess until a test shows it.
- **Missing evidence is an unknown, not bad code.**
- **Numbers help judgement, they don't replace it.** Coverage, line counts and duplication are hints; a target score is a goal, not a result.
- **Go for evidence that could prove you wrong:** a failing test, a mutation that breaks it, a real run.
- **Spend review on 2–12.** Style nitpicks are the linter's job.
