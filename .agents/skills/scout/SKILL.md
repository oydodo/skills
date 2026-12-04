---
name: scout
description: "Explore an ambiguous, multi-turn problem to clear fog and narrow scope before committing to a plan or build. Anchor destination and out-of-scope, push 1-2 sharp frontier probes per turn, park side branches as [fog], and settle durable findings in place in flat repo notes. Skip clear small tasks, routine coding, single-file lookups, or standalone intent interviews and plan stress-tests (use interview-me or grilling directly)."
---

# Scout

**Goal:** Clear fog on an ambiguous problem iteratively until the path is concrete enough to commit or walk away, without pre-slicing fog into speculative tickets or maintaining dual-track ledgers.

## Method

1. **Anchor `Destination` and `Out of scope` first.** Before exploring, state what decision or concrete path we are trying to reach and what is explicitly off the table.
2. **Push only 1–2 sharp `Frontier` probes per turn.** Ask or test the 1–2 highest-leverage questions that cut real fog right now. Park unsharp side branches as `[fog]` instead of expanding them into a speculative ticket backlog.
3. **Route specific gaps on demand.** Hand off narrowly when a concrete gap warrants a dedicated skill: `interview-me` for missing user intent, `research` for primary-source facts or external tool evaluation, `prototype` for UI or state feel, and `grilling` to stress-test a draft plan. Exit to normal execution as soon as the path is clear.

## Persistence & Settling

- **Short explorations (~3 turns or fewer):** Settle in chat; no note file needed.
- **Cross-turn or complex explorations:** Maintain a flat repo note at `docs/notes/YYYY-MM-DD-<slug>.md` with heading state `[探索中]`. Skip writing only when writes are forbidden/unavailable or the user requests a throwaway chat; never claim a note was saved without writing it.
- **When the human decides:** Flip the note state **in place** (never move files) to `[现行]`, `[暂缓]`, or `[否决]`, fill the top 3 inverted-pyramid lines — **结论与关联**, **触发场景** (include colloquial aliases and rejected dead-ends so amnesic readers hit it), and **复议条件** — and freeze `## 探路脉络` at the bottom.
- **Attach to current state:** Leave a 1-line summary plus direct link in the owning current-state doc (`README.md` or `docs/<topic>.md`). Keep unfinalized `[探索中]` notes out of parent `README`s. If an active workbench is in use, remind to prune the settled item.

## Runtime & Boundaries

- **Zero issue-tracker dependency:** Operate standalone on the repository filesystem; require no external issue tracker, separate backlog, or specific orchestrator file.
- **Skip when already clear:** Do not invoke for well-defined small tasks, routine coding, single-file lookups, or standalone intent interviews (`interview-me`) and plan stress-tests (`grilling`).

## Completion check

- `Destination` and `Out of scope` were anchored up front, and each turn pushed at most 1–2 `Frontier` probes while parking side branches as `[fog]`.
- Any persisted note lives at flat `docs/notes/YYYY-MM-DD-<slug>.md`, flipped state in place on decision with the top 3 lines filled and `## 探路脉络` frozen, and left a 1-line link in the owning current-state doc without cluttering parent `README`s with `[探索中]`.
- Exploration exited cleanly to normal execution or a focused handoff once the path cleared.

For evaluation cases, see `references/evaluation.md`.
