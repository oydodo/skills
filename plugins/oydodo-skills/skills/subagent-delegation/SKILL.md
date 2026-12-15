---
name: subagent-delegation
description: "Decide whether to spawn subagents, split parallel investigation/verification, or choose a subagent model tier. Handle short questions, simple follow-ups, known small files, single facts, and foundational docs directly (within role boundaries) without spawning subagents; explicitly downgrade read-only lookup/exploration subagents to a fast/light model instead of inheriting a heavy parent model."
---

# Subagent Delegation

**Goal:** Use subagents only when they reduce main-thread context pollution, increase parallelism, or provide independent verification—keeping fast tasks direct, read-only exploration cheap, and role boundaries intact.

## 1. Handle Directly (Do Not Spawn Subagents)

Read and answer directly—without spawning subagents—for:

- **Short questions and simple follow-ups.**
- **Known-location small files, small code snippets, or single facts.**
- **Tasks where dispatch + wait + verification overhead is not lower than reading it yourself.**
- **Exact code you are about to modify.**
- **Foundational documents** (architecture docs, design docs, handoff memos, or any file establishing global orientation and serving as the basis for downstream judgment): read them in full yourself regardless of length—their value lies in nuance and structure that subagent paraphrasing distorts, so length alone never justifies outsourcing them.

> **Role-boundary guardrail:** "Handle directly" applies **only** to shallow read-only reads and brief replies already permitted for your current role. It never overrides or relaxes role restrictions (such as a Coordinator forbidden from editing code/docs, modifying protected files, or running operational changes in the main thread), implementation authorization requirements, or human approval gates.

## 2. When to Delegate (and Parallelize)

Delegate when the task involves:

- **Very large files** (excluding foundational documents above) or **cross-file / cross-directory searches**.
- **Independent explorations, audits, or verifications** that can run concurrently—dispatch independent tasks in parallel rather than serially.
- **Re-confirming current module state** mid-way through a long task.
- **Noisy reading** that generates large logs, search outputs, or peripheral material that would crowd the main context.

## 3. Model Tier Selection (Downgrade Read-Only Work)

- **Read-only lookup, exploration, blind-reading, and fact-checking:** Prefer a lighter, faster model or lower reasoning tier. Keep the host's default **only** when the host runtime already pins a lightweight default subagent model; **otherwise explicitly downgrade** (for example, pick `flash` or `flash_lite` in Antigravity rather than leaving `inherit` on a heavy reasoning parent model).
- **Heavy reasoning, red-team review, or authorized implementation:** Select a model tier matched to the task's actual complexity and stakes.

## 4. Self-Contained Prompts & Compression Verification

- **Make every prompt self-contained:** Specify the exact search scope, concrete questions, and expected output shape. Whenever precision matters, require `file:line` citations, symbol names, and key verbatim excerpts as cheap verification anchors.
- **Verify compression, do not re-read everything:** Subagent findings are leads that can miss details or err, so spot-check critical or suspicious claims against the returned `file:line` and excerpts. Never re-read the entire body of material the subagent already read—you delegated to buy **compression**, and full re-reading throws that gain away.
- **Only two full-read exceptions:** Exact code you are about to edit and foundational documents. Subagents may locate them for you, while you read them in full yourself—locating and reading are complementary, not duplicated work.

## 5. Authorization & Ownership Boundaries

- **Read-only vs. implementation:** Autonomous read-only exploration is fine unless restricted by the host or task. Implementation subagents that edit files require **explicit user or task authorization** and must stay strictly within their assigned files.
- **Main-thread ownership:** Architectural tradeoffs, shared interfaces, integration, and final acceptance remain with the main thread.

## Completion Check

- No subagents were spawned for short questions, simple follow-ups, known small files, exact code to modify, or foundational documents; independent read-only tasks ran in parallel.
- Read-only exploration subagents ran on a fast/light model tier (using host default only when the host pins a lightweight default subagent model; explicitly downgraded otherwise rather than inheriting a heavy parent model).
- Every delegated prompt was self-contained with citation anchors where precision mattered, and verification spot-checked citations instead of re-reading full outsourced material.
- Existing role boundaries (e.g., Coordinator no-direct-write rules), implementation authorization requirements, and human approval gates stayed intact.

For routing and boundary evaluation cases, see [`references/evaluation.md`](references/evaluation.md).
