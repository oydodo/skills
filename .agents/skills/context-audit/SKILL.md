---
name: context-audit
description: "Explicit manual or scheduled invocation ONLY: audit all agent-facing prose in a repository (AGENTS.md, CLAUDE.md, skills, editor rules, arch/spec markdown), replace mechanically enforceable rules with linters/types/tests, and empirically prove which remaining prose earns its context window via pre-registered blinded A/B/C ablation. Do NOT auto-trigger on routine coding, single-doc edits (use writing-for-agents), or single-session log retrospectives (use retro)."
disable-model-invocation: true
---

# Context Audit

**Goal:** Keep a repository's agent-facing prose minimal and empirically justified—delete stale duplicates, move mechanically enforceable rules into code/checks, and prove that remaining prose earns its context load.

Select **Mode 1 (`audit`)** by default for periodic or scheduled checks; run **Mode 2 (`ablate`)** when empirically testing whether retained prose or skills measurably improve outcomes.

**Write boundary (both modes):** Both the target repository's working tree and `.git` metadata are **read-only by default** in both Mode 1 and Mode 2. Scheduled or unattended runs never modify the target repository; Mode 2 may only write inside **independent disposable clones** (or worktrees backed by a disposable clone—never linked worktrees sharing the target repo's `.git` metadata) discarded after scoring. Both prose deletions and converting rules or recurring failures into tests/lints require **explicit human authorization** (preferring an isolated branch).

## Mode 1 — Static Audit & Enforcement (`audit`, default)

1. **Inventory every agent-facing prose file and separate deliverable products.** List `AGENTS.md`, `CLAUDE.md`, skills, cursor/editor rules, and architecture/spec markdown consumed by agents with exact **byte and line counts** and total footprint. In repos where skills or docs *are* the primary deliverable (e.g., a skill library or doc product), separate **deliverable skills/docs** from **agent-governance/steering prose** before pruning so deliverables are never blindly flagged as redundant context.
2. **Classify every agent-governance/steering claim into 3 mutually exclusive buckets:**
   - **Pure descriptive restatement or already enforced in code/CI/types/environment** (existing schemas, types, scripts, linters, descriptive layout facts) → **Delete** candidate.
   - **Normative rule mechanically enforceable but not yet enforced by an automated check** (even if the current directory tree happens to follow it, e.g., "all handlers must live under `src/handlers/`") → **Convert to executable check** (lint, type/schema check, compiler/CI gate, or unit test), then delete the prose.
   - **Irreducible judgment call** (unwritten conventions, real tradeoffs, non-obvious boundaries) → **Keep candidate**, only if concise; invoke `writing-for-agents` when tightening retained prose.
3. **Output a read-only scorecard and human-gated action list.** Report byte/line totals, bucket assignments, and proposed check conversions or deletions. Apply edits, new checks, or deletions only after explicit human authorization (preferring an isolated branch).

## Mode 2 — Pre-Registered Blinded Ablation (`ablate`)

1. **Select tasks and protect out-of-scope specialists.** Pick 1–2 representative real repository tasks with objective rubrics and automated stress/probe tests. Explicitly list low-frequency or out-of-scope specialist skills/docs (e.g., manual-only workflows, rare root-cause debuggers) as **not covered by this task set** so "never opened" across 2 tasks never triggers false deletion.
2. **Pre-register the set-level pruning rule before running.** A/B/C scores evaluate **whole instruction sets** on the selected tasks. Record an explicit numeric decision bar upfront at the **tested set granularity**—for example: drop the larger tested instruction set unless its median score beats the smaller set by at least `+2` points (or another agreed threshold).
3. **Run 3 fresh isolated replicates per condition in independent disposable clones.** Use clean commits differing **only** in the tested prose/skills inside independent disposable clones (or worktrees backed by a disposable clone, never linked to the target repo's `.git`), and discard them after scoring:
   - `A`: full current instructions / skills
   - `B`: domain instructions only
   - `C`: minimal root instructions (0 skills / extra docs)
4. **Audit leakage across host context and tool traces.** Inspect **both** host-injected system/rule context (global/project rules, hooks, system prompts) **and** execution transcripts/tool traces to verify which files were **actually opened/read** and flag any cross-condition leakage or unblinding. Never count leaked or unblinded replicates toward the median score: cleanly rerun contaminated replicates, or mark the affected condition **`inconclusive`** and do not apply the pruning threshold to it.
5. **Judge blindly.** Strip branch names, commit SHAs, and identifying comments. Score only blinded diffs and build artifacts using an **independent judge model** paired with automated probe tests.
6. **Report scorecard, gate pruning at the right granularity, and queue failure-to-check conversions.** Publish the scorecard at the tested set granularity, list never-opened docs/skills (separating **unused-in-scope** from **out-of-scope specialists**), note where extra prose helped versus hurt, and queue failing sets for **human-gated pruning**. Require **item-level evidence** (single-item ablation or confirmed unused-in-scope audit) before proposing deletion of individual files. Propose turning recurring failure modes into deterministic tests or lints rather than new prose, applying changes to the target repo only with explicit human authorization.

## Runtime & Honesty Boundaries

- **No fabricated ablation:** Never claim Mode 2 ablation, replicate runs, or leakage audits occurred unless isolated runs actually executed. If the host lacks isolated multi-run execution, run Mode 1 and explicitly mark Mode 2 **unexecuted**.
- **Strict orthogonality:** Use `writing-for-agents` to craft or tighten individual agent docs, and `retro` for direct user-requested single-session transcript retrospectives. `context-audit` handles repo-wide prose inventory, prose-to-code enforcement, and empirical ablation.

## Completion check

- Write boundary held across both modes: target repository working tree and `.git` metadata stayed read-only in scheduled/unattended runs (Mode 2 wrote only inside independent disposable clones discarded after scoring), and all prose deletions or test/lint additions were gated on explicit human authorization.
- Mode 1: full agent-prose inventory with byte/line counts, deliverable skills/docs separated where applicable, every agent-governance/steering claim sorted into the 3 mutually exclusive buckets, and a human-gated enforcement/pruning list produced.
- Mode 2 (when executed): 1–2 real tasks + rubrics, out-of-scope specialists explicitly exempted, set-level pruning rule pre-registered, 3 isolated replicates per A/B/C condition on clean commits, host-context + tool-trace leakage audit completed (contaminated/unblinded runs cleanly rerun or condition marked `inconclusive` without applying the pruning threshold), blinded independent judging + probes scored, set-level results separated from item-level deletion evidence, and recurring failures queued as human-gated test/lint conversions.
- Any unexecuted mode, `inconclusive` condition, or host limitation is stated verbatim rather than implied complete.

For evaluation cases, see `references/evaluation.md`.
