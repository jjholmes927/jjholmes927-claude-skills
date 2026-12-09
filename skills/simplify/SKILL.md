---
name: simplify
description: "Use when the user says /simplify, after finishing a change and before opening a PR, or when ship reaches its Simplify step. Cleanup-only review of the changed code for reuse, simplification, efficiency and abstraction level, with the fixes applied. Does not hunt for correctness bugs."
argument-hint: "[optional focus, path or PR, e.g. focus on the query code]"
---

# Simplify — /simplify

Make the changed code smaller and plainer without changing what it does. This is a cleanup pass, not a bug hunt: correctness belongs to /verify and review skills such as good-code-review. If you spot a real bug on the way, report it in one line and leave it alone.

## 1. Scope

Review the branch diff against its actual base (`git merge-base HEAD origin/<default branch>`) plus uncommitted changes. With no Git changes, use the files changed in this session. A path, PR or focus in $ARGUMENTS narrows the scope. Read the whole of each changed function, not only the diff hunks, and read the repository's guide (AGENTS.md, CLAUDE.md) for its conventions.

## 2. Four lenses

Give every lens the full diff. When the session authorizes subagents, run the four as parallel read-only reviewers that each return findings with file:line and the proposed change. Otherwise run them yourself, one at a time.

**Reuse.** Search the codebase (helpers, shared modules, neighbouring files) and the project's dependencies before accepting new code.
- A new function that duplicates an existing helper or library call.
- Hand-rolled logic an existing utility already covers: string and path handling, date maths, retries, env checks, type guards.
- Near-copies of a block that already exists elsewhere in the diff or the codebase.

**Simplification.** Fewer moving parts for the same behaviour.
- Dead code, unused parameters, imports and branches, commented-out code.
- Redundant state: stored values that can be derived, caches with nothing to cache, flags that mirror other state.
- Nesting a guard clause would flatten; conditions that can be merged; wrappers that only forward a call.
- Magic strings or numbers where the codebase already has a constant or enum.
- Dense one-liners: split them into named steps. Shorter is not simpler when it is harder to read.

**Efficiency.** Only where the cost is real on this code path.
- Repeated work: the same query, file read, API call or computation run more than once.
- N+1 queries, and loops that could be one batched call.
- Independent slow operations run one after another where the codebase already runs such work concurrently.
- Reading or loading far more than is used; unbounded growth; listeners or handles never cleaned up.
- Check-then-act (does it exist, then use it) where doing it and handling the error is simpler and race-free.

**Abstraction level.**
- Helpers, layers, interfaces or config that have one caller and no second use in sight: inline them.
- Parameter sprawl: a new flag added to a function instead of a clearer split.
- Logic placed in the wrong layer, or internals exposed that callers should not touch.
- The reverse too: the third copy of the same shape, which earns one shared helper.

If the good-code skill is available, its principles 1–5 and 12 and its performance reference are the standard for these calls.

## 3. Fix

1. Merge the findings and drop duplicates.
2. Drop false positives without debate: anything that changes behaviour, contradicts the repository's guide or an established local pattern, touches code outside the scope, or is a matter of taste.
3. Apply each remaining fix directly. Keep public interfaces and observable behaviour unless the diff itself introduced them.
4. Rerun the tests, lint and type checks that cover the touched files. Revert any fix that breaks them rather than reworking it.

## 4. Report

One line per fix: what got simpler and where. Then one line each for findings skipped on purpose and any bug noticed but not fixed. If nothing needed changing, say the code was already clean.

When ship invoked this skill, hand back to ship: it commits the fixes and re-verifies the touched paths before pushing.
