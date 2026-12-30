---
name: project-goals
description: "Define, change, align, or verify acceptance criteria—use whenever acceptance criteria are defined, modified, or unclear (not only when drift is suspected). Applies dual-track criteria: side-by-side original user intent vs. acceptance, real non-regression guardrails, and verifiable checks (measured baselines/targets only for quantifiable objects). Read existing sources first (never blindly create GOALS.md). Skip clear small fixes, mechanical tasks, and Q&A with no acceptance changes."
---

# Project Goals

Principles say how to decide. Goals and acceptance criteria say whether it worked. A goal without a verifiable check is a wish; a quantitative target without a measured baseline is a number looking for meaning.

## Where Goals Live (Infrastructure-First)

Read existing authoritative sources first—**never blindly create a parallel `GOALS.md`**:

1. Inspect primary evidence first when relevant: original user intent sources, `SOUL`/global rules, `Git history`, and actual current state/diffs alongside `PRODUCT.md`, `PLAN.md`, `README.md`, `Schema`, `AGENTS.md`, relevant tracking Items/Issues, and existing tests or benchmark scripts. Align or complete criteria in place.
2. Only if the project genuinely lacks durable goal/acceptance definitions **and** the human approves, add a structured goals section to `PRODUCT.md` or create one canonical `GOALS.md` / `docs/GOALS.md` in two layers:
   - **Project goals** (3–5 user outcomes as a rule of thumb, not a hard count gate; stable `G<n>` IDs if numbered).
   - **Subsystem goals** (criteria owned by each major subsystem, each tracing up to a project goal).

## Dual-Track Criteria (Qualitative & Quantitative)

Start from the **user outcome**, not the implementation ("restore a photo in < 5s" is a goal; "use Redis" is a decision judged by goals).

### Mandatory for Every Applicable Task (Qualitative & Quantitative)

1. **Original user intent vs. current/revised acceptance criteria side-by-side:** Quote the user's original wording verbatim with its source (`file:line`, conversation/Item/commit) whenever possible; if paraphrasing is necessary, mark it explicitly as `[paraphrase]`—never pass a paraphrase off as a verbatim quote. Surface any silent upstream drift before building.
2. **Explicit non-regression guardrail:** Extract what must *not* get worse only from known original intent, real project rules, and existing behavior (e.g., accuracy vs. latency, shipping speed vs. escaped defects, clarity vs. bloat). If no real constraint is established yet, state honestly that none is established rather than inventing a form-filling target; mark any proposed new guardrail explicitly as a suggestion and never silently fold it into acceptance criteria.
3. **Verifiable acceptance / observation method:** State the exact test, diff/contract check, walkthrough, command, or query that proves the outcome.

### Mandatory ONLY for Genuinely Quantifiable Targets

- **Measured baseline:** Measure and record honestly *before* setting the target—never invent a baseline.
- **Target & horizon:** Pair the target with a date/milestone (or label it explicitly as a standing standard).
- **Exact reproducible measurement method:** Name the exact command, query, or fixture corpus (e.g., `npm run bench` on fixture corpus, never "check performance").
- **Never fabricate fake KPIs or proxy metrics** for qualitative design, UX, architecture, or governance work.

## Using Goals to Judge Work

- **Whenever defining or changing acceptance criteria (before starting):** Always run the side-by-side check of original user intent vs. current/revised acceptance criteria (do not wait until drift is suspected), state which goal(s) the work serves (or honestly label cleanup/exploration serving none), extract real non-regression guardrails (or honestly note if none is established yet), and declare the verification method (plus measured baseline if quantitative).
- **Substantive drift stops implementation:** If the side-by-side comparison shows revised acceptance substantively narrows, replaces, or drops original user intent, restore alignment first or confirm the directional change with an authorized decision-maker—never proceed straight to implementation as "subsystem tuning logged transparently".
- **After finishing:** Verify using the declared method and report actual before/after observations alongside guardrail status. "Should be faster" or a target without a guardrail check is not a result; mark any unrun check explicitly `unverified`.
- **Target vs. guardrail clash:** A change that improves its target while breaking a guardrail is not done—escalate as a tradeoff governed by `design-principles`.
- **Goal priority:** When goals conflict, follow documented ordering or escalate to the human.

## Maintaining Goals

- **Review on cadence** (per release or milestone): update moved baselines; raise, retire, or convert long-met targets into standing standards.
- **Retire visibly:** Move achieved goals to a "met" record with date and final evidence/number rather than deleting them silently.
- **New subsystem = criteria alongside first load-bearing code**, not after.
- **Human approves project-level goal changes**; subsystem tuning within an agreed project goal is logged transparently **only when original user intent stays intact**—any change that substantively narrows, replaces, or drops original user intent must restore alignment or obtain decision-maker confirmation before building.

## Citations, Anti-Patterns & Boundaries

- **Real citations only:** Cite stable `G<n>` IDs when present; otherwise cite the original intent source and exact `file:line` or Item reference—**never fabricate `G<n>` IDs**.
- **Anti-patterns:** Vanity metrics or fabricated proxy KPIs; criteria without a verifiable method; fabricated form-filling guardrails or unguarded gaming of known constraints; silent acceptance drift from original user intent; unread goals theater.
- **Skip:** Clear small fixes, zero-judgment mechanical tasks, and straightforward Q&A with no acceptance changes, ambiguity, or regression risk.

## Required Output

Present (1) **original user intent vs. acceptance criteria side-by-side** (quoting original wording verbatim with source whenever possible, or explicitly labeling `[paraphrase]`—never passing a paraphrase off as verbatim), (2) the **non-regression guardrail** (extracted only from real intent/rules/existing behavior, or honestly noted as not yet established, with any new proposal explicitly labeled as a suggestion), and (3) **actual verification evidence** from the declared method—before/after numbers + guardrail for quantitative targets, or observed pass/fail evidence + guardrail check for qualitative criteria (marking any unrun check `unverified`), citing real `G<n>` ID or exact source `file:line`.

For evaluation cases, see [`references/evaluation.md`](references/evaluation.md). Adapted from `frankchu91/elemental-agent-skills` (MIT).
