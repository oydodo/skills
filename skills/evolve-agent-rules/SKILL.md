---
name: evolve-agent-rules
description: "Govern behavioral edits to agent control-plane files (AGENTS.md, SKILL.md, core/soul.md, hooks, registry overrides, scheduled/background prompts) via two tracks—both ending at a Human Decision Gate: Light Path (bounded human-initiated single-skill/repo edits) or Full 5-Step Pipeline (agent-initiated, unattended, high-reach, or unclear). Skip typos/broken links, ordinary code edits, and wording-only polish preserving effective behavior."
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

- **Provenance (no self-downgrade):** Keep who **first requested** the edit across approval and delegation. Agent-proposed rules approved/refined by a human ("go ahead") **stay agent-initiated** (Full); human-originated bounded edits keep human provenance when delegated.
- **Light Path (L1–L4):** ONLY when the human **first requested** it in-session **AND** the **final diff** touches one repo-local/ordinary `SKILL.md` or one repo `AGENTS.md`. Recheck **final diff**; **default to Full if unclear**.
- **Full Pipeline (F1–F5 — default):** ANY unattended/agent-initiated edit OR ANY high-reach target (even human-initiated): `core/soul.md`, global instructions (`~/.agents/AGENTS.md`, `~/.claude/CLAUDE.md`), shared skills (`project-coordinator`, `evolve-agent-rules`, `skill-composer`, `independent-judgment`, `crux-first-reasoning`), hooks (`core/hooks.json`), registry `description_override`s (`registry/skills.yaml`), scheduled/background prompts, or multi-skill/cross-repo edits.

## Shared Invariants

- **Zero dogma:** New repos get entrypoints, build/test commands, and hard redlines only; behavioral rules need a real observed gap (Light) or first-hand recurring failure evidence (Full).
- **Mechanical vs. cognitive (zero proxy tests):** Lower genuinely mechanical rules to repo linters/CI/tests and delete replaced prose; exit to code/CI review **only** if no behavioral control-plane change remains (**`core/hooks.json`, registry overrides, global instructions stay on Full**). Never add numeric/substring proxy tests for cognitive, judgment, or conciseness goals.
- **Isolation:** Never bundle mid-feature; draft in an isolated `worktree` or dedicated branch, or a proposal-only draft when Git/write access is unavailable.
- **Delegate, never inline:** Use `writing-for-agents` (or its principles: crisp triggers, progressive disclosure, completion criteria, prune no-ops, **trigger scope + exit condition** per hard rule), `inline-visual` (Full visuals), and `references/blinded-check.md` on demand. Never copy sibling bodies.
- **Human Gate redline:** AI **NEVER** self-merges, self-pushes, self-publishes, or self-unlocks control-plane edits (preserving `project-coordinator` L15 handoff/write boundaries).

## Interactive Light Path (L1–L4)

1. **L1. Triage:** Confirm a real observed gap; apply mechanical-vs-cognitive lowering.
2. **L2. Draft:** Isolated draft with `writing-for-agents` craft.
3. **L3. Optional 1 fast cross-provider review:** Run 1 unframed cross-provider `delegate_task` review if asked or on material tradeoff/layer doubt (disclose verbatim on L4 if unavailable); skip blinded check unless asked.
4. **L4. Plain-Text Gate — HARD STOP:** Recheck final-diff scope; show net diff (with deletions), 3-line risk/tradeoff summary, and 1 proportionate check (intended + 1 nearby unaffected case) **or** verbatim `unverified`; stop for approval.

## Full 5-Step Hard Pipeline (F1–F5)

**Mandatory load:** Before running any Full-routed edit, **read `references/full-pipeline.md`** for detailed F3 5-dimension checks and F4 branch mechanics. Never skip these 5 hard gates:

1. **F1:** Require **first-hand recurring failure evidence** + mechanical-vs-cognitive lowering (hooks, registry overrides, and global instructions stay on Full).
2. **F2:** Isolated proposal + `writing-for-agents` craft (explicit trigger scope + exit condition per hard rule).
3. **F3:** Fresh zero-shared-history cross-provider red-team (`delegate_task`) passing **only raw problem + diff**—premise & layer attack first (disclose verbatim on F5 if unavailable on host).
4. **F4:** Run **every applicable** verification branch and record verbatim **`pass` / `reject` / `inconclusive` / `unverified`** (never fake a pass; high-reach blinded check + Negative Control runs **only when explicitly authorized by the user** per `references/blinded-check.md`).
5. **F5:** Falsification-first visual brief via `inline-visual` (**strongest case against merging first**, no lawyer mode, explicitly recommend **not** merging on `reject`/`inconclusive`, evidence anchors + verbatim F4 verdict) — **HARD STOP** for human merge & unlock.

## Boundaries & Completion Check

- **Skip:** Typos/broken links, ordinary code, and **wording-only polish** (triggers, constraints, completion criteria unchanged—use `writing-for-agents` or polish directly).
- **Done only when:** (1) **Deterministic exit**—repo linters/CI/tests resolved gap, replaced prose deleted, zero behavioral edits remain; (2) **Light**—scope & invariants held, L4 Gate awaits approval; or (3) **Full**—F1–F5 (`references/full-pipeline.md`) & invariants held, F5 visual brief + verbatim F4 verdict await human merge/unlock.

References: `references/full-pipeline.md`, `references/blinded-check.md`, `references/evaluation.md`.
