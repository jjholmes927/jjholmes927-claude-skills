---
name: good-code
description: Use when writing, changing or reviewing code in any repository and deciding how it should be shaped, named, validated, tested or made safe to retry; when a change touches data models, migrations, permissions, user input, webhooks, jobs, payments, queries or shared mechanics; or when the user names a good-code principle ("go deep on #12").
---

# Good code

> **TL;DR** Good code is easy to read, easy to change safely, and loud when it breaks. Thirteen principles in rank order: when two pull against each other, the higher one wins. Read the core references for every code change, and the others only when the change triggers them.

## The principles

| # | Principle | In one line |
|---|---|---|
| 1 | Write for the reader | Clear, explicit names; no magic values; boring by default |
| 2 | Small, focused units | A function does one thing, a class has one job |
| 3 | Reuse before you write | The codebase first, then a solid library, then your own code |
| 4 | Keep change local | Things that change together live together |
| 5 | Simple interfaces, hidden complexity | Hard to use wrong from the outside |
| 6 | Design the data model on purpose | Data outlives code: one owner, real constraints, safe migrations |
| 7 | Make wrong states impossible | Validate at the edge, then let structure guard the inside |
| 8 | Guard trust boundaries | Permissions in one predictable place; never trust input |
| 9 | Safe to run twice | Retries, double clicks and crashes halfway do no harm |
| 10 | Fail loudly, with context | Never swallow errors; say what broke, where, with which input |
| 11 | Test behaviour, not implementation | Tests pin what the code promises |
| 12 | Generic core, domain edges | Shared mechanics live once; features plug their rules in |
| 13 | Follow the good patterns | Copy the patterns worth keeping, not the most common ones |

**Higher wins; correctness, security and required behaviour are never traded.** The repository's guide wins where it disagrees with these, and a CI test review's own rules win over the repository's docs.

## What to read

**Always read for any code change:** 01, 02, 03, 07, 10, 13 (in `references/`, named `01-…md` and so on).

`05` loads when a change adds a public interface, `11` when it adds or changes tests.

**Manual override:** naming a principle in the request ("go deep on #2") loads its reference.

## How the references work

Each principle file has **While writing**: rules as *Flag* (don't write it) and *Write instead* (what to write), and **When reviewing**: the questions to ask of a diff. The examples show where the line sits; flag anything that breaks a rule, not only code that looks like an example.

**Scale the rigour** to how long the code will live and how many people touch it. A throwaway script doesn't need all thirteen.
