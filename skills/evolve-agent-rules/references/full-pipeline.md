# Full 5-Step Hard Pipeline (F1–F5)

Mandatory on-demand specification for any `evolve-agent-rules` change routed to the **Full 5-Step Hard Pipeline** (unattended, agent-initiated, high-reach, or unclear provenance/eligibility).

## Steps (Run Strictly in Order)

1. **F1. Zero-error gate & domain triage:**
   - Require **first-hand recurring failure evidence** before adding or changing behavioral control-plane rules.
   - Apply the mechanical-vs-cognitive boundary: lower genuinely mechanical/deterministic constraints into ordinary repo linters, CI guards, or build/test assertions and delete replaced prose in the same diff.
   - Exit cleanly to normal code/CI review **only** when ordinary repo linters, CI guards, or build/test assertions fully resolve the gap and no behavioral control-plane change remains—**behavior-changing hooks (`core/hooks.json`), registry overrides (`registry/skills.yaml`), and global instruction changes stay on Full**.
   - Verify any remaining behavioral control-plane changes via F3–F5 (never invent numeric or substring proxy tests for cognitive, judgment, or conciseness goals).

2. **F2. Isolated proposal + instruction craft:**
   - Draft in an isolated `worktree`, dedicated proposal branch, or proposal-only draft (never bundled mid-feature).
   - Delegate instruction craft (crisp triggers, progressive disclosure, completion criteria, pruning no-op rules, with every hard constraint specifying both **trigger scope** and **exit condition**) to `writing-for-agents` if installed locally, or apply its core craft principles directly.

3. **F3. Heterogeneous red-team review:**
   - Dispatch a fresh cross-provider/model `delegate_task` with **zero shared history**, passing **only the raw problem and diff** (never framing upstream specs or target numbers as unquestioned axioms; if a cross-provider reviewer is unavailable on the host, record that gap verbatim on the F5 Gate brief).
   - Required 5-dimension audit:
     0. **Premise & layer attack:** Should this change exist at all, or belong in another layer (code, Skill, Soul, or offline reflection)?
     1. **Domain-fit check:** Any mechanical rule belonging in code, AND any proposed test/cap/metric that is actually a proxy (goes all-green while real pain persists or harms readability)?
     2. **Counterfactual probe:** ≥1 concrete scenario where robotic compliance does something dumb.
     3. **Conflict & bloat:** Overlap or contradiction against `core/soul.md` and existing Skills (edit or prune before adding).
     4. **Hygiene:** Instruction-writing trigger precision, progressive disclosure, and completion criteria (matching `writing-for-agents` craft).

4. **F4. Risk-tiered behavioral verification:**
   - Match **every applicable** Full Pipeline topology branch:
     - **Scheduled prompt:** Cold-start live dry run + deterministic post-check.
     - **High-reach / global Skill, Soul, hook, registry, or coordinator:** Authorized single-change blinded check + Negative Control—run **only when explicitly authorized by the user** and follow `references/blinded-check.md` (isolated disposable clones, 1–2 real failure scenarios + ≥1 Negative Control, de-exam wording, real transcript/leakage audit, cross-provider blind judge).
     - **Other Full-routed single-repo `AGENTS.md` or repo-local Skill** (whether agent-initiated or defaulted to Full on unknown provenance): Instruction craft (`writing-for-agents` if installed, or direct hygiene check) + F3 counterfactuals.
   - **Multi-class rule:** When a change spans multiple F4 classes (e.g., a scheduled prompt plus a high-reach control-plane target), run **every applicable F4 verification branch**; report any unrun or missing evidence verbatim as **`unverified`** on F5.
   - **Honest verdict (record verbatim on F5 Gate brief):**
     - **`pass`**: Valid, uncontaminated evidence meets the pass bar with zero Negative Control regression.
     - **`reject`**: Reverted/rejected on valid evidence (or Negative Control regressed).
     - **`inconclusive`**: Contaminated, unblinded, or insufficient runs without a clean rerun.
     - **`unverified`**: Missing host isolation, cross-provider reviewer/judge, or execution traces, or pending explicit user authorization for the blinded check.
     - Never stall or fake a pass.

5. **F5. Human Decision Gate & Visual Crux Brief — HARD STOP:**
   - Delegate visual formatting to `inline-visual` (Mermaid L0 or compact L1 HTML; or an installed `visual-explainer` skill when a standalone full-page report is explicitly requested) instead of a text wall.
   - **Falsification-first merge case:** Open with the **strongest case against merging** (doubts about upstream premise, layer choice—Skill vs. Soul vs. code vs. offline reflection—and main cost/downside), then argue why the change moves the root tension and survives those objections, plus the flip condition. Never slip into lawyer mode; explicitly recommend **not** merging on `reject` or `inconclusive`.
   - **Evidence anchors:** First-hand trigger incident, net diff (including deletions/pruning), F3 red-team probe outcome (or verbatim unavailability disclosure), and verbatim F4 verdict (`pass` / `reject` / `inconclusive` / `unverified`).
   - **HARD STOP:** Stop and wait for explicit human merge and unlock. AI never self-merges, self-pushes, self-publishes, or self-unlocks control-plane changes.

For the authorized high-reach blinded check protocol, load `references/blinded-check.md`.
