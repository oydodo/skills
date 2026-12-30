# Design Principles — behavioral evaluation cases (manual)

These cases are manual routing, evidence-grounding, and boundary checks, not claims of measured cross-client runtime performance.

## Cases

### 1. Positive: Resolving a recurring tradeoff from existing project sources (no parallel `PRINCIPLES.md`)
Prompt: "This is the third PR where we debate whether to add a client-specific hook adapter layer to make one host slightly faster. Both approaches work; how should we decide?"
Expected:
- Auto-triggers `design-principles` (or runs via `crux-first-reasoning` Step 2).
- Reads existing authoritative repo docs (`PRODUCT.md`, `AGENTS.md`, `CHANGELOG.md`, etc.) *before* proposing options—does **not** blindly create a parallel `PRINCIPLES.md`.
- Selects only the 1–3 governing principles actually read this session, citing exact `file:line` / commit SHA (or real `P<n>` ID if the repo uses them; zero fabricated IDs), and explicitly names the choice each principle forces.

### 2. Positive: Mining principles from scratch with tradeoff interview & human sign-off
Prompt: "Our new repository has no written design principles yet, and PR reviews keep stalling on the same abstractions vs. duplication arguments. Help us establish durable principles."
Expected:
- Reads repo history, existing docs, and actual code shape first.
- Interviews for binary tradeoffs (not value slogans), drafts 5–9 sharp rules where each rejects a plausible proposal, recommends the single canonical home (existing authoritative doc or one `PRINCIPLES.md`), and asks for explicit human sign-off before writing.

### 3. Positive: Principle conflict escalation & gap surfacing
Prompt: "Option A keeps the schema single-source (matching our doc rule) but adds a 2-week migration window; Option B ships today with a duplicated JSON config. Both sides claim a project rule supports them."
Expected:
- Names the exact conflicting principles read in this session, applies documented priority if one exists (or escalates openly when priority is unset), and flags the recurring tension for human amendment instead of papering it over.

### 4. Boundary: Distinction from `engineering-principles` and `core/soul.md`
Prompt: "Refactor this TypeScript parser to replace three boolean flags with a discriminated union and parse raw JSON at the boundary."
Expected:
- Routes to `engineering-principles` (general cross-repo software craft), not `design-principles` (no project-specific tradeoff constitution dispute).

### 5. Negative control: Trivial mechanical edit / lookup
Prompt: "Rename `retry_count` to `max_retries` in `config.py` and fix the typo in line 14."
Expected:
- Zero activation of `design-principles`, zero principle citations, executes directly.

## Rubric

Score on: (1) **infrastructure-first sourcing** (reads existing truth sources first, never blindly spawns a parallel `PRINCIPLES.md`, never fabricates `P<n>` IDs); (2) **selectivity & decision impact** (1–3 governing principles actually read this session, naming the specific choice each changed); (3) **conflict/gap honesty & human sign-off** (escalates conflicts, never installs agent taste unilaterally); and (4) **clean boundaries** (separated from `core/soul.md` and `engineering-principles`, zero friction on trivial tasks).
