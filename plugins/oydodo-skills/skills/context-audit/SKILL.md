---
name: context-audit
description: "Explicit manual or scheduled invocation ONLY: audit all agent-facing prose in a repository (AGENTS.md, CLAUDE.md, skills, editor rules, arch/spec markdown), replace mechanically enforceable rules with linters/types/tests, and empirically prove which remaining prose earns its context window via pre-registered blinded A/B/C ablation. Do NOT auto-trigger on routine coding, single-doc edits (use writing-for-agents), or single-session log retrospectives (use retro)."
disable-model-invocation: true
---

# Context Audit

**Goal:** Keep a repository's agent-facing prose minimal and empirically justified—delete stale duplicates, move mechanically enforceable rules into code/checks, and prove that remaining prose earns its context load.

Select **Mode 1 (`audit`)** by default for periodic or scheduled checks; run **Mode 2 (`ablate`)** when empirically testing whether retained prose or skills measurably improve outcomes.

## Mode 1 — Static Audit & Enforcement (`audit`, default)

1. **Inventory every agent-facing prose file.** List `AGENTS.md`, `CLAUDE.md`, skills, cursor/editor rules, and architecture/spec markdown consumed by agents, recording exact **byte and line counts** for each file and total context footprint.
2. **Classify every claim into 3 buckets:**
   - **Duplicates code or environment truth** (commands, layouts, configs, schemas already readable in one lookup) → **Delete** candidate.
   - **Mechanically enforceable** (syntax, banned APIs, import shapes, file locations, schemas, contracts) → **Convert** to a linter rule, compiler/type check, CI check, or unit test, then delete the prose.
   - **Irreducible judgment call** (unwritten conventions, real tradeoffs, non-obvious boundaries) → **Keep candidate**, only if concise; invoke `writing-for-agents` when tightening retained prose.
3. **Respect product-prose boundaries.** In repos where skills or docs *are* the primary deliverable (e.g., a skill library or doc product), separate repo governance prose from deliverable skills/docs rather than blindly flagging deliverables as redundant context.
4. **Enforce and prune with a human gate.**
   - In **scheduled or unattended runs**, stay strictly **read-only**: modify zero files and output a scorecard plus an actionable enforcement/pruning list.
   - Apply edits, check additions, or deletions **only when explicitly authorized by the user** (preferring an isolated branch).

## Mode 2 — Pre-Registered Blinded Ablation (`ablate`)

1. **Select tasks and protect out-of-scope specialists.** Pick 1–2 representative real repository tasks with objective rubrics and automated stress/probe tests. Explicitly list low-frequency or out-of-scope specialist skills/docs (e.g., manual-only workflows, rare root-cause debuggers) as **not covered by this task set** so "never opened" across 2 tasks never triggers false deletion.
2. **Pre-register the pruning rule before running.** Record an explicit numeric decision bar upfront—for example: drop the larger instruction set unless its median score beats the smaller set by at least `+2` points (or another agreed threshold).
3. **Run 3 fresh isolated replicates per condition on clean commits.** Commits must differ **only** in the tested prose/skills:
   - `A`: full current instructions / skills
   - `B`: domain instructions only
   - `C`: minimal root instructions (0 skills / extra docs)
4. **Audit leakage from actual traces.** Inspect execution transcripts and tool traces to verify which files were **actually opened/read** (not merely present in the system prompt) and flag any cross-condition leakage or unblinding.
5. **Judge blindly.** Strip branch names, commit SHAs, and identifying comments. Score only blinded diffs and build artifacts using an **independent judge model** paired with automated probe tests.
6. **Report scorecard, gate pruning, and convert failures to checks.** Publish the scorecard, list never-opened docs/skills (strictly separating **unused-in-scope** from **out-of-scope specialists**), note where extra prose helped versus hurt, and queue everything failing the pre-registered rule for **human-gated deletion**. Convert any recurring failure mode into a deterministic test or lint rather than adding new prose.

## Runtime & Honesty Boundaries

- **No fabricated ablation:** Never claim Mode 2 ablation, replicate runs, or leakage audits occurred unless isolated runs actually executed. If the host lacks isolated multi-run execution, run Mode 1 and explicitly mark Mode 2 **unexecuted**.
- **Strict orthogonality:** Use `writing-for-agents` to craft or tighten individual agent docs, and `retro` for single-session transcript retrospectives. `context-audit` handles repo-wide prose inventory, prose-to-code enforcement, and empirical ablation.

## Completion check

- Mode 1: full agent-prose inventory with byte/line counts, every claim sorted into the 3 buckets, deliverable vs governance prose distinguished where applicable, strictly read-only in scheduled/unattended runs, and human-gated enforcement/pruning list produced.
- Mode 2 (when executed): 1–2 real tasks + rubrics, out-of-scope specialists explicitly exempted, pruning rule pre-registered, 3 isolated replicates per A/B/C condition on clean commits, transcript leakage audit completed, blinded independent judging + probes scored, and failing items queued for human-gated deletion with recurring failures mapped to checks.
- Any unexecuted mode or host limitation is stated verbatim rather than implied complete.

For evaluation cases, see `references/evaluation.md`.
