# Writing Good Tests

Rules for unit, integration, component and browser end-to-end tests, applied while an agent writes them, in any repository.

## Problem It Solves

Left alone, agents write tests that check several things at once, hide the "when" inside long titles, and quietly edit existing tests until they pass the new code. In the browser they reach for CSS selectors, fixed waits and shared seed data. This skill puts review rules in front of the agent before the tests exist, so the review doesn't have to catch them afterwards.

## Quick Start

It starts on its own when an agent writes, changes, reviews or plans Vitest, Jest, RSpec, pytest, Playwright or Cypress tests. To load it by hand:

```
/writing-good-tests
```

## How It Works

1. **Picks the rules file.** Browser end-to-end tests use `references/e2e-rules.md`; everything else uses `references/rules.md`.
2. **Reads the rules and lists titles first,** before writing test code.
3. **Writes according to the rules,** then checks every changed test file against them before finishing.

It pairs with `superpowers:test-driven-development`: TDD decides when a test is written, this skill decides what it looks like.

## Key Patterns

| Situation | What happens |
|-----------|--------------|
| Unit, integration or component test | `references/rules.md`: one check per test |
| Browser end-to-end test | `references/e2e-rules.md`: one journey per test, checks along the way |
| Repository testing guide disagrees | The repository's guide wins; these rules fill the gaps |
| Repository CI checks tests against its own rules | Those rules win over the repository's docs |

## Documentation

Workflow in [SKILL.md](./SKILL.md); unit, integration and component rules in [references/rules.md](./references/rules.md); browser end-to-end rules in [references/e2e-rules.md](./references/e2e-rules.md).
