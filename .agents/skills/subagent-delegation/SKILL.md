---
name: subagent-delegation
description: "Load only for heavy/long tasks, cross-directory delegation, parallel exploration/verification, or subagent model tiering. Skip loading and subagents: do trivial tasks, follow-ups, known small files, single facts, and foundational docs directly (role/auth rules govern writes). Run read-only lookups on a fixed light default, a downgraded fast tier, or locally."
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

- **Context-heavy reads & searches:** Delegate when **actual workload** (even from a one-sentence prompt) involves very large non-foundational files, cross-file/cross-directory searches, mid-task module re-checks, or noisy logs/peripheral reads.
- **Estimate first, split long work in parallel:** On nontrivial tasks—before starting or dispatching a monolithic worker—roughly estimate wall-clock time and workload (e.g., multi-stage code, test matrices, bulk docs/audits). If serial work would clearly run long and write-disjoint seams exist (independent review dimensions, read-only lookup/verification, disjoint modules, or separate worktrees), split and dispatch concurrently instead of one long black-box pass—within delegation, role, and write-authorization limits.
- **Keep coupled work unified:** Keep short tasks, strictly sequential steps, and tightly coupled edits sharing files/interfaces unified when coordination or merge overhead outweighs parallel speedup.

## 3. Model Tier Selection (Three-State Rule)

- **Read-only lookup, exploration, blind-reading, fact-checking:** (1) Keep host default if the runtime pins a lightweight subagent model; (2) otherwise explicitly downgrade when selectable (e.g., `flash`/`flash_lite` in Antigravity, never default `inherit` on a heavy parent); (3) if no model selector exists or delegation/nesting is disallowed, never invent parameters—use host default when allowed, or run directly without claiming a subagent ran.
- **Heavy reasoning, red-team review, or authorized implementation:** Match model tier to task complexity when selectable.

## 4. Prompts, Compression & Ownership

- **Self-contained prompts:** State exact scope, concrete questions, and output shape; require `file:line`, symbol names, and key verbatim excerpts when precision matters.
- **Verify compression, never re-read everything:** Spot-check critical or doubtful citations only; re-reading all outsourced material throws away the compression you delegated for.
- **Full-read & write ownership:** Main thread always reads foundational docs in full and owns tradeoffs, shared interfaces, integration, diff review, and final acceptance. Implementation subagents require explicit authorization, stay within assigned files, and read the target code they edit in full (main thread reads target code in full when editing directly); subagents may locate either.
- **Write-access contract (fail fast):** Before dispatching an implementation subagent, confirm target writability and authorization, and instruct it in the prompt: if no authorized, working write path exists, stop expanding reads and do not draft a long substitute spec—report the blocker immediately (include any concrete permission error or minimal patch already on hand, and distinguish single-target vs. whole-task blocks).
- **Protect in-flight scans in the same working tree:** Until read-only exploration or verification subagents finish or are canceled, do not edit files in their search scope within the same working tree (disjoint paths and separate worktrees stay unblocked); for repo-wide scans, negative assertions, or cross-directory checks on that tree, pause edits to it or isolate parallel work via a separate worktree or pinned commit snapshot.

**Done when:** Estimated time/workload and write-disjoint seams—not prompt length—governed direct vs. parallel dispatch without force-splitting coupled work, read-only lookups followed the three-state tier rule, verification spot-checked citations without full re-reads, implementation prompts set a write-blocker contract, in-flight same-tree scans stayed free of concurrent edits, and role/write-authorization boundaries held. See [`references/evaluation.md`](references/evaluation.md).
