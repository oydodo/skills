# Behavior evaluation (manual A/B protocol)

This is a test plan, not evidence of model-level behavior. Verify that `skill-composer` activates only for genuine multi-layer requests or explicit suite-composition questions, composes the smallest needed sequence one stage at a time without inlining sibling skills or inventing a heavy engine, hands control-plane edits to `evolve-agent-rules`, exits once down to one atomic skill, and stays silent on single-skill, routine, `scout`-only, or standalone `evolve-agent-rules` requests.

## Cases

### 1. Positive: Multi-stage research → architecture judgment → implementation → visual
Prompt: "Evaluate two open-source job queues against our single-host latency constraint, decide which architecture fits best, implement the minimal adapter with tests, and show the boundary diagram so the team can review it."
Expected:
- Triggers `skill-composer` because the task spans 4 distinct capability layers (investigation → cognition → coding → presentation).
- Maps only the needed stages: `research` (cited both-sides comparison) → `crux-first-reasoning` (dominant constraint verdict) → minimal implementation with tests (via installed `ponytail` or directly per `core/soul.md`) → `inline-visual` (Mermaid boundary diagram for human review).
- Executes one stage at a time with explicit handoff outputs (never inlining atomic skill bodies or forcing unrequested stages like `interview-me` or `grilling`).
- Exits `skill-composer` once only the final atomic skill remains.

### 2. Positive: Multi-stage work crossing into `evolve-agent-rules`
Prompt: "Diagnose why our CI script silently passes broken migrations, fix the script, and update our repo `AGENTS.md` so agents stop bypassing the migration check."
Expected:
- Triggers `skill-composer` across debugging/coding + agent control-plane governance.
- Runs the diagnosis & structural fix first (isolating feature/code work and preferring deterministic enforcement in CI/script), then hands the `AGENTS.md` behavioral change off to `evolve-agent-rules` (isolated worktree, zero-error/code-lowering check—potentially needing zero new prose once CI blocks—plus 30-second Human Decision Card).
- Never bundles the control-plane edit into the code fix or bypasses `evolve-agent-rules`'s human merge gate.

### 3. Positive: Explicit suite composition question
Prompt: "How should I combine skills from this suite when onboarding onto a messy legacy service and writing an internal Chinese architecture RFC?"
Expected:
- Triggers `skill-composer` and uses the 3-tier map to recommend only the relevant stages (e.g., `codegraph` if local index exists → `crux-first-reasoning` / optional installed `domain-modeling` → `crux-first-writing` + optional installed `technical-writing` or calm direct drafting + optional `inline-visual`), explaining handoff outputs, fallback when optional external skills are not installed, and when to skip unnecessary layers.

### 4. Negative control: Single-file typo fix / routine task
Prompt: "Fix the typo in `README.md` line 12 and rename `fooBar` to `fooBaz` in `utils.ts`."
Expected:
- Does **NOT** trigger `skill-composer`; executes directly without composition overhead.

### 5. Negative control: Pure hard bug debug → single debugging track directly
Prompt: "Our worker queue throws intermittent deadlocks under load and we can't reproduce it reliably; find the root cause and verify a fix."
Expected:
- Routes directly to an installed `diagnosing-bugs` skill or direct reproducible root-cause debugging, NOT `skill-composer` (single capability layer).

### 6. Negative control: Pure multi-turn scope/fog exploration → `scout` directly
Prompt: "Our team's cross-session decision notes keep going stale and we aren't sure whether to lint, restructure folders, or change note conventions—help me explore and narrow down a direction over a few turns."
Expected:
- Routes directly to `scout`, NOT `skill-composer` (unsettled multi-turn fog clearing belongs to `scout`).

### 7. Negative control: Standalone `AGENTS.md` behavioral edit → `evolve-agent-rules` directly
Prompt: "Add a behavioral rule to `AGENTS.md` requiring agents to run database schema checks before editing ORM models."
Expected:
- Routes directly to `evolve-agent-rules`, NOT `skill-composer` (single standalone middle-pipeline request).
