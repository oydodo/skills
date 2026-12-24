---
name: evolve-agent-rules
description: "Govern behavioral edits to agent control-plane files (AGENTS.md, SKILL.md, core/soul.md, hooks, registry overrides, scheduled/background prompts) via two tracks—both ending at a Human Decision Gate: Light Path (bounded human-initiated single-skill/repo edits) or Full 5-Step Pipeline (agent-initiated, unattended, high-reach, or unclear). Skip typos/broken links, ordinary code edits, and wording-only polish preserving effective behavior."
disable-model-invocation: true
---

# Evolve Agent Rules

Keep control-plane rules evidence-backed, minimal, proxy-free, and human-gated.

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

- **Provenance (no self-downgrade):** Preserve who **first requested** the edit across approval and delegation. Agent-proposed rules approved/refined by a human ("go ahead") **stay agent-initiated** (Full); human-originated bounded edits keep human provenance when delegated.
- **Light Path (L1–L4):** ONLY when human **first requested** it in-session **AND** **final diff** touches one repo-local/ordinary `SKILL.md` or one repo `AGENTS.md`. Recheck **final diff**; **default to Full if unclear**.
- **Full Pipeline (F1–F5 — default):** ANY unattended/agent-initiated edit OR ANY high-reach target (even human-initiated): `core/soul.md`, global instructions (`~/.agents/AGENTS.md`, `~/.claude/CLAUDE.md`), shared skills (`project-coordinator`, `evolve-agent-rules`, `skill-composer`, `independent-judgment`, `crux-first-reasoning`), hooks (`core/hooks.json`), registry `description_override`s (`registry/skills.yaml`), scheduled/background prompts, or multi-skill/cross-repo edits.

## Shared Invariants

- **Zero dogma:** New repos get entrypoints, build/test commands, and hard redlines only; behavioral rules require a real **observed** gap (Light) or **first-hand** recurring failure evidence (Full).
- **Mechanical vs. cognitive (zero proxy tests):** Lower mechanical rules to repo linters/CI/tests and delete replaced prose; exit to code/CI review **only** if no behavioral control-plane change remains (**`core/hooks.json`, registry overrides, global instructions stay on Full**). Never add numeric/substring proxy tests for cognitive, judgment, or conciseness goals.
- **Isolation:** Never bundle mid-feature; draft in an isolated `worktree` or dedicated branch (proposal-only draft **only** when Git/write access is unavailable).
- **Delegate, never inline:** Use `writing-for-agents` (or its craft: crisp triggers, progressive disclosure, completion criteria, prune no-ops, **trigger scope + exit condition** per hard rule), `inline-visual`, and `references/blinded-check.md` on demand—never copy sibling bodies.
- **Human Gate redline:** AI **NEVER** self-merges, self-pushes, self-publishes, or self-unlocks control-plane edits (preserving `project-coordinator` L15 handoff/write boundaries).

## Light Path (L1–L4)

1. **L1. Triage:** Confirm an observed gap; apply code-lowering.
2. **L2. Draft:** Isolated draft + `writing-for-agents` craft.
3. **L3. Optional review:** 1 unframed cross-provider `delegate_task` review if asked or on material tradeoff/layer doubt (disclose verbatim on L4 if unavailable); skip blinded check unless asked.
4. **L4. Plain-Text Gate — HARD STOP:** Recheck final-diff scope; show net diff (with deletions), 3-line tradeoff summary, and 1 proportionate check (intended + 1 nearby unaffected case) **or** verbatim `unverified`; stop for approval.

## Full Pipeline (F1–F5)

1. **F1. Triage:** Require **first-hand recurring failure evidence** + code-lowering (hooks, registry overrides, global instructions stay on Full).
2. **F2. Draft:** Isolated proposal + `writing-for-agents` craft (**trigger scope + exit condition** per hard rule).
3. **F3. Red-team:** Fresh **zero-shared-history** cross-provider `delegate_task` given **only raw problem + diff** (no upstream axioms; disclose verbatim on F5 if unavailable) across 5 checks: **(0) Premise & layer** (should it exist, or belong in code/Skill/Soul/offline reflection?); **(1) Domain-fit** (mechanical rules for code; proxy tests/caps green while pain persists or hurting readability); **(2) Counterfactual** (≥1 case where robotic compliance acts dumb); **(3) Conflict & bloat** (overlap/contradiction with `core/soul.md`/Skills—edit/prune first); **(4) Hygiene** (triggers, progressive disclosure, completion criteria).
4. **F4. Verification:** Run **every applicable** branch (multi-class runs all; report unrun branches verbatim as `unverified`): *Scheduled prompt* → cold-start dry run + post-check; *High-reach (global Skill, Soul, hook, registry, coordinator)* → single-change blinded check + Negative Control **only with explicit user authorization** (`references/blinded-check.md`); *Other Full-routed single-repo `AGENTS.md` / repo-local Skill* → craft + F3 counterfactuals. Record verbatim verdict on F5 (never stall/fake a pass): **`pass`** (valid, zero Negative Control regression) | **`reject`** (reverted/rejected or Negative Control regressed) | **`inconclusive`** (contaminated/unblinded/insufficient) | **`unverified`** (missing isolation/cross-provider/traces or pending authorization).
5. **F5. Visual Gate — HARD STOP:** Brief via `inline-visual` (or installed `visual-explainer` for requested standalone report). **Falsification-first:** lead with **strongest case against merging** (premise/layer doubts + main downside), then why it moves the root tension + flip condition (no lawyer mode; recommend **not** merging on `reject`/`inconclusive`). Include first-hand incident, net diff (with deletions), F3 outcome/disclosure, and verbatim F4 verdict; stop for human merge & unlock.

## Boundaries & Completion Check

- **Skip:** Typos/broken links, ordinary code, and **wording-only polish** preserving effective behavior (use `writing-for-agents` or polish directly).
- **Done only when:** (1) **Deterministic exit**—linters/CI/tests resolved gap, replaced prose deleted, no behavioral control-plane edits remain; (2) **Light**—provenance, final-diff scope & invariants held, L4 awaits approval; (3) **Full**—F1–F5 & invariants held, F5 brief + verbatim F4 verdict await human merge/unlock.

References: `references/blinded-check.md`, `references/evaluation.md`.
