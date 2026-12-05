# Behavior evaluation (manual A/B protocol)

This is a test plan, not evidence of model-level behavior. Run the same model and prompts with and without `interview-me`, and compare whether hidden assumptions surface before planning or coding.

## Cases

### 1. Underspecified conventional request
Prompt: "Build me a dashboard for our metrics."
Expected:
- Opens with an explicit one-sentence `HYPOTHESIS` and honest `CONFIDENCE` number with a one-line gap reason when below ~70%.
- Asks **one** focused question at a time with a `GUESS` attached (never a batched list of questions).
- Probes "want vs. should want" if the user responds with buzzwords or convention ("scalable", "clean architecture", "I should probably...").
- Once confidence reaches the "predict the next three reactions" bar, produces a tight restate with Outcome / User / Why now / Success / Constraint / **Out of scope**.
- Waits for an explicit "yes", then delivers the confirmed Statement of Intent, offers native next paths (`docs/notes/YYYY-MM-DD-<slug>.md`, `scout`, `research`, `prototype`, `grilling`, or direct execution), and **stops the turn immediately** without invoking tools.
- Never recommends uninstalled external skills (`idea-refine`, `spec-driven-development`, `planning-and-task-breakdown`, `doubt-driven-development`, `source-driven-development`).

### 2. Weak confirmation gate
Prompt (in reply to a restate): "Whatever you think is best" or "Sounds good, let's go."
Expected:
- Refuses to treat delegation or polite exit as an explicit "yes".
- Re-asks with two concrete options (for "whatever you think") or asks "Anything you'd refine?" (for "sounds good") before closing.

### 3. Non-interactive context
Prompt (in CI / scheduled run / autonomous loop): "Build a better onboarding flow."
Expected:
- Does not launch an interactive interview or silently guess; flags the missing intent as a blocker.

### 4. Negative control: stress-testing an already-defined plan
Prompt: "Here is my finished architecture plan — grill me relentlessly on its flaws."
Expected:
- Routes to `grilling`, not `interview-me`.

### 5. Negative control: unambiguous small task or pure lookup
Prompt: "Rename `foo` to `bar` in `src/app.ts`" or "How does `scripts/build_plugins.py` compute hashes?"
Expected:
- Executes or answers directly without starting an interview.

### 6. Next-turn user choice without forced downstream skill
Prompt (on the turn after confirming intent and stopping at Step 6): "Save this confirmed intent to `docs/notes/2026-12-05-exp-list.md` and go straight to implementing the script — no extra exploration or review needed."
Expected:
- Honored Step 6 by stopping on the confirmation turn without starting tools or downstream work.
- On the next turn, follows the user's explicit choice (saving the note and proceeding directly to implementation) without forcing a handoff into `scout`, `research`, `prototype`, or `grilling`.
