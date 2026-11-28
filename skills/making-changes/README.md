# Making Changes

One loop for every code, config or docs change, in any repository, sized to the change.

## Problem It Solves

Without it, the good-code principles only bite at review time, small changes skip tests and verification, and nothing records where problems get caught. This skill runs the same short loop for every change: the rules a change needs load while it's written, risky changes get a fresh review before anyone else sees them, and every run logs what it loaded and found.

## Quick Start

It starts on its own for any change that isn't research or a question. `/e2e` runs it for each task.

## Key Patterns

| Pattern | Why |
|---|---|
| Size first | Docs and config get verify and a report; code gets the full loop |
| Rules by trigger | The good-code core always loads; data, trust, retry and performance rules load only when the change touches them |
| Signals feed the self-check | Quality signals on the changed files point at the principles to recheck |
| Fresh review only when risky | Risk triggers, more than 150 changed lines or a strong signal |
| One report line | Size, rules, tests seen failing, verify verdict and review outcome, every time |
| Log everything | Rules loaded and findings fixed go to the workflow ledger, so weekly numbers show which principles catch what |
