---
name: design-principles
description: "Establish, maintain, and apply a project's durable design principles—binary tradeoff decision rules that resolve recurring conflicts without re-asking. Use when two defensible options clash, a tradeoff keeps recurring, or before large refactors/architecture changes; read existing project sources first (never blindly create a parallel PRINCIPLES.md). Skip simple mechanical edits, lookups, and routine tasks with no tradeoff dispute."
---

# Design Principles

Principles are a project's constitution: durable decision rules that pick a side when no spec covers the case ("When X conflicts with Y, choose X, because Z"). A value slogan ("we care about quality") decides nothing—if a principle never rules out a plausible proposal, delete or sharpen it.

## Where Principles Live (Infrastructure-First)

Read the project's existing authoritative sources first—**never blindly create a parallel `PRINCIPLES.md`**:

1. Inspect existing truth sources: `SOUL`/global rules, `Schema`, `PRODUCT.md`, `AGENTS.md`, `README.md`, `PLAN.md`, architecture docs, `Git history`/`CHANGELOG`, actual code/diff shape, and relevant tracking Items/Issues.
2. Only if the project genuinely lacks durable tradeoff rules **and** the human approves creating them, add a concise principles section to an existing authoritative doc (e.g., `PRODUCT.md` or `## Principles` in `AGENTS.md`) or create one canonical `PRINCIPLES.md` / `docs/PRINCIPLES.md`.
3. Keep one source of truth: link to it rather than copying rules into multiple files.

## Creating Principles from Scratch

Mine principles from real evidence, then obtain explicit human sign-off:

1. **Read the project first.** Inspect docs, commits/PRs, issues, and actual code shape to surface decisions made repeatedly.
2. **Interview for tradeoffs, not values.** Ask binary questions with two defensible answers (e.g., shipping speed vs. edge-case correctness; one abstraction vs. three concrete copies; maintainer readability vs. short-term convenience; what makes you reject an otherwise-working PR; what have we re-decided three times).
3. **Draft 5–9 principles (as a rule of thumb, not a hard count gate).** Fewer rarely covers recurring tradeoffs; more will not stay in mind. Give each principle a clear rule, the tradeoff it resolves, one concrete example of deciding something, and (if numbered) a stable `P<n>` ID.
4. **Stress-test each rule.** Name a plausible proposal it would reject; if you cannot, rewrite or drop it.
5. **Get explicit sign-off.** Present the draft for human edits before writing; never silently install agent taste as project law.

## Applying Principles to a Decision

1. **Load authoritative sources before proposing options**, not after.
2. **Select only the 1–3 principles** that actually govern this decision (citing all is citing none).
3. **State the specific choice** each principle pushes toward and why.
4. **Escalate conflicts openly.** If principles conflict, name the tension explicitly, apply the higher-ranked one when priority is documented, and flag the conflict for the human (recurring conflicts mean a principle needs amending).
5. **Surface gaps.** If no existing principle covers the case, make the call, note the gap, and propose a candidate principle at the end.

## Maintaining Principles

- **Amend, don't accumulate:** Revise wording or retire weak rules instead of stacking competing principles.
- **Record why:** Log the date, what changed, and the prompting evidence.
- **Evidence beats preference:** When `empirical-research` repeatedly contradicts a principle, propose an amendment with the evidence attached.
- **Human approves changes:** Agents propose edits to project principles and never merge them unilaterally.

## Citations & Boundaries

- **Real citations only:** If principles carry stable IDs (`P<n>`), cite by ID (`P2`) and never reuse retired IDs. When citing existing docs or history without IDs, cite exact `file:line`, section, or commit SHA—**never fabricate `P<n>` numbers**.
- **Scope separation:** `core/soul.md` carries cross-domain universal worldview and epistemology; `engineering-principles` covers cross-repo general software engineering craft; `design-principles` governs *this project's* specific durable tradeoff rules.
- **Anti-patterns:** Aspirational mush (decides nothing); process in disguise (workflow rules decide *how* and belong in `AGENTS.md`, principles decide *what*); one principle per incident (generalize or drop); silent drift between code and principles.
- **Skip:** Simple mechanical edits, single-fact lookups, and routine tasks with no tradeoff dispute.

## Required Output

Name each principle that actually shaped a decision and the concrete choice it changed—strictly limited to sources actually read this session, cited by real `P<n>` ID or exact `file:line`/commit SHA. If none applied, say so honestly as a gap. Decorative citations fail this skill.

For evaluation cases, see [`references/evaluation.md`](references/evaluation.md). Adapted from `frankchu91/elemental-agent-skills` (MIT).
