---
name: skill-composer
description: "Explicit manual invocation ONLY: compose 2+ skill stages when a request genuinely spans distinct capability gaps (e.g., clarify -> research -> judge -> implement -> present, or crossing into evolve-agent-rules), or when asked how to combine or sequence skills in this suite. Do NOT auto-trigger; skip clear small tasks, routine single-step coding/writing/lookups, single-skill tasks, standalone control-plane edits (use evolve-agent-rules), and pure multi-turn fog exploration (use scout)."
disable-model-invocation: true
---

# Skill Composer

**Goal:** Upon explicit user invocation, assemble the smallest sequence of existing skills needed to close a multi-stage gap—one stage at a time with explicit handoffs—and exit composition the moment one atomic skill can finish the job.

## Orthogonal Suite Map (`registry/skills.yaml`: 18 Maintained = 13 Auto + 5 Manual + Optional External Handoffs)

- **`invocation: auto` (13 maintained · alongside `core/soul.md`):**
  - *`cognition` (5):*
    - Unchecked premise / dubious directive → `independent-judgment` → evidence-backed pushback or scoped go-ahead.
    - Dominant constraint / root-cause tradeoff → `crux-first-reasoning` → crux verdict + flip conditions (routes on demand to `project-goals` / `design-principles` / `empirical-research`).
    - Recurring project tradeoff / conflicting options → `design-principles` → 1–3 cited project principles + concrete choice changed.
    - Unclear acceptance / possible intent drift / missing guardrail → `project-goals` → original user intent vs. acceptance criteria + non-regression guardrail + verified outcome.
    - Missing critical user intent → `interview-me` → confirmed intent statement (ends turn).
  - *`investigation` (3):*
    - Multi-turn ambiguous fog → `scout` → anchored path or settled `docs/notes/` verdict.
    - External facts / tool evaluation → `research` → cited both-sides Markdown note.
    - Unverified proposal/claim or costly change → `empirical-research` → cheapest falsification evidence + single-word verdict (`Adopt`/`Adapt`/`Reject`/`Ask`) + persisted note.
  - *`engineering` (1):*
    - Non-trivial code/architecture/type/boundary/migration/idempotency craft → `engineering-principles` → 1–3 governing software heuristics applied cleanly.
  - *`writing` (2):*
    - "What X is" definition / README lead → `crux-first-writing` → essence-first core prose (runs before style skills).
    - Sharp English/Chinese essay or critique → `direct-prose` → stance-clear plain prose.
  - *`presentation` (1):*
    - Human-facing inline architecture/comparison → `inline-visual` → Mermaid (L0) or compact HTML (L1) + key call.
  - *`agent-ops` (1):*
    - Subagent dispatch / parallel research / model-tier choice → `subagent-delegation` → direct handling vs. parallel fast-model subagent dispatch + citation spot-checks (preserving role/authorization boundaries).
- **`invocation: manual` (5 maintained · explicit-only):**
  - *`engineering` (2):*
    - `codegraph` *(manual)* — cross-file call graph / blast radius → structural impact map (when local tool/index exists; nonblocking fallback).
    - `external-tools` *(manual)* — optional uninstalled-by-default heavy external software catalog (e.g., `craft-anything`) → read-only availability check + user-consented CLI/app guidance.
  - *`agent-ops` (3):*
    - `context-audit` *(manual/scheduled)* — explicit repo context / check audit → read-only 3-bucket action list.
    - `evolve-agent-rules` *(manual · safety gate)* — explicit agent-instruction behavioral change → Light Path or Full 5-Step Pipeline → Human Decision Gate (delegates instruction craft to `writing-for-agents` if installed, otherwise applies craft directly; delegates visuals to `inline-visual`; loads `references/blinded-check.md` on demand for authorized high-reach verification).
    - `skill-composer` *(this skill, manual)* — multi-domain gap → minimal stage chain → atomic handoff.
- **Optional External Skills *(only if installed locally; see `registry/external.yaml` — never a prerequisite)*:**
  - When installed on the host, hand off narrowly to: `grilling` (stress-test a draft plan), `domain-modeling` (Glossary/ADR domain boundaries), `prototype` (throwaway UI/state probe), `ponytail` (smallest complete code + tests), `diagnosing-bugs` (reproducible red→green root-cause fix), `writing-for-agents` (agent-doc craft), `retro` *(manual-only)* (session retrospective), `visual-explainer` (standalone full-page HTML report/deck, L2), or external writing skills (`technical-writing`, `technical-language`).
  - **Fallback when not installed:** Close that stage directly in place using `core/soul.md` and the core principles (minimal complete implementation + tests, reproducible debugging, direct critique/prototyping, crisp instruction craft, or plain-language writing); never block on or auto-install external skills.

## 3-Step Dynamic Composition Protocol

1. **Map only real missing stages.** Name the concrete gaps in the request and select only the `auto` skills (plus any explicitly requested `manual` skill) that directly close them. Never force a fixed pipeline or pad with unrequested stages.
2. **Execute one stage at a time with explicit handoffs.** Run the active stage via its skill, verify its handoff output, and honor stop/human gates (e.g., `interview-me` turn-stop, `evolve-agent-rules` Human Decision Gate). Whenever work crosses into modifying agent behavior (`AGENTS.md`, `SKILL.md`, `core/soul.md`, behavior-changing hooks, registry overrides, or scheduled prompts), hand off that branch to `evolve-agent-rules`.
3. **Exit composition immediately.** Once the remaining work belongs to a single atomic skill (or ordinary direct execution), leave `skill-composer` and let that skill finish directly.

## Boundaries & Completion Check

- **Never inline atomic skill instructions:** Invoke skills by name; keep every skill's rules in its own `SKILL.md`.
- **Never materialize into a heavy orchestration engine:** No custom state machine, ticket tracker, or mandatory ceremony; respect `core/soul.md` emergence discipline.
- **Clean boundary with `scout` & simple tasks:** Pure multi-turn fog clearing with an unsettled destination belongs to `scout`; single-skill, standalone `evolve-agent-rules`, or routine tasks bypass `skill-composer` entirely.
- **Complete when:** Only genuinely needed stages ran sequentially with verified handoff artifacts (degrading cleanly in place for any optional external skill not installed), any behavioral control-plane change (excluding pure typo/broken-link fixes) routed through `evolve-agent-rules` with human gating, manual-only skills (`context-audit`, `skill-composer`, `evolve-agent-rules`, `codegraph`, `external-tools`, and `retro` if installed) were never silently auto-fired, and composition exited once down to one atomic skill.

For evaluation cases, see `references/evaluation.md`.
