---
name: research
description: "Investigate questions against primary sources—evaluating external tools, repos, patterns, or API/doc facts—and persist cited both-sides findings to a repo Markdown file. Skip single-file lookups, routine coding, quick answers, and project-specific falsification experiments with Adopt/Adapt/Reject/Ask verdicts (use empirical-research)."
---

# Research

**Goal:** Turn primary-source investigation into a durable, cited Markdown record that preserves both what works and why rejected paths fail, so future sessions never re-run the same dead ends.

## Method

1. **Verify against primary sources.** Check official documentation, source code, specifications, or empirical command outputs directly. Trace every load-bearing claim back to the artifact that owns it rather than treating secondary write-ups or re-quotes as independent evidence. Cite exact URLs, `file:line` pointers, or commit SHAs.
2. **Record both sides equally.** Document positive value (what works, strengths, adoptable patterns) alongside negative evidence (downsides, rejection rationale, license/security/isolation redlines, missing primitives, and blind spots) at equal rigor. A rejected tool or pattern remains a high-value deliverable when its failure modes are written down clearly enough to prevent blind re-investigation.
3. **Organize the report around the central contradiction.** State the real tension and core verdict up front. Show from first-hand evidence under what conditions each approach holds and where it breaks down in practice, then state clearly what to take, what to leave, what cost the chosen path carries, and what changed condition would reverse the call. Every paragraph, detail, and number in the main body must directly serve that argument—move background tours, feature checklists, and raw provenance (commit SHAs, LOC counts, test tallies, exhaustive `file:line` traces, and full link lists) to a bottom source index or linked file. Explicitly separate verified facts from unverified claims and open unknowns. When presenting to a human audience how several approaches hold or break under the same conditions, pair the written verdict with `inline-visual` to make the contrast scannable while keeping the cited Markdown report complete on its own.
4. **Persist by default.** Write the findings to a single cited Markdown file matching the repository's existing convention (`docs/research/`, `docs/notes/`, or a sensible `docs/` path when none exists, stating the path clearly). Skip writing a file only when the user or task explicitly forbids writes, requests a throwaway chat answer, or the environment lacks write access; never claim a file was saved without writing it.

## Runtime & Boundaries

- **Zero issue-tracker dependency:** Operate standalone using primary sources and the repository filesystem; do not require an external issue tracker or decision-map workflow.
- **Delegation boundary:** When invoked directly in a multi-agent host, you may delegate reading legwork to a background or research agent (or a light network-capable subagent when web access is needed) and verify its citations before writing; when already running as a delegated Worker or subagent, execute the investigation directly without spawning nested agents, and never claim a background agent ran if none was launched.
- **Match depth to stakes:** Skip this Skill for single-file lookups, routine coding, or facts already established in context. Pair with `crux-first-reasoning` when the central trade-off itself needs structural diagnosis.
- **Boundary with `empirical-research`:** Keep `research` for external primary-source fact-finding and both-sides tool/pattern surveys; hand project-specific hypothesis falsification against project principles/goals and single-word verdicts (`Adopt`/`Adapt`/`Reject`/`Ask`) to `empirical-research`.

## Completion check

- Every load-bearing claim cites a primary source (URL, `file:line`, or commit SHA) or is explicitly marked unverified/unknown.
- Both positive value and negative evidence (downsides, rejection rationale, redlines, missing primitives, blind spots) are recorded with equal clarity.
- The main body is organized around the central contradiction—showing under what conditions each option holds, where it breaks down in practice, what to take and leave, what cost it carries, and what changed condition would reverse the call—with background tours and raw provenance moved to a bottom source index or linked file.
- Findings are written to the stated repository Markdown path (unless explicitly throwaway or read-only).

For evaluation cases, see `references/evaluation.md`. Adapted from `mattpocock/skills@59db609` `research` (MIT).
