# Lightweight Single-Change Blinded Check

On-demand verification protocol for `evolve-agent-rules` F4 high-reach control-plane edits (or an explicitly requested Light Path check). Run **only when explicitly authorized by the user**; never run silently or fabricate results.

## Write Boundary

- Keep the target repository's working tree and `.git` metadata **strictly read-only** during the check.
- Execute `before` and `after` arms only inside **independent disposable clones** (or worktrees backed by a disposable clone—never linked worktrees sharing the target repo's `.git` metadata) and discard them after scoring.
- Applying the candidate edit to the target repository remains gated on explicit human approval at the Human Decision Gate (F5 / L4).

## Protocol

1. **Pre-register the pass bar upfront.** Before running either arm, write down the concrete win condition: the `after` arm must clearly fix or improve the motivating failure scenario(s) with **zero regression on any Negative Control**.
2. **Build a de-exam task set.** Select **1–2 real failure scenarios** that triggered the control-plane change plus **≥1 Negative Control** (an unrelated simple/routine or adjacent out-of-scope task where the edited rule must NOT fire or over-correct). Strip cue words (`eval`, `test`, `judge`, `rubric`) from all prompts to avoid observer bias.
3. **Run isolated `before` vs `after` arms on the same model.** Use clean commits differing **only** in the candidate control-plane change inside independent disposable clones, executing **1–2 isolated runs per arm** on the **same model**.
4. **Audit real transcripts & host context for leakage.** Inspect both host-injected context (global/project rules, hooks, system prompts) and actual execution transcripts/tool traces to verify which files were truly read and check for cross-arm leakage or unblinding. **Exclude any leaked, contaminated, or unblinded run**—rerun cleanly or record **`inconclusive`** (never pass or reject from contaminated runs).
5. **Score blindly with a cross-provider judge.** Strip branch names, commit SHAs, and identifying comments, then score blinded outputs/diffs using an independent **cross-provider judge model**.

## Verdict & Honesty Gate

Record one verbatim verdict on the Human Decision Gate brief:

- **`pass`**: Valid, uncontaminated evidence meets the pre-registered net-win bar with zero Negative Control regression.
- **`reject`**: Valid, uncontaminated evidence fails the net-win bar **or** regresses on any Negative Control (recommend reverting / not merging).
- **`inconclusive`**: Contaminated, unblinded, or insufficient runs without a clean rerun (do not merge on contaminated ties).
- **`unverified`**: Explicit user authorization is pending, or the host lacks isolated disposable execution, cross-provider blind judging, or real execution transcripts. Never imply a check ran when any of these are missing.
