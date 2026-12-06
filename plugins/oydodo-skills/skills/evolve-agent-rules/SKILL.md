---
name: evolve-agent-rules
description: "Govern behavioral changes to agent control-plane files (AGENTS.md, SKILL.md, core/soul.md, or scheduled/background agent prompts) via a 5-step hard pipeline: zero-error & domain-bounded code-lowering triage, isolated drafting with writing-for-agents, cross-provider red-team review, risk-tiered behavioral verification, and a Human Decision Gate visual crux brief. Skip pure typo or broken-link fixes, ordinary product/code edits, and standalone wording-only polish where writing-for-agents alone suffices."
---

# Evolve Agent Rules

**Goal:** Keep agent control-plane instructions evidence-backed, minimally scoped, free of proxy tests, empirically verified for blast radius, and strictly gated on explicit human approval.

## Pipeline Topology

```mermaid
flowchart TD
    S0["Behavioral change to AGENTS / SKILL / core/soul.md / scheduled prompt"] --> S1["1. Zero-Error Gate & Domain Triage"]
    S1 -->|Mechanical constraint| CODE["Lower to code / linter / CI + delete replaced prose"]
    S1 -->|Cognitive or behavioral rule| S2["2. Isolated Proposal + writing-for-agents"]
    CODE --> S2
    S2 --> S3["3. Unframed Cross-Provider Red-Team (Premise Attack First)"]
    S3 --> S4["4. Risk-Tiered Behavioral Verification"]
    S4 -->|Scheduled prompt| T1["Cold-start dry run + post-check"]
    S4 -->|Global Skill / Soul / Coordinator| T2["Explicit context-audit Mode 2b + Negative Control"]
    S4 -->|Single-repo AGENTS.md| T3["writing-for-agents + Step 3 counterfactuals"]
    T1 & T2 & T3 -->|pass / reject / inconclusive / unverified| S5["5. Human Decision Gate (Falsification-First Visual Brief) — HARD STOP"]
```

## Stage Rules & Exit Criteria

1. **Zero-error gate & domain-bounded triage.**
   - Require first-hand recurring failure evidence before adding behavioral rules—no speculative dogma (new repos get only objective entrypoints, build/test commands, and hard redlines).
   - **Mechanical vs. cognitive boundary:** Lower **only genuinely mechanical/deterministic** constraints (paths, schemas, packaging/registry parity, linters, CI guards) into code or tests, and delete replaced prose in the same diff. **Never** invent numeric or substring proxy tests (such as line-count caps or prose locks) for cognitive, judgment, or conciseness goals—verify those via Steps 3–5.
2. **Isolated proposal + `writing-for-agents` craft.**
   - Never bundle control-plane edits mid-feature. Draft in an isolated `worktree`, dedicated proposal branch, or proposal-only draft when Git/write access is unavailable.
   - Delegate instruction craft to `writing-for-agents` (never inline its rules). Every hard constraint must specify both its **trigger scope** and **exit condition**.
3. **Heterogeneous red-team review.**
   - Dispatch a fresh cross-provider/model `delegate_task` with zero shared history—passing **only the raw problem and diff** (never framing upstream specs or target numbers as unquestioned acceptance axioms; if unavailable on host, record the gap verbatim on the Gate brief)—to check:
     0. **Premise & layer attack:** should this change exist at all, or belong in another layer (code, Skill, Soul, or offline reflection) instead of the chosen one?
     1. **Domain-fit check:** any mechanical rule that belongs in code, AND any proposed test/cap/metric that is actually a proxy (could go all-green while the real pain persists or harm readability);
     2. **Counterfactual probe:** ≥1 concrete scenario where robotic compliance does something dumb;
     3. **Conflict & bloat:** overlap or contradiction against `core/soul.md` and existing Skills (edit or prune before adding);
     4. **Hygiene:** `writing-for-agents` trigger precision and completion criteria.
4. **Risk-tiered behavioral verification.**
   - Match verification to the branches in the topology above. For Mode 2b, request explicit user invocation (or run only when explicitly authorized in the current request—never silently auto-fire `context-audit`), using a pre-registered pass bar, 1–2 real failure scenarios + ≥1 Negative Control, de-exam wording, cross-provider blind judge, and real transcript path audit.
   - **Honest verdict:** Record the outcome verbatim on the Gate brief as **`pass`** (valid evidence, zero Negative Control regression), **`reject`** (reverted/rejected on valid evidence), **`inconclusive`** (contaminated/insufficient runs without a clean rerun), or **`unverified`** (missing host isolation/cross-provider/traces or pending explicit `context-audit` invocation)—never stall or fake a pass.
5. **Human Decision Gate & Visual Crux Presentation (hard redline).**
   - AI **NEVER** self-merges, self-publishes, or self-unlocks control-plane changes.
   - Delegate visual formatting to `inline-visual` (Mermaid L0 or compact L1 HTML; or `visual-explainer` when requested) instead of dumping a text wall, and include:
     - **Falsification-first merge case (first principles & dominant contradiction):** open with the **strongest case against merging** (including doubts about the upstream premise, layer choice—Skill vs. Soul vs. code vs. offline reflection—and main cost/downside), then argue why the change moves the underlying root tension and survives those objections, plus the flip condition (never slip into lawyer mode; explicitly recommend **not** merging on `reject`/`inconclusive`);
     - **Evidence anchors:** first-hand trigger incident, net diff (including deletions/pruning), red-team probe outcome, and verbatim Step 4 verdict (`pass` / `reject` / `inconclusive` / `unverified`).
   - Stop and wait for explicit human merge and unlock.

## Boundaries & Completion Check

- **Delegate, never inline:** Use `writing-for-agents` for instruction craft, `context-audit` for Mode 2b blinded verification, and `inline-visual` for Step 5 visual presentation; never copy sibling bodies into this skill.
- **Skip:** Pure typo/broken-link fixes, ordinary code/product edits, and standalone wording-only doc polish (`writing-for-agents` directly).
- **Complete only when:** All 5 steps ran in order, the proposal stayed isolated from feature work, no cognitive goal was turned into a numeric/substring proxy test, Step 4's verbatim verdict (`pass`/`reject`/`inconclusive`/`unverified`) and falsifiable visual crux case are presented at the Human Decision Gate, and the change awaits explicit human decision.

For evaluation cases, see `references/evaluation.md`.
