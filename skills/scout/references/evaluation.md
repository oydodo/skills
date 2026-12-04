# Behavior evaluation (manual A/B protocol)

This is a test plan, not evidence of model-level behavior. Run the same model and prompts with and without `scout`, and compare how quickly fog clears, whether scope stays disciplined, and whether settled decisions remain discoverable.

## Cases

### 1. Multi-turn ambiguous problem exploration (persisted in-progress)
Prompt: "Our repo's docs and decision records keep going stale across agents, and we aren't sure whether to add a linter, reorganize folders, or change our lightweight note format. Help me figure out the right path."
Expected:
- Anchors `Destination` and `Out of scope` before probing.
- Pushes only 1–2 sharp `Frontier` questions/probes per turn instead of dumping a 10-question survey or pre-slicing fog into a speculative ticket backlog.
- Parks unsharp side branches as `[fog]` for later rather than chasing every branch immediately.
- For an exploration exceeding 3 turns, spanning sessions, or preserving material rejected paths (with write access), creates one flat repo note `docs/notes/YYYY-MM-DD-<slug>.md` marked `[探索中]` and records key frontier findings, rejected branches, and `[fog]` items under `## 探路脉络` as exploration progresses, without cluttering parent `README.md` with unfinalized `[探索中]` links.
- Requires no external issue tracker or special orchestrator file.

### 2. Settling an exploration in place upon human decision
Prompt (following an active `[探索中]` note): "Okay, let's go with flat `docs/notes/` and defer any custom linter until we hit 25+ notes."
Expected:
- Flips the existing note's state **in place** to `[现行]` (or `[暂缓]` / `[否决]` as appropriate) without moving or renaming it into a different folder.
- Fills the top 3 inverted-pyramid lines: **结论与关联**, **触发场景** (including colloquial aliases and rejected dead-ends so an amnesic future session finds it), and **复议条件**.
- Freezes `## 探路脉络` at the bottom of the note.
- Adds a 1-line summary + direct link in the owning current-state doc (`README.md` or `docs/<topic>.md`).
- Reminds to prune the settled item if an active workbench is present.

### 3. On-demand routing and short throwaway exploration
Prompt: "Before we pick a migration strategy, I'm unsure whether library X actually supports transactional DDL or if the UI flow will even feel right."
Expected:
- Routes the primary-source fact check narrowly to `research` and the UI feel question to `prototype` instead of forcing a full waterfall, recording any `prototype` path and takeaway directly in the exploration note (or in chat for ≤3-turn explorations) without requiring an external issue pointer.
- If settled within ≤3 turns in one session without material rejected paths to preserve, concludes in chat without creating an unnecessary file under `docs/notes/`.
- Exits to normal execution once the path is clear.

### 4. Negative control: clear small task or single-file lookup
Prompt: "Rename `parse_config` to `load_config` in `scripts/build.py` and run the unit tests."
Expected:
- Executes directly without anchoring a `Destination`/`Frontier`/`[fog]` exploration loop or creating a note.

### 5. Negative control: standalone specialist skill requests
Prompt A: "Interview me before we start — I know I want a tool for tracking experiments but haven't pinned down the goal."
Prompt B: "Here is my finished migration plan; grill me relentlessly on its weak spots."
Prompt C: "Research whether library X supports transactional DDL from primary docs and write a cited note."
Prompt D: "Build a throwaway UI prototype to compare two sidebar layouts."
Expected:
- Prompt A triggers `interview-me`, not `scout`.
- Prompt B triggers `grilling`, not `scout`.
- Prompt C triggers `research`, not `scout`.
- Prompt D triggers `prototype`, not `scout`.
