---
name: evolve-agent-rules
description: "Govern behavioral changes to agent control-plane files (AGENTS.md, SKILL.md, core/soul.md, hooks, registry overrides, or scheduled/background prompts) via two tracks: an Interactive Light Path for human-originated, bounded single-skill/single-repo edits, and a Full 5-Step Hard Pipeline for agent-originated, unattended, high-reach, or unclear changes—both ending at a Human Decision Gate. Skip pure typo/broken-link fixes, ordinary code edits, and wording-only polish that preserves effective behavior (delegate to an installed writing-for-agents skill if available, or polish directly)."
---

# Evolve Agent Rules

**Goal:** Keep agent control-plane instructions evidence-backed, minimally scoped, free of proxy tests, verified in proportion to effective reach, and strictly gated on explicit human approval.

## Pipeline Topology

```mermaid
flowchart TD
    S0["Behavioral change to agent control plane"] --> R{"Provenance & effective reach?"}

    R -->|"Human-first + bounded single-skill / single-repo"| L1["L1. Domain Triage (code-lowering; zero proxy tests)"]
    L1 -->|"Repo linter/CI/test resolves gap (no control-plane change)"| DONE["Exit: deterministic code/CI review"]
    L1 -->|"Behavioral control-plane change remains"| L2["L2. Isolated Draft + instruction craft"]
    L2 --> L3["L3. Optional 1 Fast Cross-Provider Review"]
    L3 --> L4["L4. Compact Human Decision Gate (Plain-Text) — HARD STOP"]

    R -->|"Unattended, agent-originated, high-reach, or unclear (default)"| F1["F1. Zero-Error Gate & Domain Triage"]
    F1 -->|"Mechanical constraint (repo linter/CI/test)"| CODE["Lower to repo linter / CI / test + delete replaced prose"]
    CODE -->|"No behavioral control-plane change remains"| DONE
    CODE -->|"Behavioral control-plane change remains (incl. hooks/registry)"| F2["F2. Isolated Proposal + instruction craft"]
    F1 -->|"Cognitive or behavioral rule"| F2
    F2 --> F3["F3. Unframed Cross-Provider Red-Team (Premise Attack First)"]
    F3 --> F4["F4. Risk-Tiered Behavioral Verification"]
    F4 -->|"Scheduled prompt"| T1["Cold-start dry run + post-check"]
    F4 -->|"High-reach / global Skill, Soul, hook, registry, or coordinator"| T2["Authorized single-change blinded check + Negative Control"]
    F4 -->|"Other Full-routed single-repo AGENTS.md or repo-local Skill"| T3["Instruction craft + F3 counterfactuals"]
    T1 & T2 & T3 -->|"pass / reject / inconclusive / unverified"| F5["F5. Human Decision Gate (Falsification-First Visual Brief) — HARD STOP"]
```

## Eligibility & Provenance

- **Provenance (no self-downgrade):** Record who **first requested** the behavioral change and preserve that provenance across approval and delegation. If an agent first proposed the rule and the human replied "go ahead" or helped refine it, it **remains agent-initiated** (MUST take Full); a human-originated bounded edit keeps human provenance when delegated to a Worker.
- **Interactive Light Path (L1–L4):** Eligible ONLY when the human **first requested** the change in the current session **AND** the **final diff** touches only a single repo-local or single ordinary Skill (`SKILL.md`) or a single-repo `AGENTS.md` with bounded single-skill/single-repo reach. Recheck against the **final diff** before completing; **default to Full whenever Light eligibility is unclear**.
- **Full 5-Step Hard Pipeline (F1–F5 — default):** Required for ANY unattended/background/agent-initiated proposal, OR ANY high-reach target (even when human-initiated): `core/soul.md`, global user instruction files (`~/.agents/AGENTS.md`, `~/.claude/CLAUDE.md`), shared coordinator/governance/routing/judgment skills (`project-coordinator`, `evolve-agent-rules`, `skill-composer`, `independent-judgment`, `crux-first-reasoning`), behavior-changing hooks (`core/hooks.json`), registry `description_override`s (`registry/skills.yaml`), scheduled/background prompts, or multi-skill/cross-repo changes.

## Shared Invariants (Both Tracks)

- **Zero speculative dogma:** New repos get only objective entrypoints, build/test commands, and hard redlines; behavioral rules require a real observed gap (Light) or first-hand recurring failure evidence (Full).
- **Mechanical vs. cognitive boundary (zero proxy tests):** Lower **only genuinely mechanical/deterministic** constraints (paths, schemas, packaging/registry parity, ordinary repo linters, CI guards, or build/test assertions) into repo code or tests and delete replaced prose in the same diff; exit cleanly to normal code/CI review **only** when ordinary repo linters, CI guards, or build/test assertions resolve the gap and no behavioral control-plane change remains. **Behavior-changing control-plane hooks (e.g., `core/hooks.json`), registry overrides, or global instruction changes stay on Full even when replacing advisory prose.** **Never** invent numeric or substring proxy tests (e.g., line-count caps or prose locks) for cognitive, judgment, or conciseness goals.
- **Isolation:** Never bundle control-plane edits mid-feature. Draft in an isolated `worktree`, dedicated proposal branch, or proposal-only draft when Git/write access is unavailable.
- **Delegate, never inline:** For instruction craft (crisp triggers, progressive disclosure, completion criteria, pruning no-op rules, with every hard constraint specifying both **trigger scope** and **exit condition**), delegate to `writing-for-agents` if installed locally or apply those craft principles directly; delegate Full Gate visuals to `inline-visual`; load `references/blinded-check.md` on demand for authorized single-change blinded checks. Never copy sibling bodies here.
- **Human Decision Gate redline:** AI **NEVER** self-merges, self-pushes, self-publishes, or self-unlocks control-plane changes. Both tracks end at the same **Human Decision Gate** (preserving `project-coordinator` L15 handoff & write boundaries): **L4** is its compact plain-text form; **F5** is its falsification-first visual form.

## Interactive Light Path (L1–L4)

1. **L1. Domain triage:** Confirm a real observed gap and apply the mechanical-vs-cognitive boundary (exit cleanly only when ordinary repo linters, CI guards, or build/test assertions resolve it with no behavioral control-plane change remaining).
2. **L2. Isolated draft + instruction craft:** Draft in isolation, delegating instruction craft to `writing-for-agents` if installed locally or applying its core craft principles directly.
3. **L3. Optional 1 fast cross-provider review:** Run 1 fast unframed cross-provider `delegate_task` review when the user asks **or** when a material tradeoff/layer doubt exists; if a cross-provider reviewer is unavailable on the host when required, proceed to L4 and disclose the missing review verbatim. Skip otherwise (and skip the single-change blinded check unless explicitly asked).
4. **L4. Compact Human Decision Gate (plain-text) — HARD STOP:** Recheck final-diff eligibility, present the compact net diff (including deletions) plus a 3-line plain-text tradeoff/risk summary containing **either** 1 proportionate behavior check (intended behavior + 1 nearby case that should stay unaffected) **or** explicit `unverified` disclosure of missing behavior verification, then stop for explicit human approval.

## Full 5-Step Hard Pipeline (F1–F5)

1. **F1. Zero-error gate & domain triage:** Require first-hand recurring failure evidence and apply the mechanical-vs-cognitive boundary (exit cleanly only when ordinary repo linters, CI guards, or build/test assertions resolve the gap with no behavioral control-plane change remaining—behavior-changing hooks, registry overrides, and global instruction changes stay on Full); verify remaining behavioral changes via F3–F5.
2. **F2. Isolated proposal + instruction craft:** Draft in isolation, delegating instruction craft to `writing-for-agents` if installed locally or applying its core craft principles directly.
3. **F3. Heterogeneous red-team review:** Dispatch a fresh cross-provider/model `delegate_task` with zero shared history—passing **only the raw problem and diff** (never framing upstream specs or target numbers as unquestioned axioms; if unavailable on host, record the gap verbatim on the Gate brief)—to check:
   0. **Premise & layer attack:** should this change exist at all, or belong in another layer (code, Skill, Soul, or offline reflection)?
   1. **Domain-fit check:** any mechanical rule belonging in code, AND any proposed test/cap/metric that is actually a proxy (goes all-green while real pain persists or harms readability);
   2. **Counterfactual probe:** ≥1 concrete scenario where robotic compliance does something dumb;
   3. **Conflict & bloat:** overlap or contradiction against `core/soul.md` and existing Skills (edit or prune before adding);
   4. **Hygiene:** instruction-writing trigger precision, progressive disclosure, and completion criteria (matching `writing-for-agents` craft).
4. **F4. Risk-tiered behavioral verification:** Match every applicable Full Pipeline topology branch—including any Full-routed single-repo `AGENTS.md` or repo-local Skill (whether agent-initiated or defaulted to Full on unknown provenance) via instruction craft (`writing-for-agents` if installed, or direct hygiene check) + F3 counterfactuals. When a change spans multiple F4 classes (e.g., a scheduled prompt plus a high-reach control-plane target), run **every applicable F4 verification branch** (e.g., cold-start dry run for the scheduled prompt AND the single-change blinded check + Negative Control for the high-reach target); report any unrun or missing evidence verbatim as **`unverified`** on F5. For the high-reach blinded check, run only when explicitly authorized by the user and follow `references/blinded-check.md` (isolated disposable clones, 1–2 real failure scenarios + ≥1 Negative Control, de-exam wording, real transcript/leakage audit, cross-provider blind judge).
   - **Honest verdict:** Record verbatim on the Gate brief: **`pass`** (valid evidence, zero Negative Control regression), **`reject`** (reverted/rejected on valid evidence), **`inconclusive`** (contaminated/insufficient runs without a clean rerun), or **`unverified`** (missing host isolation/cross-provider/traces or pending explicit user authorization for the blinded check)—never stall or fake a pass.
5. **F5. Human Decision Gate & Visual Crux Brief — HARD STOP:** Delegate visual formatting to `inline-visual` (Mermaid L0 or compact L1 HTML; or an installed `visual-explainer` skill when a standalone full-page report is explicitly requested) instead of a text wall, including:
   - **Falsification-first merge case:** open with the **strongest case against merging** (doubts about upstream premise, layer choice—Skill vs. Soul vs. code vs. offline reflection—and main cost/downside), then argue why the change moves the root tension and survives those objections, plus the flip condition (never slip into lawyer mode; explicitly recommend **not** merging on `reject`/`inconclusive`);
   - **Evidence anchors:** first-hand trigger incident, net diff (including deletions/pruning), red-team probe outcome, and verbatim F4 verdict (`pass` / `reject` / `inconclusive` / `unverified`). Stop and wait for explicit human merge and unlock.

## Boundaries & Completion Check

- **Skip:** Pure typo/broken-link fixes, ordinary code/product edits, and standalone **wording-only polish** preserving effective behavior (triggers, constraints, and completion criteria unchanged—route to an installed `writing-for-agents` skill if available, or polish directly).
- **Complete only when:**
  - **Deterministic exit:** Ordinary repo linters, CI guards, or build/test assertions resolved the gap, replaced prose was deleted, and no behavioral control-plane change (including hooks, registry overrides, or global instructions) remains.
  - **Interactive Light Path:** Provenance and final-diff scope verified against `Eligibility & Provenance`, shared invariants held, and L4's compact plain-text Human Decision Gate (net diff + 3-line summary with 1 proportionate behavior check or explicit `unverified` disclosure) awaits explicit human approval.
  - **Full 5-Step Hard Pipeline:** F1–F5 ran in order, shared invariants held, and F5's visual crux brief (with F4's verbatim verdict) awaits explicit human merge and unlock.

For evaluation cases, see `references/evaluation.md`; for the high-reach single-change blinded check protocol, see `references/blinded-check.md`.
