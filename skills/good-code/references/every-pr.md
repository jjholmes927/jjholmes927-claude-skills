# Every PR

- **Small, one purpose.** Refactors get their own PR.
- **Deploy separately from release.** Risky behaviour goes behind a flag.
- **Easy to roll back.** Migrations stay backwards compatible.
- **Delete as you go.** Dead code, stale flags and unused dependencies cost reading time.
- **No code comments.** Names explain the what. The why goes in the PR description, a decision note, a runbook, or the repository's agent guide next to the code.
- **Docs only promise what's enforced.** If a doc describes behaviour, a test backs it, or the doc says it isn't live yet.
