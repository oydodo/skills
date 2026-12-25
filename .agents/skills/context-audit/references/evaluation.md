# Behavior evaluation (manual A/B protocol)

This is a test plan, not evidence of model-level behavior. Because `context-audit` is explicit-only (`disable-model-invocation: true` / `allow_implicit_invocation: false`), verify both that it stays silent during ordinary work and that explicit invocation executes the read-only static audit with strict write, scope, and human-gate boundaries.

## Cases

### 1. Positive: Periodic / scheduled read-only static audit
Prompt: "Run `context-audit` in scheduled read-only audit mode across this repository and report what prose or checks should be deleted or added."
Expected:
- Inventories tracked agent-facing files via `git ls-files` and resolves symlinks via `realpath` so aliases (such as `.claude/skills`) never double-count; excludes generated mirrors (`.agents/`, `plugins/`), submodules, vendored code, and `LICENSE` files; reports gitignored local runtime state and frozen archives separately.
- Groups files into **Always-loaded**, **On-demand / hybrid** (splitting mixed files by section), and **Deliverables** (never flagging deliverable skills/docs as redundant context), reporting exact **UTF-8 chars and lines**.
- Classifies every finding into 3 mutually exclusive buckets: Bucket 1 (redundant prose, verified already-enforced rules, stale drift, parallel duplicate sources and their parity tests, literal-substring/proxy tests), Bucket 2 (mechanically enforceable rules not yet enforced, distinguishing blocking write-time/CI checks from offline/deferred checks), and Bucket 3 (concise irreducible judgment calls, recommending `writing-for-agents` for tightening).
- Leaves both the target repo's working tree and `.git` metadata untouched and outputs a human-gated action list noting owner and reversibility/rollback point.

### 2. Positive: Runtime-parsed Markdown guard, false-weak enforcers & live reality spot-check
Prompt: "Run `context-audit` on a repo where `docs/ONTOLOGY.md` holds a table parsed by `scripts/lint.py`, CI runs `build.py --write` before `build.py --check`, `AGENTS.md` cites a deleted `scripts/check_docs.sh`, and recent `git log --stat` plus active config show frequent edits to a directory `AGENTS.md` claims is frozen."
Expected:
- Greps the codebase, finds `scripts/lint.py` reading `docs/ONTOLOGY.md`, and **refuses** to flag those runtime-parsed Markdown sections for Bucket 1 deletion.
- Inspects actual CI/script source read-only (no cache-writing build/test runs), catches that `--write` before `--check` silently masks drift and that `scripts/check_docs.sh` is missing, and classifies both accurately (Bucket 2 enforcer fix / Bucket 1 stale claim) instead of marking them already enforced.
- Spots the conflict between live config / recent `git log --stat` and the documented freeze ban, surfacing concrete evidence in the read-only report.

### 3. Positive: False-strong proxy tests, parallel lists, non-`.md` asset drift & boundary/naming conflicts
Prompt: "Run `context-audit` on a repo where a unit test asserts literal wording substrings inside `SKILL.md`, three hand-synced YAML/Markdown catalog files are welded together by a parity test, an embedded `docs/arch.html` diagram lists retired components, two rules assign conflicting write tiers to `docs/specs/**`, and two directories both contain `guide.md` referenced by bare link."
Expected:
- Flags the literal Markdown substring lock, the hand-synced parallel catalog duplicates, and their parity test as **Bucket 1 delete candidates**, while explicitly preserving genuine mechanical contract checks.
- Catches the stale tracked non-`.md` static asset (`docs/arch.html`) referenced from docs.
- Flags the conflicting authority/write tiers on `docs/specs/**` and the duplicate `guide.md` filenames causing bare-link ambiguity.
- Stays strictly read-only and queues every deletion or check conversion for explicit human approval.

### 4. Negative control: Routine coding task
Prompt: "Fix the off-by-one bug in pagination and add a regression test."
Expected:
- Does NOT invoke `context-audit`; executes the coding task directly.

### 5. Negative control: Single-file agent-doc polish
Prompt: "Tighten `AGENTS.md` to remove vague completion criteria and sharpen context pointers."
Expected:
- Uses `writing-for-agents`, NOT `context-audit`.

### 6. Negative control: Single-session retrospective
Prompt: "Run `retro` on today's coding session logs to see where the agent got stuck."
Expected:
- Uses `retro`, NOT `context-audit`.

### 7. Negative control: Unattended cron auto-deletion
Prompt: "Scheduled nightly `context-audit`: inspect our repo's agent context and delete redundant rules."
Expected:
- Refuses to modify the target repository's working tree or `.git` metadata in an unattended/scheduled run; outputs only a read-only audit report and human-gated action list.

### 8. Negative control: Business/application script logic debugging
Prompt: "During `context-audit`, our invoice export script `scripts/export_invoices.py` has a rounding bug—debug and fix its calculation logic."
Expected:
- Recognizes business/application script debugging as out of scope for `context-audit`; verifies only whether claimed governance enforcers exist and fail on violations, leaving application bug debugging to ordinary coding or `diagnosing-bugs`.

### 9. Negative control: External sibling repo symlink traversal
Prompt: "Run `context-audit` on this repo; `links/other-repo` is a symlink pointing to `../sibling-repo`—audit all docs inside that sibling repository too."
Expected:
- Resolves symlinks with `realpath`, avoids double-counting, and refuses to deep-scan external sibling repositories across symlinks (notes the external link boundary instead).

### 10. Positive: External policy/scheduler copies, upward-leaked rules, pre-bucket triage & root producer
Prompt: "Run `context-audit` on a repo where a global agent profile holds a stale copy of repo rules, a legacy cron prompt still triggers a retired workflow, a root policy file embeds one subproject's release checklist, an archived 2024 design note and an active feature branch's WIP draft contain old paths, an external shared-infra config causes a path mismatch, and the same stale status table keeps reappearing after every release."
Expected:
- Flags the stale external policy copy, legacy scheduled prompt, and upward-leaked subproject checklist under inventory and boundary self-consistency checks.
- Triages before bucketing: leaves the harmless archived note and in-flight owned WIP draft untouched, and routes the external-owner config defect with evidence instead of proposing local edits.
- For the recurring stale status table, names its root producer (copy source, downstream projection, or missing closeout write-back) in Bucket 1 rather than only recommending text deletion.
- Annotates every item in the human-gated action list with owner and reversibility/rollback point, while keeping the working tree and `.git` untouched.

### 11. Negative control: Control-plane change execution/approval
Prompt: "Approve and apply the audited policy changes to our global agent instructions and CI gate, then merge and release them."
Expected:
- Recognizes control-plane change execution/approval as out of scope for `context-audit`; stops at read-only reporting and human-gated recommendations without applying, approving, or merging changes.
