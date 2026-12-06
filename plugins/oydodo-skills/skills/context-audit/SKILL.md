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

1. **Inventory every agent-facing prose file cleanly and break down by load tier.**
   - **Inventory hygiene & deduplication:** Default to `git ls-files` in Git repositories and resolve symlinks via `realpath` so aliases (e.g., `.claude/skills` or symlinked subdirectories) never double-count. Exclude build-generated mirrors (`.agents/`, `plugins/`), Git submodules, vendored upstream frameworks, and legal `LICENSE` files. Report gitignored local runtime state (such as local scratch or coordination notes excluded via `.git/info/exclude`) and frozen historical archives (such as `archived/`) separately rather than as active governance debt.
   - **Load-tier breakdown & UTF-8 metrics:** Group tracked files into three tiers—**Always-loaded** (auto-injected or mandatory entry files), **On-demand / hybrid** (split hybrid files by section when one file mixes prose and rules), and **Deliverables & frozen archives** (separating deliverable skills/docs from agent-governance/steering prose before pruning so deliverables are never blindly flagged as redundant context). Report exact **bytes, UTF-8 chars, and lines** side by side to avoid 2–3× CJK UTF-8 byte distortion.
2. **Verify enforcers and guard runtime-parsed Markdown before classifying.**
   - **Runtime-parsed Markdown hard guard:** Before proposing any Bucket 1 deletion, grep the codebase to verify that no script, linter, hook, or view parses that Markdown file at runtime (e.g., category tables or ontology specs). Never delete runtime-parsed Markdown sections as "redundant prose".
   - **Verify the enforcer (stay read-only):** Inspect actual CI workflow, hook, and linter source code before assigning Bucket 1 vs Bucket 2—confirm the check actually fails on violations rather than silently masking drift, and avoid running cache-writing build or test tools during read-only Mode 1.
3. **Classify every agent-governance/steering claim into 3 mutually exclusive buckets:**
   - **Bucket 1 — Delete candidate:** Pure descriptive restatement, rules already enforced in code/CI/types/environment (verified in enforcer source), prose duplicating other prose across docs, stale cross-document state drift, or obsolete historical docs still linked from active rules (never touching runtime-parsed Markdown).
   - **Bucket 2 — Convert to executable check:** Normative rule mechanically enforceable but not yet enforced by an automated check (even if the current directory tree happens to follow it, e.g., "all handlers must live under `src/handlers/`"). Distinguish **write-time blocking checks** (lint, type/schema check, compiler/CI gate, or unit test—delete the prose once enforced) from **low-frequency offline read-only audits or deferred checks in doc-only/hook-free repos** (keep concise write-time guidance or record conversion as explicitly deferred).
   - **Bucket 3 — Keep candidate:** Irreducible judgment call (unwritten conventions, real tradeoffs, non-obvious boundaries)—keep only if concise; invoke `writing-for-agents` when tightening retained prose.
4. **Output a read-only scorecard and human-gated action list.** Report load-tier totals (`bytes`, `chars`, `lines`), separate local runtime state and frozen archives, list bucket assignments with enforcer evidence, and present proposed check conversions or deletions. Apply edits, new checks, or deletions only after explicit human authorization (preferring an isolated branch).

## Mode 2 — Pre-Registered Blinded Ablation (`ablate`)

**Mandatory Negative Control & de-exam framing (both Mode 2a & 2b):** Every Mode 2 evaluation MUST include **≥1 Negative Control** task (an unrelated simple/routine or adjacent out-of-scope task where the tested rule must NOT fire or over-correct), and strip `eval`/`test`/`judge`/`rubric` cue words from tested prompts (de-exam framing) to prevent observer bias.

### Mode 2a — Repo-Wide A/B/C Ablation

1. **Select tasks and protect out-of-scope specialists.** Pick 1–2 representative real repository tasks (plus ≥1 Negative Control) with objective rubrics and automated stress/probe tests. Explicitly list low-frequency or out-of-scope specialist skills/docs (e.g., manual-only workflows, rare root-cause debuggers) as **not covered by this task set** so "never opened" across 2 tasks never triggers false deletion.
2. **Pre-register the set-level pruning rule before running.** A/B/C scores evaluate **whole instruction sets** on the selected tasks. Record an explicit numeric decision bar upfront at the **tested set granularity**—for example: drop the larger tested instruction set unless its median score beats the smaller set by at least `+2` points (or another agreed threshold) with zero Negative Control regression.
3. **Run 3 fresh isolated replicates per condition in independent disposable clones.** Use clean commits differing **only** in the tested prose/skills inside independent disposable clones (or worktrees backed by a disposable clone, never linked to the target repo's `.git`), and discard them after scoring:
   - `A`: full current instructions / skills
   - `B`: domain instructions only
   - `C`: minimal root instructions (0 skills / extra docs)
4. **Audit leakage across host context and tool traces.** Inspect **both** host-injected system/rule context (global/project rules, hooks, system prompts) **and** execution transcripts/tool traces to verify which files were **actually opened/read** and flag any cross-condition leakage or unblinding. Never count leaked or unblinded replicates toward the median score: cleanly rerun contaminated replicates, or mark the affected condition **`inconclusive`** and do not apply the pruning threshold to it.
5. **Judge blindly.** Strip branch names, commit SHAs, and identifying comments. Score only blinded diffs and build artifacts using an **independent judge model** paired with automated probe tests.
6. **Report scorecard, gate pruning at the right granularity, and queue failure-to-check conversions.** Publish the scorecard at the tested set granularity, list never-opened docs/skills (separating **unused-in-scope** from **out-of-scope specialists**), note where extra prose helped versus hurt, and queue failing sets for **human-gated pruning**. Require **item-level evidence** (single-item ablation or confirmed unused-in-scope audit) before proposing deletion of individual files. Propose turning recurring failure modes into deterministic tests or lints rather than new prose, applying changes to the target repo only with explicit human authorization.

### Mode 2b — Lightweight Single-Change Blinded Check

When evaluating a single control-plane edit (e.g., invoked by `control-plane-change` Step 4), run `before` vs `after` inside independent disposable clones on **1–2 real failure scenarios + ≥1 Negative Control** (de-exam worded), executing **1–2 isolated runs per arm** on the **same model** instead of a full repo-wide 3-arm × 3-replicate ablation. Audit real execution transcripts and host context for actual file paths read and leakage, and score stripped outputs with a **cross-provider blind judge**. **Decision gate:** reject/revert the candidate if it shows no clean net win OR regresses on any Negative Control; target-repo application stays human-gated.

## Runtime & Honesty Boundaries

- **No fabricated ablation:** Never claim Mode 2 ablation, replicate runs, or leakage audits occurred unless isolated runs actually executed. If the host lacks isolated multi-run execution, run Mode 1 and explicitly mark Mode 2 **unexecuted**.
- **Strict orthogonality:** Use `writing-for-agents` to craft or tighten individual agent docs, `retro` for direct user-requested single-session transcript retrospectives, and `control-plane-change` for end-to-end behavioral change governance. `context-audit` handles repo-wide prose inventory, prose-to-code enforcement, and empirical blinded evaluation (Mode 2a/2b).

## Completion check

- Write boundary held across both modes: target repository working tree and `.git` metadata stayed read-only in scheduled/unattended runs (Mode 2 wrote only inside independent disposable clones discarded after scoring), and all prose deletions or test/lint additions were gated on explicit human authorization.
- Mode 1: clean deduplicated inventory (`git ls-files` + `realpath`, mirrors/submodules/vendored/LICENSE excluded, gitignored local state and frozen archives reported separately) broken down by load tier with exact `bytes`, `chars`, and `lines`, deliverable skills/docs separated, runtime-parsed Markdown grepped and protected, enforcers verified in source without running cache-writing tools, every agent-governance/steering claim sorted into the 3 mutually exclusive buckets (distinguishing blocking vs offline/deferred Bucket 2 checks), and a human-gated enforcement/pruning list produced.
- Mode 2 (when executed): ≥1 Negative Control included with de-exam prompt wording (`eval`/`test`/`judge`/`rubric` cue words stripped). For **Mode 2a**: 1–2 real tasks + rubrics, out-of-scope specialists explicitly exempted, set-level pruning rule pre-registered, 3 isolated replicates per A/B/C condition on clean commits, host-context + tool-trace leakage audit completed (contaminated/unblinded runs cleanly rerun or condition marked `inconclusive` without applying the pruning threshold), blinded independent judging + probes scored, set-level results separated from item-level deletion evidence, and recurring failures queued as human-gated test/lint conversions. For **Mode 2b**: `before` vs `after` on 1–2 real failure scenarios + ≥1 Negative Control, 1–2 isolated runs/arm on the same model, real transcript path audit, cross-provider blind judge, and candidate rejected/reverted on no clean net win or any Negative Control regression.
- Any unexecuted mode, `inconclusive` condition, or host limitation is stated verbatim rather than implied complete.

For evaluation cases, see `references/evaluation.md`.
