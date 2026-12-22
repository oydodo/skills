---
name: interview-me
description: "Interview the user one question at a time to clarify their actual goal only when a critical requirement is missing or the user explicitly asks for an interview. Skip when critiquing or stress-testing an already-defined plan."
---

# Interview Me

Close the gap between what the user asked for and what they actually want *before* any plan, spec, or code locks in the wrong direction.

## When to Use

Apply when:
- Critical intent is missing: **who** it's for, **why** now, what **success** looks like, or the binding **constraint**
- The ask is conventional rather than specific ("build me a dashboard", "make it faster"), or you're tempted to start on unstated assumptions
- Two reasonable values are in tension (simplicity vs. flexibility, cost vs. speed) with no stated priority
- The user explicitly asks for an interview ("interview me", "help me clarify what I actually want")

**Skip when:**
- The ask is unambiguous, mechanical (renames, formats, moves), or a pure lookup ("how does X work?")
- The user wants to critique or stress-test an already-defined plan—hand off to an installed `grilling` skill or stress-test directly
- The user explicitly chose speed over verification, or you already pass the ≥95% stop test below
- **Non-interactive context (HARD CONSTRAINT):** Never run in CI, scheduled jobs, `/loop`, or autonomous loops—flag underspecified intent as a blocker instead of guessing

## 6-Step Process

1. **Hypothesize with confidence:** Before asking, state a one-sentence `HYPOTHESIS:` and honest `CONFIDENCE: ~X%` (0–100%). If you wrote a high number but can't predict the user's reactions to the next three questions, the number is wrong. Whenever confidence is below ~70%, append a one-line gap reason (`— missing: ...`).
2. **Ask ONE question at a time with a guess:**
   ```
   Q: <one focused question>
   GUESS: <your hypothesis + brief reasoning>
   ```
   Wait for the user's reaction before asking the next question. Never batch questions; stay visibly willing to be wrong to avoid polite agreement. If only one critical gap remains, ask that single guessed question per Steps 1–2 and stop as soon as the user confirms.
3. **Probe "want vs. should want":** When the user answers with buzzwords, best-practice tropes ("scalable", "clean", "modern"), or conventions ("I should probably…"), ask: *"If you didn't have to justify this to anyone, what would you actually want?"*
4. **Restate tightly (5–8 lines):** Once confident, write back in the user's own words: `Outcome`, `User`, `Why now`, `Success`, `Constraint`, and **`Out of scope`** (non-negotiable), ending with `Yes / no / refine?`.
5. **Confirm — explicit yes only:** Do **not** accept "Whatever you think is best" (re-ask with two concrete options), "Sounds good" / "Sure, let's go" (ask "Anything you'd refine?"), or silence + "okay let's start" (ask what you missed). Fold corrections and restate until explicit yes.
6. **Terminal Turn & Stop Rule (CRITICAL):** On explicit yes:
   - Deliver the confirmed Statement of Intent (the sole deliverable; save to `docs/notes/YYYY-MM-DD-<slug>.md` **only** if the user asks/confirms).
   - Offer downstream paths (`docs/notes/YYYY-MM-DD-<slug>.md`, `scout`, `research`, optional installed `prototype` or `grilling`—or direct execution).
   - **STOP YOUR TURN IMMEDIATELY.** Do NOT invoke tools or start downstream work in this turn.

## 95% Confidence Stop & Handoff

- **Stop test:** *Can I predict the user's reaction to the next three questions I would ask?* Yes → move to Step 4. Floor: if several rounds pass without rising predictability, stop and tell the user something foundational is missing and ask to step back.
- **Next-turn handoffs:** Only after Step 6 ends the turn, follow the user's next choice using the confirmed intent (not the original underspecified ask): `scout` for remaining foggy exploration, `research` for primary-source verification, optional `prototype`/`grilling` (or direct probe/critique), saving the note, or direct implementation.

## Verification & References

Before closing: first turn stated `HYPOTHESIS` + `CONFIDENCE` (with <70% gap reason); questions asked one at a time with `GUESS`; buzzword/convention answers probed; restate included `Out of scope`; user gave explicit yes; stop point met 3-question predictability; confirmation turn stopped immediately with zero tools/downstream execution.

For worked example, common rationalizations, red flags, and phrasing tactics, see `references/interview-guide.md`. For evaluation cases, see `references/evaluation.md`. Adapted from `addyosmani/agent-skills@aeac41d` `interview-me` (MIT; see `LICENSE`).
