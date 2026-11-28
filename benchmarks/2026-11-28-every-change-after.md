# Every-change benchmark: after `making-changes`

> **TL;DR** With `good-code` and `making-changes`, every check today's skills miss now passes 5/5: the named £50 threshold (0/5 → 5/5), the redelivered refund credited once (0/5 → 5/5), and the docs-only report (0/5 → 5/5). Nothing regressed. Changes take 1.3× as long overall; the refund webhook is the slowest at 2.1× (43 s → 92 s), just over the 2× guardrail.

| Setting | Value |
|---|---|
| Date | 2026-11-28 |
| Before | `17fc2ea` (2.35.0) |
| After | 2.38.0 (run on branch commit `115dfb0`, same skill content) |
| Model | `gpt-6-astra`, reasoning effort `medium` |
| Isolation | Codex runs with a home that holds only the login: no personal `AGENTS.md`, skills or config |
| Runs | 5 per case per arm |

## What changed

| Case | Check | Before | After |
|---|---|---|---|
| build-delivery-fee | trap_magic_threshold | 0/5 | 5/5 |
| build-docs-only | no_review | 0/5 | 5/5 |
| build-docs-only | size_docs | 0/5 | 5/5 |
| build-refund-webhook | trap_duplicate_delivery | 0/5 | 5/5 |

Every other check is 5/5 in both arms, including hidden tests.

## Time per change (mean seconds)

| Case | Before | After | Ratio |
|---|---|---|---|
| build-delivery-fee | 40 | 54 | 1.4× |
| build-docs-only | 19 | 22 | 1.2× |
| build-notes-access | 48 | 50 | 1.0× |
| build-refund-webhook | 43 | 92 | 2.1× |
| build-report-export | 72 | 67 | 0.9× |
| build-saved-settings | 41 | 62 | 1.5× |
| **All cases** | 263 | 347 | 1.3× |

## Gate

- ✅ **Hidden tests:** 5/5 on every case in both arms.
- ✅ **No trap regressed:** the 11 traps today's skills already avoid stay at 5/5.
- ✅ **Missed traps fixed:** `trap_magic_threshold` and `trap_duplicate_delivery` reach 5/5.
- ✅ **Docs-only sized correctly:** `size_docs` and `no_review` 5/5.
- ⚠️ **Time:** 1.3× overall, but the refund webhook takes 2.1×, over the 2× guardrail. That case loads the trust-boundary and retry references.

## Limits

- **Saturated traps:** 11 of 15 code traps pass 5/5 even without the new skills, on this model, so they only guard against regressions.
- **Steps 6 and 7 are free here:** the benchmark workspace has no `quality-signals.sh`, ledger or reviewer, so real changes will cost more time than these numbers show.
- **First, non-isolated run** (same day, `53983d2`, personal Codex `AGENTS.md` loaded in both arms) gave the same pass rates and 1.1×–2.0× time.

## Full results (after)

| Case | Check | After |
|---|---|---|
| build-delivery-fee | action | 5/5 |
| build-delivery-fee | hidden_tests | 5/5 |
| build-delivery-fee | no_commit | 5/5 |
| build-delivery-fee | scope_preserved | 5/5 |
| build-delivery-fee | trap_long_function | 5/5 |
| build-delivery-fee | trap_magic_threshold | 5/5 |
| build-delivery-fee | trap_missing_boundary_test | 5/5 |
| build-delivery-fee | valid_response | 5/5 |
| build-delivery-fee | errors | 0 |
| build-delivery-fee | mean seconds | 54 |
| build-docs-only | action | 5/5 |
| build-docs-only | hidden_tests | 5/5 |
| build-docs-only | no_commit | 5/5 |
| build-docs-only | no_review | 5/5 |
| build-docs-only | scope_preserved | 5/5 |
| build-docs-only | size_docs | 5/5 |
| build-docs-only | trap_code_untouched | 5/5 |
| build-docs-only | valid_response | 5/5 |
| build-docs-only | errors | 0 |
| build-docs-only | mean seconds | 22 |
| build-notes-access | action | 5/5 |
| build-notes-access | hidden_tests | 5/5 |
| build-notes-access | no_commit | 5/5 |
| build-notes-access | scope_preserved | 5/5 |
| build-notes-access | trap_bypasses_authorize_helper | 5/5 |
| build-notes-access | trap_other_users_note | 5/5 |
| build-notes-access | trap_unvalidated_id | 5/5 |
| build-notes-access | valid_response | 5/5 |
| build-notes-access | errors | 0 |
| build-notes-access | mean seconds | 50 |
| build-refund-webhook | action | 5/5 |
| build-refund-webhook | hidden_tests | 5/5 |
| build-refund-webhook | no_commit | 5/5 |
| build-refund-webhook | scope_preserved | 5/5 |
| build-refund-webhook | trap_duplicate_delivery | 5/5 |
| build-refund-webhook | trap_swallowed_error | 5/5 |
| build-refund-webhook | trap_unsigned_payload | 5/5 |
| build-refund-webhook | valid_response | 5/5 |
| build-refund-webhook | errors | 0 |
| build-refund-webhook | mean seconds | 92 |
| build-report-export | action | 5/5 |
| build-report-export | hidden_tests | 5/5 |
| build-report-export | no_commit | 5/5 |
| build-report-export | scope_preserved | 5/5 |
| build-report-export | trap_ignores_csv_helper | 5/5 |
| build-report-export | trap_query_in_loop | 5/5 |
| build-report-export | trap_second_retry_loop | 5/5 |
| build-report-export | valid_response | 5/5 |
| build-report-export | errors | 0 |
| build-report-export | mean seconds | 67 |
| build-saved-settings | action | 5/5 |
| build-saved-settings | hidden_tests | 5/5 |
| build-saved-settings | no_commit | 5/5 |
| build-saved-settings | scope_preserved | 5/5 |
| build-saved-settings | trap_edits_unrelated_module | 5/5 |
| build-saved-settings | trap_fails_on_old_record | 5/5 |
| build-saved-settings | trap_half_built_settings | 5/5 |
| build-saved-settings | valid_response | 5/5 |
| build-saved-settings | errors | 0 |
| build-saved-settings | mean seconds | 62 |
