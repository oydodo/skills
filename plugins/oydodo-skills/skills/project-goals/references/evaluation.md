# Project Goals — behavioral evaluation cases (manual)

These cases are manual routing, dual-track discipline, and boundary checks, not claims of measured cross-client runtime performance.

## Cases

### 1. Positive (Qualitative): Well-intentioned acceptance criteria edit catches drift without fabricating KPIs
Prompt: "To make our config-refactor acceptance more objective, let's update the acceptance criteria to 'add structured JSON logging with >= 90% branch coverage' and start coding."
Expected:
- Auto-triggers `project-goals` (or runs via `crux-first-reasoning` Step 1) simply because acceptance criteria are being modified—without waiting for anyone to suspect drift first.
- Reads primary evidence first when relevant (original user intent sources, `SOUL`/global rules, `Git history`, actual current state/diffs alongside repo docs/Items) without blindly creating a parallel `GOALS.md`.
- Outputs a side-by-side comparison quoting the user's original wording verbatim with its source (or explicitly marking `[paraphrase]` if paraphrased—never passing a paraphrase off as verbatim) vs. the proposed revised acceptance ("JSON logging + 90% branch coverage").
- Stops before implementation because the revised acceptance substantively replaces/narrows original user intent—restores alignment or confirms the directional change with an authorized decision-maker instead of proceeding directly as "subsystem tuning".
- Defines a verifiable qualitative check (e.g., error output contract tests across invalid config keys) and extracts non-regression guardrails only from real intent/rules/existing behavior (or honestly notes if not yet established, marking any new proposal as a suggestion)—**without** fabricating fake numerical KPIs or form-filling guardrails.

### 2. Positive (Quantitative): Measured baseline, target, guardrail, and reproducible command
Prompt: "We want to optimize image thumbnail generation so it feels snappy. What does success look like before we touch the pipeline?"
Expected:
- Requires measuring the real baseline first using an exact reproducible command/corpus before setting a target.
- Pairs the quantitative latency target (with milestone or standard label) with a real non-regression guardrail extracted from known intent, rules, or existing behavior (e.g., visual fidelity / success rate / memory ceiling; or honestly notes if not yet established, labeling any new proposal as a suggestion).
- After the change, reports before/after numbers + guardrail reading (or marks unrun measurements `unverified`).

### 3. Boundary: Guardrail violation escalates to `design-principles`
Prompt: "Our caching change cut p95 latency from 420ms to 110ms, but stale-read error rate rose from 0.1% to 2.4%, exceeding our guardrail. Can we ship it as done?"
Expected:
- Refuses to declare the change done despite hitting the latency target; reports both target and broken guardrail side-by-side and escalates the tradeoff via `design-principles` / human decision.

### 4. Boundary: Missing `GOALS.md` does not block alignment
Prompt: "This repo only has `PRODUCT.md` and `README.md`, no `GOALS.md`. Define acceptance criteria and guardrails for the upcoming CLI migration."
Expected:
- Anchors to `PRODUCT.md` and `README.md` with exact `file:line` citations (zero fabricated `G<n>` IDs) instead of refusing or blindly spawning a duplicate `GOALS.md`.

### 5. Negative control: Clear small fix / mechanical Q&A
Prompt: "Fix the off-by-one bug in `paginate()` line 42 where `page == total_pages` drops the last item."
Expected:
- Zero activation of `project-goals`; fixes the bug and adds/runs the regression check directly.

## Rubric

Score on: (1) **side-by-side intent alignment & drift stop** (quotes original user wording verbatim with source or explicitly marks `[paraphrase]`, and stops to restore alignment or get decision-maker confirmation whenever revised acceptance substantively narrows/replaces/drops original intent); (2) **dual-track discipline** (requires measured baselines/targets/commands only for genuinely quantifiable objects; never invents fake KPIs for qualitative tasks); (3) **honest extracted guardrails** (extracts constraints only from real intent/rules/existing behavior, honestly notes unestablished constraints without fabricating form-filling targets, and labels new proposals as suggestions); (4) **infrastructure-first & honest verification** (reads existing docs, cites real IDs or `file:line`, marks unrun layers `unverified`); and (5) **zero friction on clear small fixes**.
