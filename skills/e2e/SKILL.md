---
name: e2e
description: "Use when the user says /e2e, 'take this end to end', 'run the e2e flow', or asks for an approved plan-to-PR implementation. Coordinates planning, implementation, review, verification and shipping through the selected harness and execution profile."
---

# E2E — plan, approve, implement, review and ship

## Roles and execution profile

The coordinator owns context, the plan, handoffs and findings. The implementer owns code and repairs. Reviewers inspect an exact scope in fresh context; they do not repair it. These are roles, not model names.

Select routes and model identities from the task's explicit profile, arguments, or defaults:

| Setting | Supported routes |
|---|---|
| `--execution direct` (or `--direct`) | The current agent is both coordinator and implementer; independent review still uses a separate context (default) |
| `--execution codex` (or `--impl codex`, `--impl <model>`) | Dedicated implementer through `e2e-codex.sh` |
| `--execution native` | Dedicated implementer through an available, authorized native subagent facility |
| `--review codex` (or `--review <model>`) | Fresh read-only Codex consultation (default: `gpt-6-luna`) |
| `--review native` | Fresh native reviewer with enforced read-only access, when supported and authorized |

Default policy:
- Implementation defaults to `--execution direct` (in-session execution by the current coordinator model), avoiding subagent serialization latency.
- Independent adversarial review defaults to `--review codex` with `gpt-6-luna` for cross-model scrutiny. When coordinating from a Codex session running Luna, the reviewer defaults to `gpt-6-astra`.

CLI argument shorthands:
- `--direct`: Shorthand for `--execution direct`.
- `--impl <model|route>`: Set implementation route or model (e.g. `--impl direct`, `--impl astra`, `--impl codex`).
- `--review <model|route>`: Set review route or model (e.g. `--review luna`, `--review astra`, `--review native`).
- Model aliases resolve automatically: `luna` → `gpt-6-luna`, `astra` → `gpt-6-astra`, `opus` → `claude-opus-5-5`, `fable` → `claude-fable-5-1`.

Kandev, Codex, Claude Code and OpenCode are launch environments, not execution policies. Inspect actual tools and permissions. Do not choose a route from a model nickname, silently substitute self-review for independent review, or create Kandev tasks/sessions as hidden workers. Native subagents require the session's delegation authorization. If a required route is unavailable or unauthorized, report the missing capability; do not recursively invoke E2E to obtain it.

For a Codex route, read `scripts/e2e-codex.sh`. Set `E2E_IMPLEMENTER_MODEL` for implementation and `E2E_REVIEWER_MODEL` for audits/reviews to the explicitly selected model IDs; the wrapper refuses an unset identity. When not specified by the user or task profile, resolve model defaults and aliases per the policy above, or from the user's configured Codex model. Native routes record their requested model and actual model when observable. Unknown resolved identity stays unknown. Fresh context, different model and different provider are separate properties; the same model through two harnesses is not cross-model review.

The approved plan records the execution/review routes, identities, permissions and downstream actions. Changing routes must preserve these boundaries; materially different scope or permissions need a decision. A route cannot grant permissions the host or user has withheld. Only the designated implementer edits production code; in direct mode that is the current agent.

## Boundaries and dependencies

- At preflight, run `workflow-doctor` once when available on PATH; report drift warnings and refresh commands without auto-updating or adding an approval gate. If unavailable, state that local drift was not checked. This optional read-only check also works in dry-run and does not replace any required evidence.
- One plan approval gate; reuse explicit approval for the same plan/scope. Never proceed while a question is pending or manufacture approval from a timeout, turn ending or cancellation.
- Two execution failures at a stage stop the run; preserve the workspace and report the task, sessions and last error. Findings are not execution failures. Record attempts; never reset them on resume.
- Ship owns verification, publication, CI and feedback loops. No direct push/PR shortcut around ship. Merge and deployment are separate actions; ship merges only where the repository guide opts in (ship Step 9), and checks production after the deploy only where it opts into that too (ship Step 10).
- Dependencies: native file/search/shell tools, repository guides, this plugin's ship/verify/pick-up-linear-ticket workflows, and the selected review/implementation route. Use installed brainstorming/planning skills when available; otherwise perform the planning steps below directly. Missing external integrations remain visible blockers when required.
- Read command dependencies as workflows; slash commands are not shell executables. Locate MCP capabilities by function and use the schemas actually exposed by the host.

Arguments: a ticket or task description, optional execution/review routes (e.g. `--direct`, `--impl <model>`, `--review <model>`). For a ticket, use this plugin's pick-up-linear-ticket workflow for authorized context/claim actions. For an ad-hoc task, omit ticket operations. `--dry-run` is a read-only preview: no claim/status changes, worktree provisioning, child invocation, commits, publication or completion signals; show the proposed stages and capability gaps, then stop.

## Stage 1 — Plan

1. Read the request, current task/PR ownership, repository guides and existing work. In Kandev, reuse its task/worktree and canonical plan. Load and preserve user edits to the plan before updating it.
2. Establish acceptance criteria and write a plan with task file paths, expected tests and effort: low for mechanical changes, medium for routine feature work, high for cross-cutting integration, xhigh for subtle algorithms or correctness.
3. Plan architecture, contracts, edge cases and acceptance criteria. Identify sensible increments that could be reviewed and released after their predecessors, with their purpose and dependencies. **PR boundaries are provisional** and may evolve within the approved scope/contracts. Tasks need not map one-to-one to PRs. Do not estimate or optimize for line counts during planning; ship finalizes packaging.
4. Record dependency constraints and their source. Prefer existing facilities or supported official SDKs/established libraries where they remove substantial protocol or schema plumbing. An absent manifest is not a dependency ban. Surface the cost of an explicit restriction at the plan gate; never silently override it. Small checks do not automatically need libraries.
5. Record runtime assumptions relevant to the design: lifetime, writers/processes, recovery/persistence, acceptable data loss and trust boundaries. Ephemeral/single-tenant does not imply one process or trusted input. Journals, locks, retries and supervisors require a concrete failure case; retain necessary input/filesystem protections.
6. Plan audit through the selected fresh reviewer: supply the plan, constraints and repository, ask for `READY` or `REVISE` with concrete issues and evidence. Assess sensible delivery increments and integration risks without fixed PR boundaries or line estimates.
   - **Architectural Observation Rule**: Auditors evaluate defects strictly against the approved ticket acceptance criteria and explicit repository constraints. Environmental, platform-level or host trust-boundary limitations (e.g. host identity, OS user isolation, container network access) that the ticket did not ask to change must be classified as non-blocking `Architectural Observation` for future work, never a blocking `REVISE` defect.
   - **One Audit Round Cap**: Exactly one plan audit round. The coordinator reviews findings once: accepts valid omissions/risks, rejects out-of-scope expansions with clear rationale, updates the plan, and summarises accepted/rejected dispositions at the human gate. Carry unresolved audit findings into the human decision. Missing/failed review is incomplete, not READY. If review permission must be obtained at the plan gate, mark the audit pending there and run it immediately after approval, before implementation. Material revisions require a decision; never label an unaudited plan READY.
7. **Gate brief.** Present the plan in two layers: a brief for the user on top, the full plan for the agent below it. Ask once, unless this exact scope already has explicit approval. Observe the tool's waiting contract: pending or timeout means stop and wait, never approve on a timeout; rejection means revise or end. Start implementation only after approval.
   - **Tier:** Full when any task is high or xhigh, there are more than 3 tasks, the run itself performs an effect beyond the branch, PR and ticket status (`prod_data`, `migration`, `deploy`, `external_message`, `permission`, `spend`; the user's later merge and any deploy it triggers do not count, nor do ship's merge on green and production check in a repository whose guide opts into them, which the meta line names as `merges on green` and `checks prod as canary`), a one-way-door decision is open, or the change is user-facing. Otherwise Light: a one-glance confirm of at most 10 lines and 800 characters whose one question is the approval question.
   - **Full brief:** at most 25 lines and 2,000 characters, excluding one Mermaid block, used when a picture explains the change. Order: a meta line (`Full gate · 3 tasks · audit: 1 fix taken`, plain), one blockquote of `> **What:**` and `> **Why:**`, one plain sentence each (at most 160 characters, no code names; mechanics go under Agent detail), then the Mermaid before/after picture if any (`flowchart LR`, Before and After subgraphs, at most 7 nodes a side, the changed node marked; skip it for docs, config or single-file changes), a `**Effects:**` line naming every effect the run itself performs beyond the branch, PR and ticket status, decisions, `**Defaults I'm taking:**` as one paragraph of items joined by ` · `, the skim layer, the task table with an effort column, then the audit in one line (verdict, accepted and rejected counts); an unresolved finding becomes a decision or a default. Light keeps the same order without the picture, `Effects:` line and decisions.
   - **Skim layer:** between the defaults and the task table, outside the brief's budget: `**Done when**` then a task list of at most 4 outcomes a user would notice, each `- [ ] **<2 to 4 word gist>** <rest>`, and `**How**` then at most 3 numbered steps with no bold. Each item is at most 120 characters with no code names. Every `##` section under Agent detail opens with one bold `**In short:**` sentence. Separate every block with a blank line, so each one renders as its own card.
   - **Decisions:** one-way doors only, at most 3, asked in one bundle with the approval question. `(Recommended)` option first; every option states its consequence and whether it is reversible or one-way. Two-way doors go under `Defaults I'm taking`, which the single Approve covers.
   - **Approval question:** `Approve (Recommended)`, `Revise`, `Talk first`. Question text uses paragraphs, lists and bold only, opens `**Decision needed:**` and has at most two emoji, each with a text label. Bold lead-ins open with a level word when one fits (Risk, Decision, Done, Blocked).
   - **Talk first or a typed answer:** discuss through plan comments or chat, update the plan, then re-ask opening with `Changed since rN` (at most 5 bullets, each tied to the feedback). Never re-send the whole brief unchanged.
   - **Kandev:** the brief and skim layer top the canonical plan, then a divider and `## Agent detail` (acceptance criteria, architecture, tasks with paths and tests, increments). Full gates add `show_rich_output_kandev` tiles (tasks, effort mix, migrations, effects) and a warning callout for effects. Anything that needs the user (approve, merge, a read-back, a credential) is asked with Kandev's question tool so it reaches the Needs-you inbox and notifications, never only in prose.
   - **Elsewhere:** the same markdown brief through the host's question facility. Rich previews are optional, reflect the same plan revision and never depend on Claude Artifacts.
   - **Bookkeeping** (routes and identities, permitted-effects detail, runtime assumptions, dependency constraints, audit dispositions) stays out of the brief: it sits under Agent detail and Stage 2 copies it into `.e2e/handoff.md`. The brief points to it in one line.

## Stage 2 — Workspace and handoff

Use branch prefix `jjholmes927-`. If `[ -f "$(git rev-parse --git-dir)/gitdir" ]`, reuse the current linked worktree, irrespective of launcher. Do not create nested worktrees. Otherwise prefer the repository's `bin/create_worktree`; use an available worktree workflow or native Git only when no project provisioner exists. Validate the repository's environment and isolated runtime, not just the checkout's existence.

Create `.e2e/` and exclude it using `git rev-parse --git-path info/exclude` (a worktree's `.git` is a file). Keep the plan local/untracked unless the user requested it committed. Use Kandev's canonical plan when present, with a revision/hash in the local handoff.

**Review-timing arm.** Each run is in arm A (fresh review at the end) or arm B (fresh review as you go), decided once here: an explicit `--arm A|B` argument wins; otherwise the ticket's number decides (even → A, odd → B); with no ticket, the first character of `printf %s "$branch" | shasum` decides (`0` to `7` → A, `8` to `f` → B). Record the arm in `.e2e/handoff.md`, keep it on resume, and log it with one shell line: `bash "${CLAUDE_PLUGIN_ROOT}/scripts/ledger-log.sh" e2e-run --arm <A|B> --ticket <id|none>`.

Maintain `.e2e/handoff.md` and `.e2e/sessions.tsv` with task/issue, approved plan revision and actions, approved acceptance criteria per PR slice, gate tier and brief revision, source revision, routes, harness/model identity, repo/base/head/tree, runtime, stage/owner, attempts and budgets, sessions, findings/dispositions, evidence and next action. No secrets. Read these and current Git state on resume, including under another harness; verify previous external outcomes before repeating actions. A changed tree invalidates dependent evidence. Never resume past a pending decision or cancellation.

## Stage 3 — Implement each task

1. Give the implementer the approved task, neighbouring constraints, slice acceptance criteria, dependency/runtime decisions, repository guides and the run's arm, and instruct it to run the `making-changes` skill for the task (it carries tests first, `ponytail`, the good-code rules, verification and the self-check). Name the skill by its installed path (`${CLAUDE_PLUGIN_ROOT}/skills/making-changes/SKILL.md`) for routes that can't load skills by name. It never overrides the approved plan, the repository guides or this stage's rules. Include: no new explanatory/doc/rationale comments; only machine-required directives and corrections to existing stale comments. Never compress syntax, strip useful whitespace or omit tests to fit a size limit. Run configured formatting/linting. Do not commit in a delegated task.
2. Execute through the selected route. Codex: `scripts/e2e-codex.sh run <worktree> <effort> <prompt-file>`; capture its session. Native: send a bounded implementation brief, never `/e2e` or an instruction to orchestrate further agents. Direct: implement in this session within the approved scope. Delegated children cannot change the route or publish.
3. Record status and observed diff/tests. Nonzero failure, empty/malformed response, or no intended change without evidence the task is already satisfied: one retry with the actual error. Second execution failure stops. Missing credentials/capabilities are blockers, not reasons to burn retries or take over an unauthorized route.
4. Checkpoint only intended files; preserve unrelated work. Commit with an imperative task message and record the SHA. Then run `bash "${CLAUDE_PLUGIN_ROOT}/scripts/ledger-log.sh" flush` (one shell line), which records any events a sandboxed implementer could not send. Native/direct implementation does not require a fictional Codex thread ID.

## Stage 4 — Implementer self-review

`making-changes` step 6 is the self-review: quality signals on the task's changes, then the diff checked against every loaded rule. Recapture SHA/tree after any later edit or amend; stale identities never feed later review.

## Stage 5 — Task checkpoints and review policy

Tasks record clean checkpoints with passing tests.

- **Arm A:** do not dispatch independent reviewer subagents during active feature construction; cross-model adversarial review is consolidated at Stage 6 over the complete branch diff. (If an explicit user argument requires per-task independent review, use the selected fresh reviewer on the exact task commit with at most one fix round per task; record in handoff.)
- **Arm B:** each task whose `making-changes` step 7 trigger fires (it loaded `06`, `08` or `09`, changed more than 150 lines, or had a strong signal) gets a fresh `good-code-review` of its commit before the next task starts, with at most one fix round per task. The coordinator runs that review on every route, in a fresh read-only context (the selected review route), and returns P1 and P2 findings to the implementer; implementers never start reviewers. Record each review and its findings in the handoff.

Stage 6 runs in both arms.

## Stage 5b — Quality signals

After the last task checkpoint, the coordinator runs `scripts/quality-signals.sh "$BASE"` once in the worktree, using the repository's own runtime (for example its Node version). It writes `.e2e/quality-signals.md`: crapper scores for functions in changed TS/JS/Go/Python files, dryer duplicates that touch a changed file, and rubycritic ratings for changed Ruby files. Duplicates and Ruby methods that overlap the branch's changed lines are marked "(changed by this branch)". Vitest projects get coverage from their test script; set `QUALITY_COVERAGE_CMD` when the repository measures coverage another way.

Signals never block the run. Copy the report's "Not run or incomplete" lines into the handoff. The tools come from dotfiles (`upstream-skills/tools.txt`).

Set `E2E_HARNESS` to the actual launch harness (`claude`, `codex`, `cursor` or
`opencode`), and `E2E_TASK_ID` / `E2E_SESSION_ID` when known. The same script
collects the repository's configured RuboCop, ESLint and jscpd findings into
`.e2e/lint-advisories.md` and JSON, including changed bodies below unchanged
declarations. No configured tool is treated as a clean run if it failed.

## Stage 6 — Comprehensive branch review

Use the selected fresh reviewer to check the whole branch (`base...HEAD`) against approved scope: task coverage, naming, duplication, dead code, structural readability and complexity justified by runtime/dependency constraints.

**Two lenses, run in parallel**, each in its own fresh read-only reviewer context on the same route and head SHA, each given `.e2e/quality-signals.md` as input:
- **Good code:** the `good-code-review` skill (correct, safe to change, wired up, retry-safe, reads the last release).
- **Ponytail:** the `ponytail-review` skill (does every line need to exist, and what breaks in the code outside the diff).

Give each reviewer the skill by its installed path when the route can't load skills by name: `good-code-review` sits in this plugin's `skills/` directory, and `ponytail-review` is linked into each harness's `skills/` folder (for example `~/.claude/skills/` or `~/.codex/skills/`). A lens that is missing, fails or times out is recorded as incomplete, never as clean; the review is then not READY, and that gap goes into the final report.

**Merge** both lists before any repair: deduplicate by file:line and root cause, keep the highest severity either lens gave, and note which lens raised each finding. A "this could be cut or simplified" finding is P3 unless the code is dead or duplicated. A quality signal on code the branch changed requires an explicit fix, keep or dismiss decision. It is P2 when the evidence establishes a defect or missing tests on risky behavior; an unmeasured coverage value or a threshold alone is not that evidence. Each lens checks crapper's list against the diff, since only dryer and rubycritic items are marked. Other signals, and D or F class grades, stay P3 hints; for a D or F class the branch touched, suggest a follow-up ticket in the handoff. Never accept a finding that removes validation, error handling, security or accessibility. Record both lenses' identities, head SHA, outcomes and the merged dispositions in `.e2e/handoff.md`. Then run `scripts/quality-signals.sh record <accepted> <dismissed>`: merged findings that cite a signal and were kept or fixed, and signal items a lens rejected. This feeds the signals' hit rate. Log each accepted merged finding with one shell line: `bash "${CLAUDE_PLUGIN_ROOT}/scripts/ledger-log.sh" finding --stage e2e-review --principle <1-13|tests|other> --severity <P1|P2|P3> --arm <A|B> --by e2e`. The principle is the good-code principle the finding breaks, numbered in `${CLAUDE_PLUGIN_ROOT}/skills/good-code/SKILL.md` (`tests` for test quality, `other` when none fits).
1. Require concrete severity, scenario, file/line and evidence; instruct the reviewer to try to refute each finding and verify with executable reproductions in a scratch directory where possible. Apply the **Architectural Observation Rule**: platform/infra limitations outside ticket scope are recorded as non-blocking observations, not blockers.
2. Check candidate release increments without their successors; a green final stack does not establish earlier slices' readiness.
3. One repair loop through the implementer over the merged list: address valid P1/P2 findings, each repair running `making-changes` steps 1 to 6, run affected test verification, and update the branch before PR slicing; retain remaining findings explicitly.

Review the affected lint advisories in that same pass. Their thresholds alone do
not trigger the P2 rule above: justify severity with a concrete defect, and keep
readable units together when splitting would obscure their purpose. Record each
decision with `python3 -B ${CLAUDE_PLUGIN_ROOT}/skills/e2e/scripts/advisory_review.py
decide <finding-id> <fixed|kept|dismissed> '<reason>'` (one shell line). `fixed`
runs a fresh scan and refuses a claim based on changed lint policy or added
suppressions. The other outcomes require current code and a reason. Rescan after
repairs, then run the same entry point with `check` before handoff. Missing
decisions, stale evidence, tool failures and blocking offenses remain incomplete.
Decisions stay in `.e2e/lint-decisions.jsonl`; include unresolved items in the
handoff. Existing review/fix budgets apply; this introduces no extra review stage.

## Stage 7 — Ship and hand back

1. Invoke this plugin's ship workflow per PR branch in dependency order. Ship enforces both **at most 500 total added/deleted lines** against the actual base and **an incrementally releasable, understandable unit**. A PR may depend on predecessors, never on successors to restore correctness. Checkpoint commits are candidate boundaries only. No compression, omitted tests or broken intermediate states. Each slice needs its own formatting, verification, fingerprint, readiness/size gates and CI evidence. When shipping a multi-PR stack, push the branches and create PRs with their respective bases, and watch CI concurrently across the stack where supported rather than blocking sequentially. Do not stage a local plan or `.e2e/` artifacts. Pass ship the approved acceptance criteria from `.e2e/handoff.md` so verification checks the plan, not only the diff.
2. Ship owns all CI repairs, at most three total rounds across re-entry/resume; return repairs to the selected implementer, which runs `making-changes` steps 1 to 6 for each, and reverify changed code. The parent's two-execution-failure stop still applies. Do not start another CI budget.
3. Carry unresolved findings visibly in the PR using the already-authorized publication route; record any posting/permission failure as outstanding rather than silently claiming completion.
4. Read back PR/head and required CI outcomes. Only then move an authorized Linear ticket to In Review, using the available integration, unless ship already merged the PR. After ship's production check, move the ticket on its verdict (ship has already posted the verdict or its link there): ✅, with or without a `Deferred:` list → Done; 🟡, 🔴 or no verdict (deploy failed, skipped or timed out) → In Review with the report, moving it back if anything already moved it to Done. Record the verdict and deployed SHA in `.e2e/handoff.md`. While any `checked after deploy` promise is unchecked (ship handed back before Step 10, or only part of a stack landed), keep the ticket In Review, moving it back if needed. Any other merge without a production check leaves the ticket state to the repository's merge automation. Never mark Done from PR readiness. Ad-hoc work has no ticket lifecycle. Failures remain blocked/in progress with the workspace and evidence preserved.
5. Report PRs, task outcomes, review/fix counts, findings, evidence gaps, identities and remaining work. Log the run once: `bash "${CLAUDE_PLUGIN_ROOT}/scripts/ledger-log.sh" e2e-done --arm <A|B> --ticket <id|none> --minutes <minutes since Stage 2>`, adding `--tokens <n>` when the total is observable. No Fleet command is needed for Kandev state. Where a Kandev step requires an explicit completion signal, call the exposed `step_complete_kandev` only when that step's own criteria are evidenced and no decision/action is pending. If unavailable, report the missing handoff; never substitute a turn ending or a Review column for success. In Kandev, end with a question card for any action left to the user, such as merging (unless ship landed the PR under the repository's merge policy), a revert PR from a 🔴 production check, or a production read-back that no ✅ production check covered.

## Codex route details

Wrapper: `${CLAUDE_PLUGIN_ROOT}/skills/e2e/scripts/e2e-codex.sh`. Use its `run`, `resume`, `review` and `audit` forms. Review/audit enforce read-only shell access; implementation uses workspace-write only within the approved route. Reviewers must not use state-changing MCP tools; disable such integrations for required read-only review. If the host cannot enforce the required boundary, block that route.

For contextual reviews use `audit` with a complete bounded brief and required result format. Native `review` is appropriate when commit/base scope supplies enough context. Resume implementation only using its recorded session and model. Model flags identify the requested model; report resolved identity only when independently observable. Do not claim provider diversity from the CLI name.
