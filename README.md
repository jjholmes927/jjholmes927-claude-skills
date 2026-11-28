# Claude Skills

A collection of Claude Code skills to enhance your development workflow, packaged as the `joel-workflow` plugin.

## Marketplace Overview

This repository is a Claude Code plugin marketplace containing one plugin, `joel-workflow`: skills that automate common development tasks.

## Workflow Skills

All invocable as slash commands (e.g. `/ship`) or automatically by Claude from their descriptions.

| Skill | Description |
|---------|-------------|
| `/ship` | End-to-end ship workflow: format, commit, verify with evidence (always), push, PR, CI watch, review consolidation |
| `/verify` | Evidence-based verification of any change — routes UI to /verify-ui; telemetry, APIs and jobs get real invocations and read-backs |
| `/verify-ui` | UI arm of /verify — prove a UI flow in a real browser via agent-browser (localhost or staging) |
| `/pick-up-linear-ticket` | Claim a Linear ticket and set up a branch to start implementation |
| `/brag-doc` | Generate weekly brag doc entries from GitHub activity |
| `/skill-reviewer` | Review a Claude Code skill for structural and domain quality |
| `/newspaper` | Rewrite a draft into the newspaper model: headline, impact, detail-on-request |
| `/writing-good-tests` | Rules for writing tests: one check per unit or component test, one journey per browser end-to-end test, no fakes of our own code |
| `/making-changes` | The loop for every non-research change: size it, load good-code rules, tests first, smallest change, verify, self-check with quality signals, a fresh review when risky, one report line |
| `/good-code` | Joel's 13 ranked good-code principles, with rules for writing and questions for reviewing; core ones load for every change, the rest when a change triggers them |

## Available Skills

### 📋 [Guideline Refresher](skills/guideline-refresher/)

Auto-refresh coding guidelines based on codebase patterns, PR reviews, and approved code.

**What it does:** Analyzes your git history, merged PRs, and review comments to generate evidence-based coding guidelines that reflect your actual practices—not outdated documentation.

**Perfect for:**
- Keeping guidelines current after migrations or refactorings
- Documenting actual team patterns from approved code
- Generating area-specific rules (frontend, backend, utils, etc.)

**Links:**
- 📖 [Full Documentation](skills/guideline-refresher/README.md)
- 🚀 [Usage Examples](EXAMPLES.md)

### 🚢 [E2E](skills/e2e/)

Full delivery pipeline: Claude/Fable plans with one approval gate, codex/Sol implements each task headlessly with graded reasoning effort, quality signals (crapper, dryer, rubycritic) whose hits in changed code are fixed by a branch review with good-code and Ponytail lenses merged into one fix loop, then ship to PR with CI watch.

### 🌊 [Kandev Orchestrate](skills/kandev-orchestrate/)

Coordinates multi-ticket, multi-repo implementation waves across independent Kandev sessions. Manages topological dependencies (`blocked_by` + `start_when_unblocked`), provisions isolated git worktrees via `exec-worktree`, honors the two human approval gates (plan approval and PR merge), and presents a real-time status dashboard. Replaces legacy tmux `orchestrating-lanes`.

### 🔍 [Investigate](skills/investigate/)

Findings, not code: claims the Linear ticket, ranks hypotheses before hunting evidence, posts a ≤300-word comment where every claim carries a link or record id and every unreachable source is flagged up top, then hands the ticket to In Review. The `agent:investigate` fleet watch runs it as `/investigate <ticket>`.

### ✅ [Good Code Review](skills/good-code-review/)

Read-only review of a PR, branch range or commit against the `good-code` skill's principles, read fresh every run (`$GOOD_CODE_CHECKLIST` overrides them). Reads callers outside the diff, tries to disprove each finding, and reports severity, principle, file:line, scenario and evidence. No checklist means no review. `/e2e` Stage 6 runs it as its good-code lens.

### 🧩 [UI Component Review](skills/ui-component-review/)

Reviews component APIs, composition, styling ownership, and design-system fit against project guides, existing primitives, and applicable upstream contracts. Reports what to keep, the smallest justified changes, sources consulted, and verification limits. Use `/ui-component-review <component or PR>`; it also guides already requested UI implementation.

### 👀 [Codex Collab](skills/codex-collab/)

Pulls codex/Sol in as a read-only second pair of eyes on whatever workflow is running: cross-model review, corroboration of a conclusion, or a blind second opinion on a design — with graded reasoning effort and honest disagreement reporting.

### 🔁 [Dev Workflow Iterate](skills/dev-workflow-iterate/)

Periodic review of the workflow itself: instruments-first evidence, an adversarial panel that attacks the draft, a blind Sol opinion, and deletion-first output. Light mode (~30 min pulse) or deep mode (quarterly, expensive). Iron laws: prior art before proposals, live-verify tool claims, no new surfaces.

### ✍️ [Writing PR Descriptions](skills/writing-pr-descriptions/)

PR bodies a reviewer absorbs in 30 seconds: What / Why with 3-bullet section caps, one idea per sentence, outcome-not-inventory, stack etiquette. Ships with [VOICE.md](skills/writing-pr-descriptions/VOICE.md) — Joel's mined tone-of-voice guide (guidelines; SKILL.md rules always win). Owns the body format for `/ship` and works standalone to draft or tighten any PR description.

## Installation

### From Marketplace (Recommended)

```bash
# Add marketplace
/plugin marketplace add jjholmes927/jjholmes927-claude-skills

# Install plugin
/plugin install joel-workflow@jjholmes927-claude-skills
```

### Manual Installation

```bash
# Clone and install all skills
git clone https://github.com/jjholmes927/jjholmes927-claude-skills.git
cd jjholmes927-claude-skills
./install.sh
```

## Quick Start

Once installed, skills work automatically:

```
You: "Refresh guidelines for frontend/components"
Claude: [Uses guideline-refresher skill automatically]
```

Or run directly from command line:
```bash
~/.claude/skills/guideline-refresher/refresh.sh --area frontend/components
```

## Contributing

Contributions welcome! To add a new skill:

1. Create a directory under `skills/{skill-name}/`
2. Add `SKILL.md` with skill definition
3. Add implementation files (Python, shell scripts, etc.)
4. Add `README.md` with documentation
5. Update this README with the new skill
6. Update `plugin.json` with the skill metadata

## Workflow evaluations

`evals/cases.json` holds 52 cases: stage decisions and production verdicts
graded on exact answers, promise lists, two `/e2e` plan gates, paired
defective/correct code reviews, and a small implementation checked by
independent behavioural assertions. Python 3 and Git are the only dependencies
for preparation and grading. Gate cases hand the agent a plan fixture from `evals/fixtures/` and grade
its brief on tier, effects, line and character budget, order, the What/Why
lines, decision limits and the checklist skim layer.

```bash
python3 -B -m unittest discover -s evals -p 'test_*.py'
python3 -B evals/run.py list
python3 -B evals/run.py run --model gpt-6-astra --case stale-verification
```

`run` invokes authenticated Codex with an explicit model, fresh sessions, a
120-second timeout per case, native read-only/workspace-write permissions and
network-disabled workspace tools. It ignores user config and execution rules;
this is a controlled baseline, not a test of your installed plugins or Kandev
profile. No production workflow commands are executed. Model calls consume the
CLI account's normal usage. Omit `--case` to run the suite; repeat it before
using results to choose a default model. `--source-root` selects another source
checkout with the same workflow paths.

Results go to a new temporary directory by default. Each case preserves its
prompt, source hashes, initial file hashes, response, logs, duration, requested
model and grade. Resolved model identity remains unknown unless independently
confirmed; the requested name alone does not establish it. CLI failures,
timeouts and incomplete responses are separate from failed quality checks.

For another harness, use `prepare --output /absolute/new-directory`, run each
`prompt.txt` in its adjacent `workspace` with appropriate native permissions,
and save the final JSON as the adjacent `response.json`. Then use
`grade --output /absolute/new-directory`. The preparation and grading protocol
does not depend on Codex; automatic launch currently supports Codex only.
Keep graders and expected answers outside the agent's workspace.

### On Claude

`evals/plugin_eval.py` runs the decision and verdict cases on Claude through
`claude plugin eval`, which loads this plugin, runs each case three times and
also runs it without the plugin, so the report shows what the skills change.
The case tells the model which skills to load; verdict cases get their recipe
fixture from a generated scaffold script. Generated cases go to the git-ignored
`evals/claude/`, results to `evals/results/`.

```bash
python3 -B evals/plugin_eval.py run --model claude-opus-5-5 --concurrency 4
python3 -B evals/plugin_eval.py run --model claude-opus-5-5 --case prod-check-pass --runs 1 --no-publish
```

To check a skill change, compare it with its base before opening the PR:

```bash
python3 -B evals/compare.py origin/master --model claude-opus-5-5
```

It runs only the cases whose skill folders changed, on both versions, and
prints a before/after table. A case that loses 2 or more of its 3 runs counts
as a drop and the command exits 1; losing one run is normal wobble. Scores are
cached in `~/.cache/skill-evals` by the case and its skill folders' contents,
so an unchanged version never runs twice.

When no case drops and every case has a score, `compare.py` prints an
`eval-stamp:` line. A PR that changes a skill some case covers must carry that
line in its body (inside a collapsed `<details>` block with the table is fine):
the eval-stamp CI job recomputes it from the PR head and fails when it is
missing or stale. The job never calls a model. A run narrowed with `--case`
prints no stamp.

Runs use your Claude login and count against its usage; the report shows the
API-equivalent cost. Plan gates, promises, reviews and the implementation case
have Python graders, so they still run only through `run.py`.

Decision cases assess instruction interpretation, not tool enforcement. Code
cases check actual file changes and outcomes. Review explanations still need
human spot-checks. Live watcher deduplication, approval/cancellation transitions,
publication, deployment and cross-harness resume remain integration work. Add
cases from observed failures without teaching their expected answers in prompts.

## License

MIT - See LICENSE file for details

## Contributing

Every change under `skills/` needs a version bump in `plugin.json` and both version fields in `.claude-plugin/marketplace.json`, otherwise installed copies never pick it up. CI enforces this on `master` and a local pre-push hook catches it earlier:

```bash
bash scripts/setup-dev.sh
```

`master` only accepts pull requests with the version and adapter compatibility checks green. CI imports each candidate into temporary Codex, Cursor and OpenCode installations and checks complete coverage, source parity and repeat imports.

The required adapter check also runs bundled workflow behavior tests. Developer
setup enables the version hook per checkout and preserves existing custom hooks.
Configured lint diagnostics can be collected independently with
`python3 -B skills/e2e/scripts/lint_advisories.py <base> --harness codex`.
It writes local reports under `.e2e/`; successful scans with advisories exit 0,
blocking findings exit 1 and incomplete scans exit 2. No lint rules are enabled
or changed by the collector.

Shared E2E and standalone ship also require explicit advisory dispositions;
see [advisory review](docs/advisory-review.md) for commands, telemetry and limits.

Shared skill content belongs here. Dotfiles owns harness compatibility and installation, and installed caches are generated outputs. Test unpublished changes in temporary targets; after merging a release, run `workflow-sync` from dotfiles to update the marketplace plugin and every installed adapter. Start fresh sessions afterwards. A skill-only change needs no dotfiles commit.
