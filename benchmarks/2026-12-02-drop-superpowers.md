# Dropping superpowers: before and after

> **TL;DR** Removing superpowers and moving test-first into `writing-good-tests` changed nothing measurable. Codex build cases: every check 5/5 in both arms, 1.04× the time. Claude headless runs: `making-changes` started before the first edit 5/5 in both arms, a failing test was seen before the code 5/5 in both, hidden tests 5/5 in both.

## Codex build benchmark

| Setting | Value |
|---|---|
| Date | 2026-12-02 |
| Before | `origin/master` (2.38.0) |
| After | `jjholmes927-drop-superpowers` (2.39.0) |
| Model | `gpt-6-astra`, reasoning effort `medium` |
| Isolation | Codex home holding only the login; skills read from the workspace |
| Runs | 5 per case per arm |

Every check (hidden tests, traps, scope, no commit, report) is 5/5 in both arms on all 6 cases. No errors.

| Case | Before (s) | After (s) |
|---|---|---|
| build-delivery-fee | 52 | 54 |
| build-docs-only | 22 | 25 |
| build-notes-access | 54 | 54 |
| build-refund-webhook | 108 | 109 |
| build-report-export | 67 | 81 |
| build-saved-settings | 67 | 62 |
| **All cases** | 370 | 385 (1.04×) |

## Claude start-up check

This benchmark can't see superpowers, because Codex never loaded it. So Claude Code 2.1.321 ran each build task headless (`claude -p`, default model) with Joel's real user config and `CLAUDE.md`. The installed joel-workflow was switched off and each arm's plugins were loaded with `--plugin-dir`. Prompts were the case tasks and never named a skill. 1 run per case per arm.

| Measure | Before: 2.38.0 + superpowers 7.0.2 | After: 2.39.0, no superpowers |
|---|---|---|
| `making-changes` before the first edit | 5/5 | 5/5 |
| Failing test seen before the code | 5/5 | 5/5 |
| Hidden tests | 5/5 | 5/5 |
| Traps avoided | 14/15 | 15/15 |
| Total time / cost | 505 s / $5.26 | 553 s / $5.30 |

- The before arm's one trap miss was `long_function` on delivery-fee.
- The script first scored "failing test seen" 4/5 before. On report-export the agent wrote an empty `reports.py` placeholder, ran the tests (6 failures), then wrote the code. Read manually, that is 5/5.
- Superpowers was active in the before arm: one run invoked `superpowers:test-driven-development`.
- 1 run per case is a small sample. It rules out a large drop in the loop starting, not a small one; the weekly adoption number tracks that from here.
