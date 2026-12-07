---
name: evolve-agent-rules
description: "Govern behavioral changes to agent control-plane files (AGENTS.md, SKILL.md, core/soul.md, or scheduled/background agent prompts) via two tracks: an Interactive Light Path for human-initiated in-session edits to a single ordinary Skill or single-repo AGENTS.md, and a Full 5-Step Hard Pipeline for unattended/agent-initiated proposals or any high-blast-radius target (core/soul.md, shared coordinator/governance skills, scheduled prompts, or multi-skill/cross-repo changes). Skip pure typo or broken-link fixes, ordinary product/code edits, and standalone wording-only polish where writing-for-agents alone suffices."
---

# Evolve Agent Rules

**Goal:** Keep agent control-plane instructions evidence-backed, minimally scoped, free of proxy tests, verified in proportion to blast radius, and strictly gated on explicit human approval.

## Pipeline Topology

```mermaid
flowchart TD
    S0["Behavioral change to AGENTS / SKILL / core/soul.md / scheduled prompt"] --> R{"Initiator & blast radius?"}

    R -->|"Human-initiated in-session + single ordinary SKILL.md or single-repo AGENTS.md"| L1["L1. Domain Triage (lower mechanical rules to code; zero proxy tests)"]
    L1 --> L2["L2. Isolated Draft + writing-for-agents"]
    L2 --> L3["L3. Optional 1 Fast Cross-Provider Review (if requested or non-trivial tradeoffs; skip Mode 2b unless asked)"]
    L3 --> L4["L4. Plain-Text Net Diff + 3-Line Tradeoff/Risk Summary → Human Approval — HARD STOP"]

    R -->|"Unattended / agent-initiated OR high-blast-radius (core/soul.md, coordinator/governance skill, scheduled prompt, multi-skill/cross-repo)"| F1["F1. Zero-Error Gate & Domain Triage"]
    F1 -->|Mechanical constraint| CODE["Lower to code / linter / CI + delete replaced prose"]
    F1 -->|Cognitive or behavioral rule| F2["F2. Isolated Proposal + writing-for-agents"]
    CODE --> F2
    F2 --> F3["F3. Unframed Cross-Provider Red-Team (Premise Attack First)"]
    F3 --> F4["F4. Risk-Tiered Behavioral Verification"]
    F4 -->|Scheduled prompt| T1["Cold-start dry run + post-check"]
    F4 -->|Global Skill / Soul / Coordinator| T2["Explicit context-audit Mode 2b + Negative Control"]
    F4 -->|Single-repo AGENTS.md| T3["writing-for-agents + F3 counterfactuals"]
    T1 & T2 & T3 -->|pass / reject / inconclusive / unverified| F5["F5. Human Decision Gate (Falsification-First Visual Brief) — HARD STOP"]
```

## Track Routing & Shared Invariants (Both Paths)

- **Track selection & no self-downgrade (hard boundary):**
  - Use the **Interactive Light Path** only when **both** hold: (a) the human explicitly initiates and co-designs the change in-session, **and** (b) scope is bounded to a single ordinary `SKILL.md` or a single-repo `AGENTS.md`.
  - Use the **Full 5-Step Hard Pipeline** whenever **either** holds: (a) the proposal is unattended, background, or agent-initiated—an agent may **never** downgrade its own proposal into the Light Path—**or** (b) the target is high-blast-radius even when human-initiated: `core/soul.md`, shared coordinator/governance skills (such as `project-coordinator` or `evolve-agent-rules`), scheduled/background prompts, or multi-skill/cross-repo governance changes.
- **Mechanical vs. cognitive boundary (zero proxy tests):** Lower **only genuinely mechanical/deterministic** constraints (paths, schemas, packaging/registry parity, linters, CI guards) into code or tests, and delete replaced prose in the same diff. **Never** invent numeric or substring proxy tests (such as line-count caps or prose locks) for cognitive, judgment, or conciseness goals.
- **Isolation:** Never bundle control-plane edits mid-feature. Draft in an isolated `worktree`, dedicated proposal branch, or proposal-only draft when Git/write access is unavailable.
- **Delegate, never inline:** Use `writing-for-agents` for instruction craft (every hard constraint specifies both **trigger scope** and **exit condition**), `context-audit` for explicit-only Mode 2b verification, and `inline-visual` for Full Pipeline Gate visuals; never copy sibling bodies into this skill.
- **Human approval redline:** AI **NEVER** self-merges, self-pushes, self-publishes, or self-unlocks control-plane changes.

## Interactive Light Path (L1–L4)

1. **L1. Domain triage:** Confirm the edit serves a real observed gap (no speculative dogma; new repos start with objective entrypoints, build/test commands, and hard redlines) and apply the mechanical-vs-cognitive lowering boundary above.
2. **L2. Isolated draft + `writing-for-agents`:** Draft on an isolated worktree/branch and apply `writing-for-agents` craft (crisp trigger scope + exit condition).
3. **L3. Optional 1 fast cross-provider review:** Dispatch a single unframed cross-provider `delegate_task` review only when the human requests it or non-trivial tradeoffs/edge cases exist; skip `context-audit` Mode 2b unless the human explicitly asks.
4. **L4. Plain-text approval gate — HARD STOP:** Present the compact net diff (including deletions) plus a 3-line plain-text tradeoff/risk summary (no heavy visual Gate card), then stop and wait for explicit human approval before merge.

## Full 5-Step Hard Pipeline (F1–F5)

1. **F1. Zero-error gate & domain-bounded triage:** Require first-hand recurring failure evidence before adding behavioral rules—no speculative dogma (new repos get only objective entrypoints, build/test commands, and hard redlines). Apply the mechanical-vs-cognitive lowering boundary above; verify cognitive/behavioral rules via F3–F5.
2. **F2. Isolated proposal + `writing-for-agents` craft:** Draft in an isolated `worktree`, dedicated proposal branch, or proposal-only draft, delegating instruction craft to `writing-for-agents` with explicit **trigger scope** and **exit condition** on every hard constraint.
3. **F3. Heterogeneous red-team review:** Dispatch a fresh cross-provider/model `delegate_task` with zero shared history—passing **only the raw problem and diff** (never framing upstream specs or target numbers as unquestioned acceptance axioms; if unavailable on host, record the gap verbatim on the Gate brief)—to check:
   0. **Premise & layer attack:** should this change exist at all, or belong in another layer (code, Skill, Soul, or offline reflection) instead of the chosen one?
   1. **Domain-fit check:** any mechanical rule that belongs in code, AND any proposed test/cap/metric that is actually a proxy (could go all-green while the real pain persists or harm readability);
   2. **Counterfactual probe:** ≥1 concrete scenario where robotic compliance does something dumb;
   3. **Conflict & bloat:** overlap or contradiction against `core/soul.md` and existing Skills (edit or prune before adding);
   4. **Hygiene:** `writing-for-agents` trigger precision and completion criteria.
4. **F4. Risk-tiered behavioral verification:** Match verification to the Full Pipeline branches in the topology above. For Mode 2b, request explicit user invocation (or run only when explicitly authorized in the current request—never silently auto-fire `context-audit`), using a pre-registered pass bar, 1–2 real failure scenarios + ≥1 Negative Control, de-exam wording, cross-provider blind judge, and real transcript path audit.
   - **Honest verdict:** Record the outcome verbatim on the Gate brief as **`pass`** (valid evidence, zero Negative Control regression), **`reject`** (reverted/rejected on valid evidence), **`inconclusive`** (contaminated/insufficient runs without a clean rerun), or **`unverified`** (missing host isolation/cross-provider/traces or pending explicit `context-audit` invocation)—never stall or fake a pass.
5. **F5. Human Decision Gate & Visual Crux Presentation — HARD STOP:** Delegate visual formatting to `inline-visual` (Mermaid L0 or compact L1 HTML; or `visual-explainer` when requested) instead of dumping a text wall, and include:
   - **Falsification-first merge case (first principles & dominant contradiction):** open with the **strongest case against merging** (including doubts about the upstream premise, layer choice—Skill vs. Soul vs. code vs. offline reflection—and main cost/downside), then argue why the change moves the underlying root tension and survives those objections, plus the flip condition (never slip into lawyer mode; explicitly recommend **not** merging on `reject`/`inconclusive`);
   - **Evidence anchors:** first-hand trigger incident, net diff (including deletions/pruning), red-team probe outcome, and verbatim F4 verdict (`pass` / `reject` / `inconclusive` / `unverified`).
   - Stop and wait for explicit human merge and unlock.

## Boundaries & Completion Check

- **Skip:** Pure typo/broken-link fixes, ordinary code/product edits, and standalone wording-only doc polish (`writing-for-agents` directly).
- **Complete only when:**
  - **Interactive Light Path:** Eligibility verified (human-initiated in-session + single ordinary `SKILL.md` or single-repo `AGENTS.md`, zero self-downgrade), shared invariants held (isolated diff, zero proxy tests, `writing-for-agents` craft), compact plain-text net diff + 3-line tradeoff/risk summary presented, and the change awaits explicit human approval.
  - **Full 5-Step Hard Pipeline:** All 5 steps (F1–F5) ran in order, shared invariants held, F4's verbatim verdict (`pass`/`reject`/`inconclusive`/`unverified`) and falsification-first visual crux brief are presented at the Human Decision Gate, and the change awaits explicit human merge and unlock.

For evaluation cases, see `references/evaluation.md`.
