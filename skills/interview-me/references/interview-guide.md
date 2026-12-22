# Interview Guide (Detailed Tactics, Example, Rationalizations & Red Flags)

On-demand reference for `interview-me`. Load when you need concrete phrasing examples, anti-sycophancy tactics, rationalization checks, or red-flag self-audits.

## Why One Question at a Time, With a Guess

**Why one at a time, not a batch:**

- The user can't react to your hypotheses if you bury them in a list.
- Batches encourage skim-reading and surface answers.
- The third question often depends on the answer to the first; asking all at once locks in the wrong framing.
- The user's energy for thinking carefully is finite; spend it one question at a time.

**Why attach a guess:**

- The user reacts faster to a wrong guess than they generate an answer from scratch.
- It commits you to a hypothesis you can be visibly wrong about, which keeps you honest.
- It surfaces *your* assumptions, which is what the interview is meant to expose.

**Mitigating polite agreement:** Stay visibly willing to be wrong, and occasionally guess in a direction you expect the user to push back on.

## Listening for "Want vs. Should Want"

Watch for answers where the user says what a thoughtful answer *sounds like* rather than what they actually want:

- Pattern-matching best-practice talk ("scalable", "clean architecture") without specifics
- Deferring to convention ("the way most apps do it", "the standard approach")
- Phrases like "I should probably…", "I think I'm supposed to…", "good engineering practice says…"
- Buzzwords as goals ("modern", "scalable", "robust") instead of a specific outcome

Probe directly: *"If you didn't have to justify this to anyone, what would you actually want?"*

## Handling Weak Confirmations

The Step 5 gate requires an explicit "yes." None of these count:

- **"Whatever you think is best."** → The user is delegating, meaning they don't have 95% confidence either. Re-ask with two concrete options framed as a choice.
- **"Sounds good."** → Ambiguous. Ask: "Anything you'd refine?" Silence isn't confirmation.
- **"Sure, let's go."** → Often a polite exit, not an endorsement. Same follow-up.
- **Silence followed by "okay let's start."** → The user gave up on the interview rather than converging. Stop and ask whether you've missed something.

## Example: Before and After

**Without `interview-me`:**

```
User:  build me a dashboard for our metrics
Agent: <starts proposing chart libraries and layouts>
```

The agent silently assumed who it's for, what metrics matter, what "for our team" means, and what success looks like.

**With `interview-me`:**

```
User: build me a dashboard for our metrics

Agent:
HYPOTHESIS: You want a way to answer "how are we doing?" in standup, and "dashboard" was the convention that came to mind because that's the conventional answer.
CONFIDENCE: ~30% — missing: who it's for, what "metrics" are, and what success looks like

Q:     When you say "how are we doing?", who's asking — you alone, the engineering team in standup, or up the chain (e.g., your manager, an exec, a board)?
GUESS: engineering team in standup, because "we" usually scopes that way and standups are where this question gets asked. If it's for execs the metrics and the framing change a lot.

User: It's actually for me. I keep losing track of which experiments are running and what their early signal looks like.

Agent:
Updated read: not a team dashboard at all. It's a personal experiment tracker. Confidence: ~60% — still missing: what "early signal" means and what done looks like.

Q:     Is the gap that you don't know which experiments exist, or that you can't see their results in one place?
GUESS: the second one. You have a list of experiments somewhere, but their results live in five different tools, and reconciling them by hand is what you're tired of.

User: First one actually. I literally don't have a list. They're spread across different docs.

Agent: <continues>
```

Two questions in, the actual ask turned out to be "a list," not "a dashboard." Different artifact, scope, and work.

## Interaction with Other Skills

After Step 6 ends the confirmation turn, follow whatever the user chooses next—direct implementation, saving a note, stopping, or invoking a downstream skill—and frame any handoff in terms of the confirmed intent (never the original underspecified ask):

- **`scout`**: downstream or companion when the confirmed intent still sits inside a foggy problem space needing multi-turn exploration and scope narrowing (pass confirmed intent as `Destination` and `Out of scope`).
- **`research`**: orthogonal or downstream when primary-source facts, APIs, or external tools need verification and cited findings.
- **`prototype` *(optional external skill)***: downstream when an open UI or state-feel question remains (if not installed locally, build a minimal throwaway probe directly).
- **`grilling` *(optional external skill)***: opposite end of the timeline—relentlessly stress-tests an already-drafted plan or decision (if not installed locally, challenge the draft plan's assumptions directly).

## Common Rationalizations

| Rationalization | Reality |
|---|---|
| "The ask is clear enough" | If you can't write the user's desired outcome in one sentence right now, the ask isn't clear. Run Step 1 before deciding. |
| "Asking too many questions wastes their time" | 4–6 targeted questions cost little; building the wrong thing costs enormously, and the user pays that cost. |
| "I'll figure it out as I build" | Switching costs after code exists are 10x what they are now. Discovery during implementation is rework. |
| "They said 'whatever you think,' so I should just decide" | "Whatever you think" is delegation, not decision. Re-ask with two concrete options as a choice. |
| "I should give them several options to pick from" | Options work when the user knows what they want and is choosing trade-offs. Listing options widens the search; asking narrows it. |
| "If I attach my guess, I'm leading them" | Leading is the point—reacting is faster than generating from scratch. Mitigate sycophancy by staying visibly willing to be wrong. |
| "We've talked enough, I get it" | Test it: can you predict their reaction to the next three questions? If not, you don't get it yet. |
| "The user said yes, we're done" | A yes after a vague restate or open-ended "sounds good" is hollow. Restate concretely and re-confirm. |

## Red Flags

- Three or more questions in a single message (batching, not interviewing)
- A question without your hypothesis attached (surveying, not committing)
- Accepting "whatever you think is best" as a terminal answer
- Producing a spec, plan, or task list before the user explicitly confirms your restate
- Invoking tools or starting downstream work immediately upon confirmation instead of stopping the turn
- Asking "what would be best practice?" instead of "what do you actually want?"
- Accepting sophistication-signaling answers ("scalable", "clean", "modern") without probing what they actually want
- Three or more rounds without confidence visibly rising (wrong questions—step back and reframe)
- A confidence number below ~70% with no one-line missing-info reason attached
- Saving the intent doc before the user explicitly confirms
- Skipping the "Out of scope" line in the restate
