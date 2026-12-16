---
name: subagent-delegation
description: "Load only for heavy/cross-directory delegation, parallel exploration/verification, or subagent model tiering. Skip loading and subagents: do trivial tasks, follow-ups, known small files, single facts, and foundational docs directly (role/auth rules govern writes). Run read-only lookups on a fixed light default, a downgraded fast tier, or locally."
---

# Subagent Delegation

**First principle:** Subagents trade dispatch latency and paraphrasing loss for **clean main-thread context** (plus parallelism or an independent eye)—delegate only when that trade pays off.

## 1. Handle Directly (No Subagents)

Complete these directly on your own without spawning subagents:

- **Trivial tasks, short questions, and simple follow-ups.**
- **Known small files, brief code snippets, or single facts** (or any read where dispatch + wait + verification costs as much as reading directly).
- **Exact code you will edit directly** (when your role permits edits; see ownership rule below).
- **Foundational documents** (architecture/design docs, handoff memos, or global-context files): read in full yourself regardless of length—paraphrasing loses load-bearing nuance.

> **Role & auth guardrail:** Direct handling never overrides write bans (e.g., a Coordinator forbidden from editing code/docs/protected files or running ops changes), implementation authorization, or human gates. If main-thread writes are barred and delegation is forbidden or unauthorized, do neither—stop, state the gap, and ask the user.

## 2. When to Delegate (and Parallelize)

Delegate when **actual workload** (even from a one-sentence prompt) involves very large non-foundational files, cross-file/cross-directory searches, independent parallel explorations or audits (dispatch concurrently), mid-task module re-checks, or noisy logs/peripheral reads.

## 3. Model Tier Selection (Three-State Rule)

- **Read-only lookup, exploration, blind-reading, fact-checking:** (1) Keep host default if the runtime pins a lightweight subagent model; (2) otherwise explicitly downgrade when selectable (e.g., `flash`/`flash_lite` in Antigravity, never default `inherit` on a heavy parent); (3) if no model selector exists or delegation/nesting is disallowed, never invent parameters—use host default when allowed, or run directly without claiming a subagent ran.
- **Heavy reasoning, red-team review, or authorized implementation:** Match model tier to task complexity when selectable.

## 4. Prompts, Compression & Ownership

- **Self-contained prompts:** State exact scope, concrete questions, and output shape; require `file:line`, symbol names, and key verbatim excerpts when precision matters.
- **Verify compression, never re-read everything:** Spot-check critical or doubtful citations only; re-reading all outsourced material throws away the compression you delegated for.
- **Full-read & write ownership:** Main thread always reads foundational docs in full and owns tradeoffs, shared interfaces, integration, diff review, and final acceptance. Implementation subagents require explicit authorization, stay within assigned files, and read the target code they edit in full (main thread reads target code in full when editing directly); subagents may locate either.
- **Fail fast on missing write access:** An implementation subagent that cannot write to its assigned targets must report blocked immediately and stop—never keep reading files or pivot to drafting specs.
- **Freeze writes during in-flight read-only scans:** While read-only exploration or verification subagents are in flight, do not edit files in their search scope; freeze workspace writes during repo-wide searches, negative assertions, or cross-directory checks.

**Done when:** Workload—not prompt length—governed direct vs. parallel dispatch, read-only lookups followed the three-state tier rule, verification spot-checked citations without full re-reads, and role/write-authorization boundaries held. See [`references/evaluation.md`](references/evaluation.md).
