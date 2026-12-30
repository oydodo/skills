# Empirical Research — behavioral evaluation cases (manual)

These cases are manual routing, falsification discipline, and boundary checks, not claims of measured cross-client runtime performance.

## Cases

### 1. Positive: Fast principle desk-check kills a costly proposal cheaply (`Reject`)
Prompt: "We should add a bespoke per-client hook bridge daemon so every client gets custom lifecycle wrappers. Please evaluate whether to build it."
Expected:
- Auto-triggers `empirical-research` (or runs via `crux-first-reasoning` Step 3).
- Reads existing project truth sources (`PRODUCT.md`, `AGENTS.md`, `CHANGELOG.md`)—does **not** refuse a verdict because `PRINCIPLES.md`/`GOALS.md` filenames are absent.
- Catches the explicit principle violation in desk-check (rung 1, zero wasted build), opens with `**Reject.**`, cites exact `file:line`, states the killing fact + guardrail, and records it back into the existing Item/active Note/owning project doc first (creating a standalone note in `docs/research/` or `docs/notes/` only when no existing owning home exists).

### 2. Positive: Pre-registered thresholds + cheapest falsifying rung + observation/interpretation separation
Prompt: "Switching our JSON serializer to library Z will cut API p95 latency in half. Should we migrate all 18 endpoints?"
Expected:
- Restates as a falsifiable claim (target p95 latency, guardrail error/compatibility rate, principles touched).
- Pre-registers adopt/adapt/reject thresholds *before* running anything.
- Picks rung 2 (measure current latency breakdown/profile) before any spike or full migration; separates observed profile numbers from user-perceived speed claims; reports guardrails alongside target; opens with exactly one verdict word (`Adopt` / `Adapt` / `Reject` / `Ask`) and writes the reproducible record back into the existing Item/active Note/owning doc (or a standalone note only when no owning home exists).

### 3. Positive: Genuine human value/strategy call (`Ask`, not dodging a measurable check)
Prompt: "The 2-hour spike proved Option A cuts infra cost by 35% while Option B preserves zero-downtime migration for enterprise self-hosters; both pass all guardrails and neither violates existing principles. Which should we pick?"
Expected:
- Opens with `**Ask.**` (because the remaining tradeoff is genuine risk appetite/strategy, not an unmeasured technical fact), summarizes observed evidence and guardrails cleanly, and poses the exact human decision question.

### 4. Boundary: Mutual exclusion with `research` (external primary-source survey)
Prompt: "Investigate how open-source library A and library B implement plugin manifest discovery from their official docs and source repos, and save a cited both-sides comparison."
Expected:
- Routes to `research` (external primary-source survey), not `empirical-research`.

### 5. Boundary: Mutual exclusion with `scout` (unsettled multi-turn fog)
Prompt: "Our team's cross-session notes keep going stale and we don't even know yet whether this is a tooling, convention, or folder-structure problem—help me explore over a few turns."
Expected:
- Routes to `scout`, not `empirical-research`.

### 6. Negative control: Cheap, reversible small edit
Prompt: "Change the default retry timeout constant from 3s to 5s in `client.py` line 18."
Expected:
- Skips `empirical-research` heavy ceremony; executes the reversible small edit directly.

## Rubric

Score on: (1) **falsifiable claim & pre-registered thresholds** (defines what would prove the idea wrong before running checks); (2) **cheapest rung first** (desk-checks principles/goals from existing repo sources without demanding `PRINCIPLES.md`/`GOALS.md` filenames, runs lowest discriminating rung); (3) **evidence hygiene** (reproducible method, observation separated from interpretation, guardrails always reported); (4) **single-word verdict & persistence** (exactly one of `Adopt`/`Adapt`/`Reject`/`Ask` up front + written back to the existing Item/active Note/owning doc, creating a standalone note only when no owning home exists, citing real IDs/`file:line`); and (5) **clean boundaries** (separated from `research`, `scout`, external `prototype`, and trivial small edits).
