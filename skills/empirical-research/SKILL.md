---
name: empirical-research
description: "Evaluate a proposed feature, change, or unverified claim ('X is faster/better/we should add Y') against this project's existing principles and acceptance criteria using the cheapest falsifying check, ending in one verdict (Adopt, Adapt, Reject, or Ask) and a persisted note. Use before costly/hard-to-reverse changes or when choosing approaches without evidence. Skip external tool/doc fact-finding (use research), multi-turn fog exploration (use scout), and cheap reversible small edits."
---

# Empirical Research

Close the loop between `design-principles` (how we decide) and `project-goals` (what success looks like) with evidence, not vibes.

**Core discipline:** Find the **cheapest check that could prove the idea wrong**, and run that first—not the check most likely to confirm it, and not a full build.

## Inputs (Infrastructure-First)

Load the project's existing principle and goal/acceptance sources first: `SOUL`/global rules, `Schema`, `PRODUCT.md`, `PLAN.md`, `README.md`, `AGENTS.md`, `Git history`, actual code/diff, relevant Items/Issues (plus `PRINCIPLES.md`/`GOALS.md` if present).

**Never refuse to issue a verdict solely because `PRINCIPLES.md` or `GOALS.md` filenames do not exist.** Anchor desk-checks to the real authoritative sources found (or explicitly note a genuine principle/goal gap if none exists).

## 7-Step Closed-Loop Procedure

1. **Restate the ask as a falsifiable claim:** Turn "we should add X / X is faster" into: *"Doing X will improve `<outcome/criterion>` (by `<delta>` when quantifiable) without regressing `<guardrail>`, while satisfying `<principles>`."* If the proposer cannot state what would falsify the claim, sharpen that first.
2. **Principles desk-check (minutes):** Check against existing project principles (`use /design-principles` when tradeoffs are ambiguous). A clear principle violation is a fast **Reject** or **Adapt**—no experiment needed. Record the deciding source; flag exposed principle conflicts/gaps.
3. **Goals & acceptance desk-check (minutes):** Check against existing goals/acceptance (`use /project-goals` when unclear): which user outcome moves, what is the current baseline (measuring it is step one when quantitative and unknown), and which guardrails are at risk.
4. **Pre-register thresholds & pick the cheapest falsifying rung:** State adopt / adapt / reject thresholds *before* running the check to prevent confirmation bias, then run the lowest rung that can discriminate:
   1. **Look it up** — existing docs, data, logs, analytics, prior art, repo history (many asks die cheaply here).
   2. **Measure what exists** — run current benchmark, test, query, or profile to establish baseline.
   3. **Timeboxed spike / throwaway prototype** — isolate only the riskiest assumption in a branch/scratch dir; write down the timebox (may hand off to installed external `prototype` for UI/state probes, or run a minimal spike in place).
   4. **Offline eval** — run against a fixed dataset/eval set vs. baseline, including guardrails.
   5. **Shadow / canary** — run on a real slice with rollback if guardrails move.
   6. **Full build** — only after cheaper rungs fail to kill the idea.
5. **Run & record reproducible evidence:** Record exact method (command, dataset/corpus, commit SHA, date) and run native repo validators when relevant. **Separate observation from interpretation** ("p95 went 210ms → 160ms on fixture corpus" is observation; "users will feel it's faster" is a separate claim). **Always report guardrails alongside target metrics/outcomes.**
6. **Single-word verdict:** Lead with **exactly one** verdict word—never a compound verdict ("reject, but adapt..." is **Adapt**):
   - **Adopt** — evidence supports it; state expected movement and post-ship verification.
   - **Adapt** — survives only in modified form; state the modification and forcing evidence.
   - **Reject** — evidence or principles kill it; state the killing fact so it does not return without new evidence.
   - **Ask** — the remaining unknown is a genuine human judgment call (taste, strategy, risk appetite), not a measurable fact; present evidence and the specific question (never use `Ask` to dodge a measurable check).
7. **Write it down to prevent re-litigation:** Prefer writing the verdict and evidence back into the matter's existing Item, active Note, or owning project document; create a new standalone note under the repo's existing convention (`docs/research/` or `docs/notes/`) **only** when no existing owning home exists (still skip file writes when explicitly forbidden or throwaway). Cite real `P<n>`/`G<n>` IDs or exact `file:line`/commit SHAs. If evidence contradicts an existing principle or goal, propose an amendment with evidence rather than editing unilaterally.

## Scaling Effort to Stakes

- **Reversible & cheap** (copy edit, flag-flip, small refactor): rungs 1–2 and a short paragraph—or skip heavy ceremony entirely for obvious trivial edits.
- **Expensive or hard to reverse** (schema migration, public API, architecture shift, dependency adoption): full procedure, pre-registered thresholds, measured guardrails, human review before building.

## Boundaries & Anti-Patterns

- **vs. `research`:** `research` investigates external tools, repos, specs, or API/doc facts from primary sources and records both-sides findings; `empirical-research` tests a *project-specific proposal or claim* against this project's principles and acceptance criteria via cheapest falsification and issues a single-word verdict (`Adopt`/`Adapt`/`Reject`/`Ask`).
- **vs. `scout` & external `prototype`:** `scout` clears ambiguous multi-turn fog before scope settles; optional external `prototype` builds throwaway UI/state probes when interaction exploration is needed (rung 3 can hand off if installed).
- **Anti-patterns:** Research as advocacy for a pre-decided verdict; benchmarking a metric no goal cares about; silently promoting a throwaway spike into production; big claims without baseline/method; verdicts buried only in chat history.

## Required Output

Put the single-word verdict first, then decisive observation (separate from interpretation), guardrail reading, cited principles/goals (real `P<n>`/`G<n>` ID or exact `file:line`/commit SHA), and the updated existing Item/active Note/owning doc or new standalone note path (when persisted)—e.g., `**Reject.** PRODUCT.md:14 forbids adding host-specific adapter layers, and profiling shows serialization is only 4% of total runtime (guardrail: p99 error rate unchanged at 0.2%). Recorded in: existing Item / active Note (or docs/research/2026-12-30-....md when no owning home exists)`. A summary without one verdict or a verdict without evidence fails this skill.

For evaluation cases, see [`references/evaluation.md`](references/evaluation.md). Adapted from `frankchu91/elemental-agent-skills` (MIT).
