---
name: subagent-delegation
description: "Load only for heavy/multi-part/cross-directory delegation, multi-query web/external search, parallel exploration/verification, or subagent model tiering. Skip loading and subagents: do trivial tasks, follow-ups, known small files, single facts, and foundational docs directly (role/auth rules govern writes). Run read-only lookups on a fixed light default, a downgraded fast tier, or locally."
---

# Subagent Delegation

**First principle:** Subagents trade dispatch latency and paraphrasing loss for **clean main-thread context** (plus parallelism or an independent eye)—delegate only when that trade pays off.

## 1. Handle Directly (No Subagents)

- **Trivial tasks, short questions, and simple follow-ups.**
- **Known small files, brief snippets, or single facts** (or reads where dispatch + wait + verification rivals direct reading).
- **Exact code you edit directly** (when role permits; see ownership below).
- **Foundational docs** (architecture/design, handoff, global-context): read in full yourself regardless of length—paraphrasing loses nuance.

> **Role & auth guardrail:** Direct handling never overrides write bans (e.g., a Coordinator barred from code/docs/protected-file or ops edits), implementation authorization, or human gates. If main-thread writes are barred and delegation is forbidden or unauthorized, do neither—stop, state the gap, and ask.

## 2. When to Delegate (and Parallelize)

- **Context-heavy reads & searches:** Delegate when **actual workload** (even a one-sentence prompt) spans very large non-foundational files, cross-file/cross-directory searches, multi-query web searches or external page/asset fetches, mid-task re-checks, or noisy logs/peripheral reads.
- **Estimate & split long work (delegator/planner):** Before starting or dispatching a monolithic worker, gauge serial time/workload. If clearly long, parallelize independent read-only exploration, verification, or review dimensions by default; dispatch parallel writers (or separate worktrees) only when scope, interfaces, test resources, and integration are provably independent (within delegation/role/write-auth limits). Keep short tasks, long single commands/builds, sequential steps, and edits coupled by shared interfaces or test contracts—even across disjoint files—under one owner.

## 3. Model Tier Selection (Three-State Rule)

- **Read-only lookup/exploration/fact-checking:** (1) Keep host default if it pins a light subagent model; (2) otherwise explicitly downgrade when selectable (e.g., `flash`/`flash_lite` in Antigravity, never `inherit` on a heavy parent); (3) with no selector or when delegation/nesting is disallowed, never invent parameters—use host default if allowed, or run locally without claiming delegation. When a read-only subagent lacks required capability (e.g., an offline `research` sandbox for web search), dispatch a network-capable subagent on a light tier (e.g., `self` + `flash` in Antigravity) strictly scoped to read-only exploration and compressed cited summaries.
- **Heavy reasoning, red-team review, or authorized implementation:** Match model tier to task complexity when selectable.

## 4. Prompts, Compression & Ownership

- **Self-contained prompts:** State exact scope, concrete questions, and output shape; require `file:line`, symbol names, and key verbatim excerpts when precision matters.
- **Verify via citations, never re-read all:** Spot-check critical/doubtful citations only; re-reading all outsourced files wastes delegation.
- **Read & write ownership:** Main thread reads foundational docs in full and owns tradeoffs, shared interfaces, integration, diff review, and acceptance. Authorized implementation subagents stay within assigned files and read edited code in full (as main thread does when editing directly); subagents may locate either.
- **Write-access contract (fail fast):** Confirm target writability/authorization before dispatching an implementation subagent, and state in its prompt: without an authorized working write path, stop expanding reads and skip substitute specs—report the blocker immediately (include any concrete permission error or minimal patch on hand, distinguishing single-target vs. whole-task blocks).
- **Protect in-flight same-tree scans:** Until read-only scans finish or cancel, do not edit files in their scope within that working tree (disjoint paths and separate worktrees stay unblocked); for repo-wide, negative-assertion, or cross-directory scans on that tree, pause edits to it or isolate parallel work in a separate worktree or pinned commit snapshot.

**Done when:** Dispatch and parallelism matched workload and decoupling, read-only lookups followed the three-state tier rule, citations were spot-checked without full re-reads, and write/scan/role boundaries held. See [`references/evaluation.md`](references/evaluation.md).
