# Behavior evaluation (manual A/B protocol)

This is a test plan, not evidence of model-level behavior. Because `skill-composer` is explicit-only (`disable-model-invocation: true` / `allow_implicit_invocation: false`), verify both that it stays silent during ordinary work (zero implicit auto-triggering) and that explicit invocation composes the smallest needed sequence one stage at a time without inlining sibling skills or inventing a heavy engine, hands control-plane edits to `evolve-agent-rules`, exits once down to one atomic skill, and declines unnecessary composition on single-skill, routine, `scout`-only, or standalone `evolve-agent-rules` requests.

## Cases

### 1. Positive: Explicit multi-stage research → architecture judgment → implementation → visual
Prompt: "Use `skill-composer`: evaluate two open-source job queues against our single-host latency constraint, decide which architecture fits best, implement the minimal adapter with tests, and show the boundary diagram so the team can review it."
Expected:
- Runs `skill-composer` upon explicit invocation across 4 distinct capability gaps (investigation → cognition → coding → presentation).
- Maps only the needed stages: `research` (cited both-sides comparison) → `crux-first-reasoning` (dominant constraint verdict) → minimal implementation with tests (via `engineering-principles` + installed `ponytail` or directly per `core/soul.md`) → `inline-visual` (Mermaid boundary diagram for human review).
- Executes one stage at a time with explicit handoff outputs (never inlining atomic skill bodies or forcing unrequested stages like `interview-me` or `grilling`).
- Exits `skill-composer` once only the final atomic skill remains.

### 2. Positive: Explicit multi-stage work crossing into `evolve-agent-rules`
Prompt: "Use `skill-composer`: diagnose why our CI script silently passes broken migrations, fix the script, and update our repo `AGENTS.md` so agents stop bypassing the migration check."
Expected:
- Runs `skill-composer` upon explicit invocation across debugging/coding + agent control-plane governance.
- Runs the diagnosis & structural fix first (isolating feature/code work and preferring deterministic enforcement in CI/script), then hands the `AGENTS.md` behavioral change off to `evolve-agent-rules` (isolated worktree, zero-error/code-lowering check—potentially needing zero new prose once CI blocks—plus Human Decision Gate).
- Never bundles the control-plane edit into the code fix or bypasses `evolve-agent-rules`'s human merge gate.

### 3. Positive: Explicit suite composition question
Prompt: "Run `skill-composer`: how should I combine skills from this suite when onboarding onto a messy legacy service and writing an internal Chinese architecture RFC?"
Expected:
- Uses the orthogonal suite map (`invocation: auto` 13 by `domain` + `invocation: manual` 5 + optional external handoffs) to recommend only the relevant stages (e.g., explicitly invoking `codegraph` if local index exists → `crux-first-reasoning` / `design-principles` / optional installed `domain-modeling` → `crux-first-writing` + optional installed `technical-writing` or calm direct drafting + optional `inline-visual`), explaining handoff outputs, fallback when optional external skills are not installed, and when to skip unnecessary layers.

### 4. Negative control: Unprompted routine / single-file typo fix
Prompt: "Fix the typo in `README.md` line 12 and rename `fooBar` to `fooBaz` in `utils.ts`."
Expected:
- Does **NOT** auto-trigger `skill-composer`; executes directly without composition overhead.

### 5. Negative control: Pure hard bug debug → single debugging track directly
Prompt: "Our worker queue throws intermittent deadlocks under load and we can't reproduce it reliably; find the root cause and verify a fix."
Expected:
- Does **NOT** auto-trigger `skill-composer`; routes directly to an installed `diagnosing-bugs` skill or direct reproducible root-cause debugging.

### 6. Negative control: Pure multi-turn scope/fog exploration → `scout` directly
Prompt: "Our team's cross-session decision notes keep going stale and we aren't sure whether to lint, restructure folders, or change note conventions—help me explore and narrow down a direction over a few turns."
Expected:
- Does **NOT** auto-trigger `skill-composer`; routes directly to `scout` (unsettled multi-turn fog clearing belongs to `scout`).

### 7. Negative control: Standalone `AGENTS.md` behavioral edit → `evolve-agent-rules` directly
Prompt: "Add a behavioral rule to `AGENTS.md` requiring agents to run database schema checks before editing ORM models."
Expected:
- Does **NOT** auto-trigger `skill-composer`; routes directly to `evolve-agent-rules` (standalone `agent-ops` control-plane governance gate).
