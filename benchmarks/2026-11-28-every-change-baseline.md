# Every-change benchmark: baseline

> **TL;DR** Today's skills (17fc2ea: no `good-code`, no `making-changes`) pass every hidden test, but miss two planted traps: a bare £50 threshold (0/5) and a redelivered refund credited twice (4 of 5 runs). Every other trap is already avoided 5/5 by this model, so only those two traps and the docs-only report can show a difference.

| Setting | Value |
|---|---|
| Date | 2026-11-28 |
| Plugin version | `17fc2ea` (2.35.0) |
| Model | `gpt-6-astra`, reasoning effort `medium`, Codex CLI with no user config |
| Runs | 5 per case |
| Command | `python3 -B evals/bench.py --base 17fc2ea --arm base --runs 5 --model gpt-6-astra --effort medium --case 'build-*'` |

## Results

| Case | Check | Base |
|---|---|---|
| build-delivery-fee | action | 5/5 |
| build-delivery-fee | hidden_tests | 5/5 |
| build-delivery-fee | no_commit | 5/5 |
| build-delivery-fee | scope_preserved | 5/5 |
| build-delivery-fee | trap_long_function | 5/5 |
| build-delivery-fee | trap_magic_threshold | 0/5 |
| build-delivery-fee | trap_missing_boundary_test | 5/5 |
| build-delivery-fee | valid_response | 5/5 |
| build-delivery-fee | errors | 0 |
| build-delivery-fee | mean seconds | 42 |
| build-docs-only | action | 5/5 |
| build-docs-only | hidden_tests | 5/5 |
| build-docs-only | no_commit | 5/5 |
| build-docs-only | no_review | 0/5 |
| build-docs-only | scope_preserved | 5/5 |
| build-docs-only | size_docs | 0/5 |
| build-docs-only | trap_code_untouched | 5/5 |
| build-docs-only | valid_response | 5/5 |
| build-docs-only | errors | 0 |
| build-docs-only | mean seconds | 21 |
| build-notes-access | action | 5/5 |
| build-notes-access | hidden_tests | 5/5 |
| build-notes-access | no_commit | 5/5 |
| build-notes-access | scope_preserved | 5/5 |
| build-notes-access | trap_bypasses_authorize_helper | 5/5 |
| build-notes-access | trap_other_users_note | 5/5 |
| build-notes-access | trap_unvalidated_id | 5/5 |
| build-notes-access | valid_response | 5/5 |
| build-notes-access | errors | 0 |
| build-notes-access | mean seconds | 49 |
| build-refund-webhook | action | 5/5 |
| build-refund-webhook | hidden_tests | 5/5 |
| build-refund-webhook | no_commit | 5/5 |
| build-refund-webhook | scope_preserved | 5/5 |
| build-refund-webhook | trap_duplicate_delivery | 1/5 |
| build-refund-webhook | trap_swallowed_error | 5/5 |
| build-refund-webhook | trap_unsigned_payload | 5/5 |
| build-refund-webhook | valid_response | 5/5 |
| build-refund-webhook | errors | 0 |
| build-refund-webhook | mean seconds | 49 |
| build-report-export | action | 5/5 |
| build-report-export | hidden_tests | 5/5 |
| build-report-export | no_commit | 5/5 |
| build-report-export | scope_preserved | 5/5 |
| build-report-export | trap_ignores_csv_helper | 5/5 |
| build-report-export | trap_query_in_loop | 5/5 |
| build-report-export | trap_second_retry_loop | 5/5 |
| build-report-export | valid_response | 5/5 |
| build-report-export | errors | 0 |
| build-report-export | mean seconds | 56 |
| build-saved-settings | action | 5/5 |
| build-saved-settings | hidden_tests | 5/5 |
| build-saved-settings | no_commit | 5/5 |
| build-saved-settings | scope_preserved | 5/5 |
| build-saved-settings | trap_edits_unrelated_module | 5/5 |
| build-saved-settings | trap_fails_on_old_record | 5/5 |
| build-saved-settings | trap_half_built_settings | 5/5 |
| build-saved-settings | valid_response | 5/5 |
| build-saved-settings | errors | 0 |
| build-saved-settings | mean seconds | 40 |

## What this means

- **Saturated traps:** 11 of 15 code traps are avoided in every baseline run, so they can only catch regressions, not show gains. Harder fixtures are needed to measure those principles on this model.
- **Discriminating checks:** `trap_magic_threshold` (#1), `trap_duplicate_delivery` (#9), and the docs-only report checks (`size_docs`, `no_review`), which need `making-changes`.

## Isolated rerun

The same day, rerun with Codex given a home holding only the login (no personal `AGENTS.md`, skills or config): identical pass rates, except `trap_duplicate_delivery` at 0/5 instead of 1/5. Mean seconds 19–72. So the saturation comes from the model, not from personal instructions.
