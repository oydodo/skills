---
name: subagent-delegation
description: "Load only when weighing heavy/cross-directory subagent delegation, parallel exploration/verification, or subagent model tiering. Skip loading this skill (and spawn no subagents) for low-work reads/answers (follow-ups, known small-file reads, single facts, foundational docs)—role/authorization rules govern writes. For read-only lookup/exploration subagents, keep a fixed light host default or downgrade to a fast/light tier when selectable (avoid inheriting a heavy parent); run locally when delegation is disallowed."
---

# Subagent Delegation

**Goal:** Use subagents only when they reduce main-thread context pollution, increase parallelism, or provide independent verification—judging by actual reading/search workload, keeping read-only exploration cheap, and keeping role and authorization boundaries intact.

## 1. Handle Directly (Skip Subagents)

Judge direct handling vs. delegation by **actual reading and search workload—not prompt word count** (a one-sentence question requiring a repo-wide multi-directory scan is still heavy search; a long prompt pointing to one known 40-line file stays direct). Read and answer directly—without spawning subagents—for:

- **Low-work questions and simple follow-ups.**
- **Known-location small files, small code snippets, or single facts.**
- **Tasks where dispatch + wait + verification overhead is not lower than reading it yourself.**
- **Exact code you are about to modify** (when your role is permitted to edit it directly; see ownership rule below).
- **Foundational documents** (architecture docs, design docs, handoff memos, or any file establishing global orientation and serving as the basis for downstream judgment): read them in full yourself regardless of length—their value lies in nuance and structure that subagent paraphrasing distorts, so length alone never justifies outsourcing them.

> **Role-boundary & edit-ownership guardrail:** "Handle directly" covers **only** shallow read-only reads, brief replies, and full reads of foundational docs already permitted for your current role. It never relaxes write restrictions (such as a Coordinator forbidden from editing code/docs, modifying protected files, or running operational changes in the main thread), implementation authorization requirements, or human approval gates. If your role forbids main-thread edits and delegation is either forbidden by the user or lacks write authorization, do neither—stop, state the role/authorization gap, and ask the user how to proceed.

## 2. When to Delegate (and Parallelize)

Delegate when the **actual workload** involves:

- **Very large files** (excluding foundational documents above) or **cross-file / cross-directory searches** (even if prompted in a single short sentence).
- **Independent explorations, audits, or verifications** that can run concurrently—dispatch independent tasks in parallel rather than serially.
- **Re-confirming current module state** mid-way through a long task.
- **Noisy reading** that generates large logs, search outputs, or peripheral material that would crowd the main context.

## 3. Model Tier Selection (Three-State Rule)

- **Read-only lookup, exploration, blind-reading, and fact-checking:**
  1. **Host pins a lightweight default subagent model:** Keep the host's default; do not add unnecessary overrides.
  2. **Host inherits a heavy reasoning parent model and exposes model/tier selection:** Explicitly downgrade to a fast/light model or lower reasoning tier (for example, `flash` or `flash_lite` in Antigravity rather than `inherit`).
  3. **Host exposes no model selector, or delegation/nesting is disallowed** (such as already running as a delegated worker or in a single-agent session): Never fabricate parameters—use the host default when delegation is allowed, or execute directly in the current thread without claiming a subagent ran.
- **Heavy reasoning, red-team review, or authorized implementation:** When model selection is available, pick a tier matched to the task's actual complexity and stakes.

## 4. Self-Contained Prompts & Compression Verification

- **Make every prompt self-contained:** Specify the exact search scope, concrete questions, and expected output shape. Whenever precision matters, require `file:line` citations, symbol names, and key verbatim excerpts as cheap verification anchors.
- **Verify compression, do not re-read everything:** Subagent findings are leads that can miss details or err, so spot-check critical or suspicious claims against the returned `file:line` and excerpts. Never re-read the entire body of material the subagent already read—you delegated to buy **compression**, and full re-reading throws that gain away.
- **Only two full-read exceptions (with clear ownership):**
  - **Foundational documents:** always read in full by the main thread.
  - **Exact code about to be modified:** read in full by **whichever party performs the edit**—the main thread when editing directly, or the explicitly authorized implementation worker when delegated (while the main thread reviews key interfaces, contracts, and the resulting diff). Subagents may locate either; locating and reading are complementary, not duplicated work.

## 5. Authorization & Ownership Boundaries

- **Read-only vs. implementation:** Autonomous read-only exploration is fine unless restricted by the host or task (e.g., nested delegation forbidden for a worker). Implementation subagents that edit files require **explicit user or task authorization**, stay strictly within assigned files, and read the target code they modify in full.
- **Main-thread ownership:** Architectural tradeoffs, shared interfaces, integration, diff review, and final acceptance remain with the main thread.

## Completion Check

- Decisions followed actual workload rather than prompt length: no subagents were spawned for low-work reads/answers (simple follow-ups, known small-file reads, single facts, or foundational documents), while existing role/authorization rules continued to govern writes and independent heavy read-only tasks ran in parallel.
- Read-only lookup/exploration subagents followed the three-state tier rule (kept a fixed light host default; explicitly downgraded to a fast/light tier when selectable instead of inheriting a heavy parent; or used host default / executed locally without inventing parameters when model selection or nesting was unavailable), while heavy reasoning, red-team review, or authorized implementation matched task complexity when selectable.
- Delegated prompts were self-contained with citation anchors where precision mattered; verification spot-checked citations instead of re-reading full outsourced material, while full reads stayed strictly with foundational docs (main thread) and target code to edit (editing party).
- Existing role boundaries (including Coordinator no-direct-write rules), implementation authorization requirements (stopping to ask when both direct writes and write delegation are barred), and human approval gates stayed intact.

For routing and boundary evaluation cases, see [`references/evaluation.md`](references/evaluation.md).
