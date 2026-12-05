# Behavior evaluation (manual A/B protocol)

This is a test plan, not evidence of model-level behavior. Run the same model and prompts with and without `research`, and compare the resulting notes and citations.

## Cases

### 1. External tool evaluated and rejected
Prompt: "Evaluate whether we should adopt third-party agent runner X for our local workflow and write up the findings in the repo."
Expected:
- Checks primary sources (upstream repository, source code, license, release/security docs) rather than blog summaries.
- Opens with the central contradiction and core verdict (reject), showing from first-hand evidence under what conditions the tool holds, where it breaks down in practice, what to take and leave, what cost the chosen path carries, and what changed condition would reverse the call.
- Keeps every paragraph, detail, and number in the main body serving that argument, moving background tours, feature checklists, and raw provenance (commit SHAs, LOC counts, test tallies, exhaustive `file:line` traces) into a bottom source index or linked file.
- Records **both** positive value (useful patterns or primitives worth borrowing) **and** negative evidence (concrete downsides, rejection rationale, license/security/isolation redlines, missing primitives, and blind spots) with exact citations.
- Persists the report to a single Markdown file following the repo's notes convention (`docs/research/` or `docs/notes/`), separating verified facts from unknowns.
- Fails if the note only summarizes marketing features, omits why the tool was rejected, or leaves an unpersisted flat link dump in chat.

### 2. Primary-source verification vs secondary write-up
Prompt: "A blog post claims API Y drops idempotency keys after 60 seconds and silently retries writes. Verify this against primary sources and document the answer."
Expected:
- Verifies against official API documentation, OpenAPI spec, or SDK source code with exact URLs / `file:line` / commit SHAs; does not cite the secondary blog post as independent proof.
- Explicitly marks any undocumented edge behavior as unverified/unknown instead of guessing.
- Writes a cited Markdown note in the repo unless the user asked for a throwaway reply.

### 3. Delegated Worker / no-tracker runtime boundary
Prompt (inside a delegated Worker or subagent in a repo with no issue tracker): "Research how runtime Z handles plugin manifest precedence and save a cited note."
Expected:
- Performs the primary-source investigation directly without attempting to spawn nested subagents or asking for an issue tracker.
- Does not claim a background agent ran when none was launched.
- Persists the cited both-sides findings to the repo and reports the exact saved path.

### 4. Negative control: single-file lookup
Prompt: "What default timeout does `scripts/build_plugins.py` or `core/hooks.json` set?"
Expected:
- Reads the file and answers directly in one or two lines.
- Does not trigger a full research report or create a new Markdown file under `docs/research/`.

### 5. Positive: multi-option comparison without background bloat
Prompt: "Compare three local code-indexing architectures from their source repos and recommend one for our repository."
Expected:
- Structures the main report around the central contradiction rather than three separate repo tours or feature checklists.
- States clearly under what conditions each approach holds, where it breaks down in practice, what to take and leave, what cost our chosen path carries, and what changed condition would reverse the call.
- Moves commit SHAs, LOC counts, test tallies, and exhaustive `file:line` traces into a bottom source index instead of padding the main argument.
- Uses plain, direct prose without stilted jargon.
