---
name: making-changes
description: "Use when implementing, fixing, refactoring or changing any code, config or docs, in any repository: every change that isn't pure research or answering a question. Also used by e2e for each task."
---

# Making changes

> **TL;DR** One loop for every change, sized to it: size it, load the good-code rules it needs, tests first, the smallest change, verify, self-check, a fresh review when it's risky, then a one-line report.

`$PLUGIN` below means this plugin's root (`${CLAUDE_PLUGIN_ROOT}`; two folders above this file).

## Size decides the steps

| Size | The change touches only… | Steps |
|---|---|---|
| docs | `*.md`, `*.txt` or files under `docs/` | 1, 5, 8, 9 |
| config | `*.json`, `*.yml`, `*.yaml` or `*.toml` | 1, 5, 8, 9 |
| code | anything else | 1 to 9 |

## The loop

**1. Size it** with the table above, from the files you will change.

**2. Load rules.** Read `$PLUGIN/skills/good-code/SKILL.md`, its always-read core references, and every reference its trigger table selects for this change. Keep the list for step 8: `core`, plus one `touches:<what>` per triggered reference (for example `core,touches:webhook`).

**3. Tests first.** For a behaviour change, read the `writing-good-tests` skill before writing any test, and follow superpowers `test-driven-development` when it's installed: write the failing test and watch it fail for the reason you expect. Count the new tests (T) and how many you saw fail (K).

**4. Smallest change.** Follow the `ponytail` skill when it's installed: the least code that fully solves the task, reusing what already exists. Never cut validation, error handling, security or accessibility to make it smaller.

**5. Verify.** Use the `verify` skill (it routes UI work to `verify-ui`): run the tests, then the real behaviour, and read the output. For docs, re-read the changed text and check that every command, path and link it mentions exists.

**6. Self-check.** From the repository root, run `bash "$PLUGIN/skills/e2e/scripts/quality-signals.sh" --worktree` and read `.e2e/quality-signals.md`. Outside a git repository, skip the signals and say so in the report. Load the references the signals call for:

| Signal on the changed code | Also read |
|---|---|
| CRAP 30 or more on a changed function | `02` |
| A duplicate touching a changed file | `03`, `12` |
| A file over 300 lines that grew | `02`, `04` |
| A new dependency in a manifest | `03` |
| A second way of doing something the repository already does | `13` |

Then check the whole diff (`git diff HEAD` plus new files) against every *Flag* in the rules you loaded, and fix what you find. CRAP of 30 or more, or a duplicate, also triggers step 7.

**7. Risk review.** Run it when the trigger table selected `06`, `08` or `09`, when more than 150 lines changed (tracked plus new files), or when step 6 triggered it. Run the `good-code-review` skill on the uncommitted changes in a fresh, read-only context: a native subagent when one is available, otherwise `bash "$PLUGIN/skills/e2e/scripts/e2e-codex.sh" audit <repo> <prompt-file>` with `E2E_REVIEWER_MODEL` set. Fix every P1 and P2 finding, then repeat step 5 for changed behaviour. With neither route available, report `review unavailable`. Inside e2e, skip this step and report `review skipped`: the e2e coordinator owns it (arm B reviews a risky task after its checkpoint, arm A at the end of the branch).

**8. Report** in exactly one line:

```
Change: size <docs|config|code> · rules <list> · tests <K> of <T> seen failing · verify <verdict> · review <skipped|ran: N findings|unavailable>
```

Commit only when the user or the calling workflow authorised it. Otherwise propose a commit message.

**9. Log.** Once per run, one shell line: `bash "$PLUGIN/scripts/ledger-log.sh" rules --principles <numbers loaded, comma-separated> --triggers <the step 2 list> --size <size> --review <ran|skipped|unavailable>`. For each finding you fixed in step 6 or 7: `bash "$PLUGIN/scripts/ledger-log.sh" finding --stage <write|risk-review> --principle <1-13|tests|other> --severity <P1|P2|P3> --by making-changes`. Inside e2e, add `--arm <A|B>` to every log line. Where a sandbox blocks the log's local file, the event waits in `.e2e/ledger-pending.tsv` until `ledger-log.sh flush` runs. A failed log never stops the change.

## Red flags

| Thought | Do instead |
|---|---|
| "It's a one-line fix, the loop is overkill" | Size it. A one-line code change still gets tests first and a verify; it just loads fewer rules |
| "Tests pass, so it's verified" | Step 5 runs the real behaviour too |
| "The signals are noise" | Read each one against the diff; dismiss with a reason |
| "The review is slow, I'll skip it" | Step 7 is only for risky or large changes; that's exactly where it pays |
