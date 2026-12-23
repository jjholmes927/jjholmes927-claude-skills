---
name: writing-good-tests
description: Use when writing, changing, fixing, reviewing or planning tests in any repository, including the failing-test step of test-driven development and the test for a bug fix. Covers unit, integration and component tests (Vitest or Jest `*.test.ts(x)` / `*.spec.ts(x)`, RSpec `_spec.rb`, pytest `test_*.py`) and browser end-to-end tests (Playwright, Cypress, Capybara system specs).
---

# Writing good tests

Rules for what to test, how to name and structure it, and how much each test checks. The rules live beside this file, in one file per kind of test.

## Which rules file

| The test… | Read |
|---|---|
| Drives the real running app in a real browser: Playwright, Cypress, Capybara system or feature specs | `references/e2e-rules.md` |
| Anything else: unit, integration and component tests, including UI components rendered with Testing Library | `references/rules.md` |

The split matters for how much one test checks. A unit, integration or component test checks one thing. A browser end-to-end test follows one user journey and may check several things along it.

**Out of scope:** shared setup such as factories, fixtures and support helpers. The repository's own guides cover those.

## Test first

For a behaviour change, write each test before the code it covers:

1. **Run it and watch it fail** for the reason you expect: the behaviour is missing, not a typo or broken setup. A test you never saw fail proves nothing.
2. **Write the least code that makes it pass,** then run it again.
3. **Run the project's whole suite** before calling the change done, and name any failure in your report, even one you didn't cause.

List every title first (below), then take the tests through this cycle one at a time.

## How to write the tests

1. **Read the rules.** Read the rules file for each kind of test you will touch before planning or writing any test. Do not write tests from memory.
2. **Titles first.** Before writing test code, list each new test as its `describe` / `context` / `it` / `test` titles, in the plan if there is one. Next to each `it` or `test`, write the expect it will hold, then check each title chain before going on:
   - The title names what that expect checks (the field, the text or the role), and nothing more (rule 6).
   - Every action and stub change in the setup is named in a `describe` or `context` above it, and an `it` that checks normal behaviour despite a failure set up above it starts with "still" (rule 4).
   - Every request, check, field, screen or control it names uses the name from the code or the exact UI text, and stubs are named after what they stand in for (rule 3).
3. **Write according to the rules.** Each rule is a review check: "Flag" means don't write it, and "Write instead" is what to write.
4. **Check before you finish.** Run `git diff` on the test files you touched. Check every test you added or changed against every rule in its rules file and fix what you find, starting with the major rules. Leave untouched tests and out-of-scope files alone. Then report `Test rules: checked <N> files, fixed <M> findings, saw <K> of <T> new tests fail.` If the tests could not be run, end the line with `could not run tests: <reason>` instead of the count of tests seen failing.

## Existing tests your change touches

For each existing test:

- **Still passes and still true:** leave it untouched. Add new sibling `describe`, `context`, `it` or `test` blocks for new or narrowed cases.
- **Fails, or is now false:** delete the whole block and write a new test with a new title. Never edit lines inside the old block.

Rewording a title, or changing setup, a stub or an assertion in place, counts as editing, even when the test still passes. Only mechanical updates with unchanged behaviour are fine, such as following a renamed method or factory. In the final `git diff`, every existing test shows as untouched or wholly removed, never as `-` / `+` edits.

## Which rules win

**The repository's own testing guide wins** where it disagrees (a CONTRIBUTING file, `docs/testing*`, or its agent rules file), because tests should match the house style. These rules fill every gap that guide leaves.

When a repository's CI checks tests against its own rules, those rules win over the repository's docs.
