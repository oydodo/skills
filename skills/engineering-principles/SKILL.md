---
name: engineering-principles
description: "Apply when writing/refactoring non-trivial code, designing architecture/data/types/boundaries, migrating APIs, building idempotent workflows, or writing/reviewing tests; activate only the 1-3 governing principles. Skip non-coding work (notes, planning, docs, Q&A) and trivial mechanical edits (renames, typos, obvious few-line fixes)."
---

# Engineering Principles

**First principle:** Local shortcuts compound engineering debt, while applying every rule mechanically stalls delivery—activate only the **1–3 principles** governing the current decision.

> **Guardrail:** Every rule is a conditional heuristic, never a mandate. External API compatibility overrides same-wave deletion; local precedent skips extra prototypes; tiny one-off edits skip tooling. Stay within role/write authorization, human gates, and `core/soul.md` (never override gates or duplicate Soul).

## 1. Data, Types & Boundaries

- **Foundational data first** *(before logic)*: Settle core data shapes, access patterns, and concurrency isolation first so logic stays obvious; scaffold shared foundations (types, tests, CI) before features.
- **Model the domain** *(stateful logic, scattered flags, growing branches)*: Replace ad-hoc booleans and `if/else` sprawl with state machines, typed models, discriminated unions, or lookup tables; keep plain code when local and stable.
- **Boundary discipline** *(CLI, config, network, DB, external APIs)*: Validate, narrow, and parse raw input into domain types at boundaries; trust typed internals without re-checking and keep business logic pure and framework-free behind a thin shell.
- **Type-system discipline** *(statically typed code, schemas, signatures)*: Make illegal states unrepresentable, brand semantic primitives validated at creation, exhaust variants, and derive types from authoritative schemas, not hand-synced copies.
- **Minimize reader load** *(hard-to-trace code)*: Inline single-caller wrappers and pass-throughs, shrink mutable scope (returns over mutation, derive over sync, state invariants once at boundaries), so origin and mutators trace fast.

## 2. Evolution, Reliability & Leverage

- **Build the lever** *(non-trivial edits, migrations, analyses, checks)*: Do one unit by hand, then write and verify the smallest rerunnable script, codemod, generator, or check on it; commit reusable levers over repetitive hand-edits.
- **Idempotent operations** *(commands, lifecycle steps, retry/restart loops)*: Derive each step from observed vs. target state, apply only the diff, write atomically (temp + rename), and make stale artifacts (locks, temp files, half-writes) detectable and reconcilable.
- **Sequence verifiable units** *(incremental sweeps, migrations, stacked PRs)*: Slice into small green brackets—baseline, one focused change, check—before advancing; order commits so each proves itself (failing test before fix, cleanup before reshape).
- **Migrate callers, then delete legacy APIs** *(internal API replacement, no external compat contract)*: Move callers, update contract tests, and delete the old API in the same wave, not behind zombie shims.
- **Outcome-oriented execution** *(planned rewrites with explicit phase boundaries and scoped reversibility)*: Converge directly on the target architecture and verify at declared phase gates, without throwaway transitional bridges.

## 3. Experience, Exploration & Testing

- **Experience first** *(product, UX, API ergonomics, scope tradeoffs)*: Favor consumer clarity and polish (users, callers, maintainers) over build convenience; ship fewer polished capabilities tightening the core loop over more rough ones.
- **Exhaust the design space** *(novel UI or architecture with no local precedent)*: Build 2–3 competing throwaway prototypes side by side before committing to production code.
- **Test behavior, not implementation** *(writing, changing, or auditing tests)*: Drive public interfaces with concrete inputs and requirement-derived expectations; assert observable outputs, caller-branched errors, persisted state, and external effects—rewrite or delete tests that miss behavior breaks or fail on internal refactors.

**Done when:** Only the 1–3 governing principles were applied within compatibility, scope, and authorization limits, unrelated rules were not forced, and code/tests pass verification. See [`references/evaluation.md`](references/evaluation.md).
