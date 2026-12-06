---
name: evolve-agent-rules
description: "Govern behavioral changes to agent control-plane files (AGENTS.md, SKILL.md, core/soul.md, or scheduled/background agent prompts) via a 5-step hard pipeline: zero-error triage, isolated drafting with writing-for-agents, cross-provider red-team review, risk-tiered behavioral verification, and a Human Decision Gate brief (first-principles & contradiction merge case + evidence card). Skip pure typo or broken-link fixes, ordinary product/code edits, and standalone wording-only polish where writing-for-agents alone suffices."
---

# Evolve Agent Rules

**Goal:** Keep agent control-plane instructions minimal, code-lowered where enforceable, empirically verified for blast radius, and strictly gated on explicit human approval.

## 5-Step Hard Pipeline

1. **Zero-error gate & hardening triage.** Require first-hand recurring failure evidence before adding behavioral rules—no speculative dogma (new repos get only objective entrypoints, build/test commands, and hard redlines). Prefer fixing structure, code, script, linter, schema, or test first; delete replaced prose in the same diff once enforced.
   - *Done when:* recurring failure cited (or new-repo minimal scope confirmed) and code-lowering options checked.
2. **Isolated proposal + `writing-for-agents` craft.** Never bundle control-plane edits mid-feature. Draft in an isolated `worktree`, dedicated proposal branch, or proposal-only draft when Git/write access is unavailable, and delegate prose craft to `writing-for-agents` (never inline its rules here). Every hard constraint must specify both its **trigger scope** and **exit condition**.
   - *Done when:* isolated diff or proposal-only draft exists and passes `writing-for-agents` craft review.
3. **Heterogeneous red-team review.** Dispatch a fresh cross-provider/model `delegate_task` with zero shared history (if unavailable on host, record the gap explicitly on the Decision Card) to check:
   1. **Code-lowering opportunity:** can any proposed prose become a deterministic check?
   2. **Counterfactual probe:** ≥1 concrete scenario where robotic compliance does something dumb.
   3. **Conflict & bloat:** overlap or contradiction against `core/soul.md` and existing Skills (edit or prune before adding).
   4. **Hygiene:** `writing-for-agents` trigger precision and completion criteria.
   - *Done when:* red-team findings are resolved or explicitly surfaced as open tradeoffs.
4. **Risk-tiered behavioral verification.** Match verification weight to blast radius (when required isolation, cross-provider judging, or real traces are unavailable, record the tier verbatim as **`unverified`** instead of stalling or faking a pass/reject):
   - **Scheduled / unattended prompt** → cold-start live dry run capturing raw output + deterministic post-check where feasible.
   - **High-leverage global Skill / `core/soul.md` / coordinator skill** → request explicit user invocation of `context-audit` **Mode 2b** (or run it when explicitly authorized in the current request; never silently auto-fire an explicit-only skill) for a lightweight single-change blinded check (pre-registered pass bar, 1–2 real failure scenarios + ≥1 Negative Control, de-exam wording, cross-provider blind judge, real transcript path audit).
   - **Single-repo `AGENTS.md` behavioral edit** → `writing-for-agents` craft + Step 3 heterogeneous counterfactual red-team.
   - *Done when:* tier-matched valid evidence shows a clean **pass** (zero Negative Control regression), the candidate is **rejected**/reverted on valid evidence, contaminated/insufficient runs without a clean rerun are recorded verbatim as **`inconclusive`**, or missing host capabilities / pending explicit `context-audit` invocation are recorded verbatim as **`unverified`**—and the outcome is carried onto the Decision Card.
5. **Human Decision Gate & Visual Crux Presentation (hard redline).** AI **NEVER** self-merges, self-publishes, or self-unlocks control-plane changes. Present one decision-ready brief—visually via `inline-visual` (Mermaid L0 or compact L1 HTML; or `visual-explainer` when requested) instead of a wall of text—with:
   - **Merge case (first principles & dominant contradiction):** argue why this change moves the underlying root tension rather than patching a symptom, why doing nothing, code-only, a lighter layer (Skill vs Soul), or offline reflection is insufficient, and state the main cost/downside and flip condition (make a falsifiable case to earn approval—never a one-sided sales pitch, and recommend **not** merging if evidence is `reject`/`inconclusive`),
   - **First-hand trigger incident** (concrete recurring failure addressed),
   - **Net diff** (including explicit deletions/pruning),
   - **Red-team result** (counterfactual probe outcome and resolutions),
   - **Dry-run / blind evidence** (`pass`, `reject`, `inconclusive`, or `unverified` tier).
   Stop and wait for explicit human merge and unlock.

## Boundaries & Completion Check

- **Delegate, never inline:** Use `writing-for-agents` for instruction craft, `context-audit` for Mode 2b blinded verification, and `inline-visual` for Step 5 visual presentation; never copy sibling bodies into this skill.
- **Skip:** Pure typo/broken-link fixes, ordinary code/product edits, and standalone wording-only doc polish (`writing-for-agents` directly).
- **Complete only when:** All 5 steps ran in order, the proposal stayed isolated from feature work, tier-matched verification finished as `pass`, `reject`, `inconclusive`, or `unverified` and is stated verbatim alongside a falsifiable first-principles & contradiction merge case on the Human Decision Gate brief, and the brief awaits explicit human decision (AI never self-merges or self-unlocks).

For evaluation cases, see `references/evaluation.md`.
