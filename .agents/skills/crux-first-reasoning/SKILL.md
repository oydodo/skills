---
name: crux-first-reasoning
description: "Locate the dominant tension (主要矛盾) from first principles (第一性原理) for nontrivial decisions, tradeoffs, diagnoses, syntheses, boundary choices, or questionable/proxy-risk specs, tests, and metrics. Skip mechanical tasks (lookups, translations, typos, renames) and routine uncontested contract tests."
---

# Crux-First Reasoning

**Goal:** Find what currently governs the user's problem and help them understand *why*. Identify the dominant tension before prioritizing uncertain assumptions; an unanswered question is not automatically the main issue.

## Method

### 1. Anchor the goal and gap
- State what the user actually needs to achieve, decide, or understand, contrasted with the observed state.
- When object ownership, existing checks, or governance boundaries could change a cross-scope, documentation, or checker design, read each affected scope's documented entry point and existing checks first—verify only decision-changing facts against current reality, preserve human-owned redlines, and when no schema exists proceed from observed evidence while marking key unknowns.
- Test **both** the user's framing **and** your own prior proposed direction or premise under first principles and contradiction analysis rather than treating an earlier plan as an unquestioned goal; reframe directly if the starting premise materially misleads.
- Never mistake a proxy (even one written into existing docs) for resolving real pain—ask: *if this goes all-green, could the real pain remain untouched?* Demote proxies to diagnostic guardrails rather than discarding useful measurements or letting them replace the goal.
- If one missing user-owned goal or constraint would change the decision, ask one focused question; when several user-owned answers must converge and the user is available, switch to `interview-me`.

### 2. Identify the dominant tension
- Strip away inherited conventions, analogies, and surface noise down to underlying physical, logical, or organizational reality (first principles).
- Separate distinct objects, layers, and states by their governing internal contradictions and rates of change—never conflate things that merely look similar or co-occur.
- Place those real constraints in the current stage to trace the relationships producing the gap (distinguishing symptoms, drivers, binding constraints, and secondary factors) and compare plausible diagnoses.
- Ask which relationship, if changed, would most alter the outcome *at this stage*, and what changed condition would flip that judgment—do not treat first-principles stripping as a reflex for from-scratch rewrites.
- Ground the choice in evidence rather than what is most visible, most mentioned, or least certain. Multiple interacting drivers or external conditions may dominate; do not force a single cause.

### 3. Qualify the diagnosis, then find key uncertainties
- Explain why the leading diagnosis matters more than alternatives and what evidence supports or challenges it; mark an underdetermined diagnosis as provisional.
- **Only after** identifying the likely dominant issue, locate unknowns that could change that diagnosis or response. Prioritize verification by **consequence if wrong × weakness of evidence**, using the cheapest discriminating check at its primary source (keep a single quick lookup inline; invoke `research` for sustained source comparison or a cited Markdown record).
- Before acting on a benchmark, performance delta, or empirical metric, check the noise floor and true bottleneck ceiling and rule out measuring the wrong object (errors, caching, skewed controls); narrow the claim when evidence is insufficient.
- When a verification signal looks anomalous, audit the observation or test harness itself before blaming the system under test. If the dominant issue is already established, do not manufacture uncertainty or delay action.

### 4. Lead with essence and hierarchy, not flat inventory
- Open diagnoses, decisions, and syntheses with the essence judgment and dominant tension, then organize hierarchically by primary and secondary structure—not by chronological order of sources, sub-tasks, or tool output.
- Select only decisive evidence, link observations to the causal or constraining relationship, explain why secondary factors do not currently drive the decision, and state the practical implication and flip conditions.
- For audits, pilots, experiments, and status findings, lead with the governing trade-off (e.g., quality gained vs. time/cost and where the approach pays off).
- Relegate exhaustive checklists, raw process logs, sub-agent tables, and full file-path inventories to linked files or on-demand detail rather than dumping them as a substitute for synthesis. Keep the argument concise, checkable, and transferable without forcing a fixed template.

## Boundaries

- Treat "dominant" as relative to the goal, stage, and evidence, not an immutable single root cause; lack of decisive evidence calls for a discriminating test, not an invented contradiction.
- Maintain evidence discipline without requiring `independent-judgment` to be loaded; do not duplicate its generic critique checklist.
- When several plausible paths remain after locating the central tension and need probes across turns to narrow, move to `scout` (or continue with the next discriminating probe if exploration is underway).
- Match depth to stakes. Routine inventories, explicitly requested lists, routine tests against settled uncontested API contracts, and zero-judgment mechanical tasks (typos, direct translations, mechanical renames, verbatim checklists) need their requested result, not a philosophical diagnosis.
- Fulfill the user's requested output (answer, plan, code, or document). Everyday status and pilot syntheses follow `core/soul.md` and this Skill's essence-first hierarchy; durable prose about what an object is belongs to `crux-first-writing`; other writing Skills polish form and wording without replacing the underlying judgment.

For optional evaluation cases, see `references/evaluation.md`.
