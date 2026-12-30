---
name: engineering-principles
description: "Apply when writing or refactoring non-trivial code, designing architecture/data/types/boundaries, migrating APIs, or building idempotent workflows; activate only the 1-3 governing principles. Skip non-coding work (notes, planning, docs, Q&A) and trivial mechanical edits (renames, typos, obvious few-line fixes)."
---

# Engineering Principles

**First principle:** Local shortcuts compound engineering debt, while applying every rule mechanically stalls delivery—activate only the **1–3 principles** governing the current decision.

> **Guardrail:** Every rule is a conditional heuristic, never a mandate. This skill covers cross-repo general software engineering craft; project-specific tradeoff constitutions belong to `design-principles`. Active cross-version consumers, rolling-deploy windows, rollback compatibility, or external contracts override same-wave API deletion; tiny one-off edits skip tooling. Stay within role/write authorization, human gates, and `core/soul.md` (never override gates or duplicate Soul).

## 1. Data, Types, Boundaries & Experience

- **Foundational data first** *(before logic)*: Settle core data shapes, access patterns, and concurrency isolation first so logic stays obvious; scaffold only the shared foundations the current change actually depends on.
- **Model the domain** *(stateful logic, scattered flags, growing branches)*: Replace ad-hoc booleans and `if/else` sprawl with state machines, typed models, discriminated unions, or lookup tables; keep plain code when local and stable.
- **Boundary discipline** *(CLI, config, network, DB, external APIs)*: Validate, narrow, and parse raw input into domain types at boundaries; trust typed internals without re-checking and keep business logic pure and framework-free behind a thin shell.
- **Type-system discipline** *(statically typed code, schemas, signatures)*: Make illegal states unrepresentable, brand semantic primitives validated at creation, exhaust variants, and derive types from authoritative schemas, not hand-synced copies.
- **Minimize reader load** *(hard-to-trace code)*: Inline single-caller wrappers and pass-throughs, shrink mutable scope (returns over mutation, derive over sync, state invariants once at boundaries), so origin and mutators trace fast.
- **Experience first** *(product, UX, API ergonomics, scope tradeoffs)*: Favor consumer clarity and polish (users, callers, maintainers) over build convenience; ship fewer polished capabilities tightening the core loop over more rough ones.

## 2. Evolution, Reliability & Leverage

- **Build the lever** *(repetitive, multi-site, or rerunnable non-trivial edits, migrations, analyses, or checks—do one-off non-repeating edits directly)*: Do one unit by hand, then write and verify the smallest rerunnable script, codemod, generator, or check on it; commit reusable levers.
- **Idempotent operations** *(commands, lifecycle steps, retry/restart loops)*: Derive each step from observed vs. target state, apply only the diff, and make stale or partial artifacts (locks, temp files, half-writes) detectable and reconcilable—use temp file + atomic rename for local file writes, and idempotency keys, upserts, or state convergence for DB/API/cloud operations.
- **Sequence verifiable units** *(incremental sweeps, migrations, stacked PRs)*: Slice into small green brackets—baseline, one focused change, check—before advancing; order commits so each proves itself (reproducible failure/check before fix, cleanup before reshape).
- **Migrate callers, then delete legacy APIs** *(coordinated API replacement with no in-flight cross-version consumers, rolling-deploy window, rollback compatibility, or external contract)*: Move callers, update contract tests, and delete the legacy API in the same wave instead of leaving zombie shims; keep an explicit transition window whenever cross-version or rolling consumers remain live.
- **Outcome-oriented execution** *(planned rewrites with explicit phase boundaries and scoped reversibility)*: Converge directly on the target architecture and verify at declared phase gates, without throwaway transitional bridges.

**Done when:** Only the 1–3 governing principles were applied within compatibility, scope, and authorization limits, unrelated rules were not forced, and proportionate verification passed or unrun layers were explicitly marked unverified. See [`references/evaluation.md`](references/evaluation.md).
