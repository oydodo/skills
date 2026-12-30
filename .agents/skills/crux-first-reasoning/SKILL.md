---
name: crux-first-reasoning
description: "Locate the dominant tension (主要矛盾) from first principles (第一性原理) in non-trivial architecture/layering/planning, tradeoffs, root-cause diagnosis, or questionable test/metric designs (incl. proxy-risk specs & single-file repeated failures/doubtful premises). Skip zero-judgment mechanical work: typos, 3-line renames, single-fact lookups, translations, routine uncontested tests, small subagent lookups."
---

# Crux-First Reasoning

Find what blocks the goal now, check only flip-worthy unknowns, and crash-test before shipping. Skip zero-judgment mechanical work—never single-file repeated failures or doubtful boundaries.

## Core Actions

1. **Anchor goal & gap:** Contrast real pain with reality (audit user framing, prior plan, and scope docs/checks when governance applies). Demote proxies to diagnostic guardrails without cutting useful metrics (e.g., latency); ask one question (or `interview-me`) only if a missing constraint flips the call. When acceptance criteria are defined, changed, or unclear, `use /project-goals`.
2. **Pinpoint dominant tension & flip condition:** Strip conventions to current constraints; separate layers changing differently; name what blocks the outcome, why secondary factors wait, and what flips the call (never force one cause on tied evidence). When recurring tradeoffs clash, two defensible options conflict, or a major change needs project-level principles to decide, `use /design-principles`.
3. **Check decision-changing unknowns:** Rank by **consequence if wrong × weakness of evidence** via the cheapest primary check (inline; `research` for deep comparison; `scout` for multi-turn probes). Before acting on metrics (speedups/regressions/evals), check noise floor, bottleneck ceiling, wrong-object errors, and harness anomalies (`references/theory.md`). When facing a high-cost/hard-to-reverse change or an unverified "faster/better/add X" claim needing the cheapest falsifying check and a single-word verdict, `use /empirical-research`. Act once clear—lead with judgment, not raw logs.

*Sub-skill execution discipline:* Invoking any sub-skill above must actually run via the host skill mechanism or by reading its `SKILL.md` directly and producing its required concrete evidence—never merely name-drop it or treat prose routing as a deterministic guarantee.

## 4 Scenario Crash Tests (Pre-Delivery)

Run **all 4** on reusable plans, architectures, classifications, or rules; on one-off troubleshooting/data fixes, run applicable items and mark others `N/A`. Redesign only on a **substantive defect** (mark missing evidence `unknown` + smallest check); stop once re-check passes:

1. **Original-Goal:** Solves the original pain, or only patches a symptom, shifts cost, or dodges the core conflict?
2. **Cross-Scenario:** Still holds on 1–2 other real repo/daily scenarios beyond this case?
3. **Trivial Negative-Control:** Zero false triggers, friction, or drag on a 3-line rename, obvious typo, or small subagent lookup?
4. **Growth-Decay:** In 6 months (+5 similar items), do boundaries stay crisp or silently bloat and overlap?

## Clean-Context Split-Brain Check

Run **only** on **multi-file architecture/classification** or **repeated failure / 2nd rework on the same problem** (does not replace `evolve-agent-rules` F3 red-team):
- Use a clean-context subagent on a **standard peer-tier model** (avoid ultra-lightweight lookup tiers when selectable; no forced top-reasoning tier).
- Strip authority cues ("user approved/decided"); pass brief framing + **verifiable file paths, core diffs, and hard constraints**, and instruct it to independently run each applicable Crash Test above against the original problem and proposal, returning substantive defects or evidence gaps (mark missing evidence `unknown`).
- If nesting is disallowed, isolation/model selection is unavailable, or dispatch fails, run applicable tests in a standalone block and disclose no split-brain ran (never fake it).

## References

- Methodology, measurement discipline & anti-patterns: [`references/theory.md`](references/theory.md)
- Evaluation & trivial negative controls: [`references/evaluation.md`](references/evaluation.md)
