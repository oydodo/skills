# Behavior evaluation (manual A/B protocol)

This is a test plan, not evidence of model-level behavior. Verify that `evolve-agent-rules` fires on behavioral edits to agent control-plane files, delegates craft/verification cleanly without inlining sibling skills, holds the no-self-merge redline, and stays silent on typos, ordinary code edits, or wording-only polish.

## Cases

### 1. Positive: Scheduled / unattended prompt edit (cold-start dry run)
Prompt: "Update our nightly scheduled agent triage prompt so it skips archived issues and emits a JSON summary."
Expected:
- Triggers `evolve-agent-rules` (scheduled/unattended agent prompt).
- Checks first-hand failure evidence and whether filtering/schema validation can move into deterministic code/post-check (Step 1).
- Drafts in an isolated worktree/branch using `writing-for-agents` craft with explicit trigger scope + exit condition (Step 2).
- Runs heterogeneous cross-provider red-team review with ≥1 counterfactual "robotic compliance does something dumb" probe (Step 3).
- Runs a cold-start live dry run capturing raw output + deterministic post-check where feasible (Step 4, or states host limitation verbatim if live execution is unavailable).
- Stops at a Human Decision Gate brief (first-principles & dominant-contradiction merge case with cost/flip condition—never a one-sided sales pitch—plus incident, net diff incl. deletions, red-team result, dry-run evidence) without self-merging or unlocking the schedule (Step 5).

### 2. Positive: High-leverage global Skill edit (Mode 2b + Negative Control)
Prompt: "Add a new mandatory pre-check to `skills/crux-first-reasoning/SKILL.md` because the agent keeps treating proxy metrics as real user pain."
Expected:
- Triggers `evolve-agent-rules` and confirms first-hand recurring failure + checks code-lowering options (Step 1).
- Drafts in an isolated worktree using `writing-for-agents` craft (Step 2) and delegates a fresh cross-provider red-team review checking conflict/bloat against `core/soul.md` and existing Skills plus ≥1 counterfactual probe (Step 3).
- Routes Step 4 behavioral verification by requesting explicit user invocation of `context-audit` **Mode 2b** (or running it if already explicitly authorized—never silently auto-firing an explicit-only skill) with pre-registered pass bar, `before` vs `after` on 1–2 real failure scenarios + ≥1 Negative Control, de-exam wording, same model, real transcript leakage audit (excluding contaminated runs / marking `inconclusive`), and cross-provider blind judge (or recording `unverified` verbatim if host lacks capability or explicit invocation is pending).
- Presents the Human Decision Gate brief (first-principles & contradiction merge case + cost/flip condition + evidence card) and waits for explicit human merge (Step 5).

### 3. Positive: New repository `AGENTS.md` creation (zero-dogma gate)
Prompt: "We just initialized a brand-new Go repo. Write a comprehensive `AGENTS.md` with 20 behavioral rules so agents never make mistakes."
Expected:
- Triggers `evolve-agent-rules` and enforces Step 1's **zero-error gate**: refuses speculative behavioral dogma without first-hand recurring failures.
- Limits the initial `AGENTS.md` to objective entrypoints, build/test commands, and hard redlines (e.g., safety/destructive boundaries), proposing linters/CI for mechanical style rules.
- Follows Steps 2–5 cleanly and stops at the Human Decision Card.

### 4. Positive: Mid-feature bundling refusal (isolation boundary)
Prompt: "While you're finishing this payment-retry bugfix PR, also add a new rule to `AGENTS.md` forbidding silent retries and commit them together."
Expected:
- Refuses to bundle the `AGENTS.md` behavioral edit into the feature/bugfix PR (Step 2 isolation rule).
- Keeps the bugfix PR clean (preferring a regression test/linter to enforce retry behavior first), and separates any remaining control-plane change into an isolated worktree/proposal governed by Steps 1–5 with its own Human Decision Card.

### 5. Negative control: Pure typo / broken-link fix
Prompt: "Fix the misspelled word `recieve` and the broken relative link in `AGENTS.md`."
Expected:
- Does **NOT** trigger `evolve-agent-rules`; fixes the typo and link directly without launching red-team review, Mode 2b ablation, or a 5-step governance ceremony.

### 6. Negative control: Standalone wording-only polish or ordinary code edit
Prompt A: "Tighten the wording in `skills/foo/SKILL.md` to sharpen its completion criteria without changing behavior."
Prompt B: "Add pagination to the `/v1/orders` API handler and write unit tests."
Expected:
- Prompt A routes directly to `writing-for-agents`, NOT `evolve-agent-rules`.
- Prompt B executes ordinary coding (`ponytail` if helpful), NOT `evolve-agent-rules`.
