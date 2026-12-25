---
name: context-audit
description: "Explicit manual or scheduled invocation ONLY: run a read-only audit of a repository's agent context and checks—deduplicate truth sources, catch drift and hand-synced duplicates, verify claimed enforcers, flag proxy/substring tests, and classify rules into delete / check / keep. Do NOT auto-trigger on routine coding, single-doc polish (use an installed writing-for-agents skill if available, or polish directly), single-session retrospectives (use an installed retro skill if available, or review session evidence directly), or control-plane change execution/approval."
disable-model-invocation: true
---

# Context Audit

**Goal:** Keep a repository's agent-facing context lean, honest, and grounded in code—one source of truth, real checks instead of prose or fake tests, and read-only reporting until a human approves changes.

## Principles

1. **Single source of truth:** Eliminate hand-synced parallel lists/docs and never double-count generated mirrors or symlink aliases.
2. **Code for mechanical rules, prose for judgment:** Enforce checkable rules in linters/types/CI/tests and keep prose only for irreducible judgment—with zero fake or proxy tests.
3. **Verify reality, not claims:** Check actual enforcer source, file existence, live config, and recent repo history instead of trusting doc claims.
4. **Read-only by default:** Never modify the target repo's working tree or `.git` metadata (especially in scheduled/unattended runs); every edit, deletion, or new check needs explicit human approval (prefer an isolated branch).

## Audit Workflow

1. **Inventory truth sources & context**
   - List tracked agent-facing files via `git ls-files` and deduplicate symlinks with `realpath`. Exclude generated mirrors (`.agents/`, `plugins/`), submodules, vendored code, and `LICENSE` files; report gitignored local runtime state and frozen archives separately. Also check active external policy copies, scheduled prompts, or legacy schedulers that invoke or govern this repo.
   - Group tracked files into **Always-loaded**, **On-demand / hybrid** (split mixed files by section), and **Deliverables** (never flag deliverables as redundant context), reporting exact **UTF-8 chars and lines** (plus bytes if helpful).
   - Also check: actively embedded/referenced tracked non-`.md` static assets (e.g., HTML diagrams, config templates) for drift against current truth; **hand-synced parallel lists** (≥2 manual source files requiring manual sync); and **boundary/naming self-consistency** (upward-leaked domain rules, conflicting authority/write tiers on the same path/glob, or duplicate filenames across dirs creating bare-link ambiguity).
2. **Verify constraints & reality (read-only)**
   - **Runtime-parsed Markdown guard:** Grep the codebase before proposing any deletion; never flag Markdown parsed at runtime by scripts, hooks, linters, or views.
   - **False-weak & existence check:** Read actual CI workflows, hooks, linters, and tests (no cache-writing build/test runs) to verify claimed scripts/tests exist and genuinely fail on violations rather than silently masking drift.
   - **False-strong / proxy-test check:** Flag tests or CI checks that lock literal Markdown wording (substring locks), weld hand-synced parallel lists together (parity tests), or substitute surface numbers for behavior as Bucket 1 delete candidates; keep only genuine mechanical contract checks.
   - **Live reality spot-check:** Skim effective/live config and recent `git log --stat` to catch high-frequency writes or active settings violating documented bans.
3. **Classify into 3 mutually exclusive buckets & output action list**
   - **Triage before bucketing:** Separate active behavior conflicts from harmless history, in-flight owned work, and external-owner items—leave harmless history and in-flight work untouched; route external-owner defects with evidence instead of proposing edits.
   - **Bucket 1 — Delete candidate:** Redundant prose, rules verified as already enforced in code/CI/types, stale doc/asset drift, parallel duplicate sources and their parity tests, literal-substring or proxy tests (never runtime-parsed Markdown). For recurring drift, name its root producer (copy source, downstream projection, or missing closeout write-back) rather than only deleting stale text.
   - **Bucket 2 — Convert to executable check:** Mechanically enforceable normative rules not yet enforced; separate **blocking write-time/CI checks** (delete prose once enforced) from **offline/deferred checks** (keep brief write-time guidance or mark deferred).
   - **Bucket 3 — Keep:** Concise irreducible judgment calls (unwritten conventions, tradeoffs, real boundaries); tighten via an installed `writing-for-agents` skill if available, or tighten directly for trigger precision, progressive disclosure, and completion bounds.
   - Output the read-only inventory totals, bucketed findings with file/source evidence, and a human-gated action list noting owner and reversibility/rollback point.

## Boundaries & Completion Check

- **Out of scope:** Do not debug business/application script logic or deep-scan external sibling repos across symlinks. Do not replace single-doc polish (`writing-for-agents` if installed), single-session log review (`retro` if installed), or control-plane change execution/approval.
- **Complete when:** Target working tree and `.git` stayed untouched; deduplicated inventory (including active external policy/scheduler hooks, referenced non-`.md` assets, parallel lists, and boundary/naming checks) has exact UTF-8 chars/lines; runtime-parsed Markdown was grepped and protected; both false-weak enforcers and false-strong/proxy tests plus live config/`git log --stat` were checked read-only; active conflicts were triaged before bucketing (harmless history/in-flight untouched, external-owner defects routed), recurring drift names its root producer, and every bucketed finding has a human-gated action list noting owner and reversibility/rollback point.

For evaluation cases, see `references/evaluation.md`.
