# Crux-First Reasoning — Theory, Measurement Discipline & Boundaries

Deep methodology moved out of `SKILL.md` for on-demand reference. See `references/sources.md` for external conceptual lineage.

## 1. Goal Anchoring, Scope Governance & Real-Pain vs. Proxy Discipline

- **Bidirectional premise check:** Apply the starting-point check to **both** the user's framing **and** your own prior proposed direction or premise. Test whether an earlier plan holds up under first principles and contradiction analysis instead of extending it on inertia.
- **Cross-scope, documentation, and checker governance:** When object ownership, existing checks, or governance boundaries could change a cross-scope, documentation, or checker design, read each affected scope's documented entry point and existing checks first. Verify only decision-changing facts against current reality, preserve human-owned redlines, and when no schema exists proceed from observed evidence while marking key unknowns.
- **Real pain vs. proxies:** Never mistake a proxy—even one written into existing docs or approved specs—for resolving the real pain. Ask: *if this check goes all-green, could the real pain remain untouched?* Demote proxies to diagnostic guardrails rather than discarding useful measurements wholesale or letting them replace the actual outcome. Reframe directly if the starting premise materially misleads.
- **Clarifying user-owned constraints:** When a missing user-owned goal or constraint would change the decision, ask one focused question; when several user-owned answers need to converge and the user is available, hand off to `interview-me`.

## 2. First-Principles Stripping & Contradiction-Based Layering

- **Dominant is relative, never absolute:** Treat "dominant" as relative to the goal, current stage, and evidence—not as an immutable single root cause. Multiple interacting drivers or external conditions may dominate; never force one cause when evidence does not rank them. A lack of decisive evidence is a reason for a discriminating test, not a license to invent a major contradiction.
- **Strip conventions without reflex rewrites:** Strip away inherited conventions, analogies, and surface noise down to the underlying physical, logical, or organizational reality (first principles). Place those real constraints in the current stage to distinguish symptoms, drivers, binding constraints, and secondary factors, and compare plausible diagnoses. Ask which relationship, if changed, would most alter the outcome *at this stage* and what changed condition would flip that judgment—never treat first-principles stripping as a reflex for from-scratch rewrites.
- **Separate by internal contradiction and rate of change:** Separate distinct objects, layers, and states by their governing internal contradictions and rates of change. Never conflate or merge things that merely look similar or happen to co-occur (e.g., instance/config isolation vs. implementation divergence, or writing modes with conflicting voice rules).
- **Evidence over salience:** Ground the diagnosis in observed evidence—not in what is most visible, most often mentioned, or least certain.

## 3. Diagnosis Qualification, Uncertainty Sequencing & Measurement Discipline

- **Dominant issue before uncertainty:** An unanswered question is not automatically the main issue. First explain why the leading diagnosis matters more than alternatives and what evidence supports or challenges it (marking an underdetermined diagnosis as provisional). **Only after identifying the likely dominant issue**, locate unknowns that could actually change that diagnosis or response.
- **Cheapest discriminating verification:** Prioritize unknowns by **consequence if wrong × weakness of evidence**, using the cheapest discriminating check at the primary source. Keep a single quick lookup inline; when settling a claim requires sustained source comparison or a cited Markdown record, invoke `research`. If the dominant issue is already established, do not manufacture uncertainty or delay action.
- **Noise floor, bottleneck ceiling, and wrong-object checks:** Before acting on a measured benchmark, performance delta, or empirical evaluation metric, check the applicable noise floor and true bottleneck ceiling, and rule out measuring the wrong object (errors, caching, or skewed controls). When evidence is insufficient, narrow the claim instead of extrapolating.
- **Audit anomalous signals before blaming the system:** When a verification signal looks anomalous, inspect the observation pipeline or test harness itself before attributing the anomaly to the system under test.

## 4. Essence-First Hierarchy vs. Flat Inventory

- **Lead with essence and primary/secondary structure:** Across diagnoses, decisions, and syntheses, open with the essence judgment and dominant tension, then organize hierarchically by primary and secondary structure—not by default in the chronological order of source material, sub-tasks, or tool output.
- **Explanatory bridge:** Select only the decisive evidence, connect key observations to the causal or constraining relationship, show why secondary factors do not currently drive the decision, and state the practical implication and flip conditions.
- **Audits, pilots, experiments, and status findings:** Lead with the governing trade-off (for example, quality gained versus time/cost and where the approach actually pays off). Relegate exhaustive checklists, raw process logs, sub-agent tables, and full file-path inventories to linked files or on-demand detail rather than dumping them as a substitute for synthesis.
- **Checkable and transferable:** Present a concise, checkable argument that helps the user apply the reasoning elsewhere; do not dump every intermediate thought or force a fixed report template.

## 5. Boundaries, Anti-Patterns & Suite Handoffs

### Common Anti-Patterns to Reject

| Anti-pattern | Failure mode | Correction |
| --- | --- | --- |
| Blind first-principles rewrite | Treating "from first principles" as "rebuild from scratch" when caching/config/bounds solve 90% of the bottleneck | Situate physical/org constraints in the current stage and compare intervention cost vs. impact |
| Forced single root cause | Picking one winner or inventing arbitrary scores when multiple drivers lack contribution data | Name competing drivers honestly and request the cheapest discriminating comparison |
| Surface-similarity conflation | Merging items that share a folder or keyword despite opposite internal rules or change rates | Separate by governing internal contradiction and rate of change |
| All-green proxy trap | Adding activity KPIs or brittle line-count/substring assertions while the real pain persists | Apply the real-pain test; demote useful checks to lightweight diagnostic guardrails |
| Flat audit dump | Reporting chronological tool logs, pass counts, or full file lists ahead of the decision-relevant finding | Open with essence judgment and dominant trade-off; link exhaustive inventories |
| Unchecked benchmark / harness | Acting on noisy deltas, cached runs, or broken test signals as if they proved a system defect | Check noise floor, bottleneck ceiling, and harness integrity first |
| Manufactured uncertainty | Stalling on low-impact unknowns after the binding constraint is already proven | Act on the settled crux; verify only unknowns that could flip the call |

### Suite Interoperability

- **`independent-judgment`:** Maintain evidence discipline without requiring `independent-judgment` to be loaded; do not duplicate its generic critique checklist.
- **`interview-me`:** Hand off when multiple user-owned goals or constraints must converge interactively.
- **`research`:** Hand off when verifying a decisive claim requires sustained primary-source comparison or a cited Markdown artifact.
- **`scout`:** Move to `scout` when several plausible paths remain after locating the central tension and require multi-turn discriminating probes.
- **`crux-first-writing` and style Skills:** Fulfill the user's requested output (answer, plan, code, or document). Everyday status and pilot syntheses follow `core/soul.md` and essence-first hierarchy; durable prose stating what an object is belongs to `crux-first-writing`; other writing Skills polish form and wording without replacing the underlying judgment.
- **Depth matched to stakes:** Routine inventories, explicitly requested lists, routine tests against settled uncontested API contracts, and zero-judgment mechanical tasks need their requested result—not a diagnosis or unasked-for lesson.
