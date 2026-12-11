---
name: context-audit
description: "Explicit manual or scheduled invocation ONLY: run a read-only audit of a repository's agent context and checks—deduplicate truth sources, catch drift and hand-synced duplicates, verify claimed enforcers, flag proxy/substring tests, and classify rules into delete / check / keep. Do NOT auto-trigger on routine coding, single-doc polish (use an installed writing-for-agents skill if available, or polish directly), single-session retrospectives (use an installed retro skill if available, or review session evidence directly), or control-plane change governance (evolve-agent-rules)."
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
   - List tracked agent-facing files via `git ls-files` and deduplicate symlinks with `realpath`. Exclude generated mirrors (`.agents/`, `plugins/`), submodules, vendored code, and `LICENSE` files; report gitignored local runtime state and frozen archives separately.
   - Group tracked files into **Always-loaded**, **On-demand / hybrid** (split mixed files by section), and **Deliverables** (never flag deliverables as redundant context), reporting exact **UTF-8 chars and lines** (plus bytes if helpful).
   - Also check: actively embedded/referenced tracked non-`.md` static assets (e.g., HTML diagrams, config templates) for drift against current truth; **hand-synced parallel lists** (≥2 manual source files requiring manual sync); and **boundary/naming self-consistency** (conflicting authority/write tiers on the same path/glob, or duplicate filenames across dirs creating bare-link ambiguity).
2. **Verify constraints & reality (read-only)**
   - **Runtime-parsed Markdown guard:** Grep the codebase before proposing any deletion; never flag Markdown parsed at runtime by scripts, hooks, linters, or views.
   - **False-weak & existence check:** Read actual CI workflows, hooks, linters, and tests (no cache-writing build/test runs) to verify claimed scripts/tests exist and genuinely fail on violations rather than silently masking drift.
   - **False-strong / proxy-test check:** Flag tests or CI checks that lock literal Markdown wording (substring locks), weld hand-synced parallel lists together (parity tests), or substitute surface numbers for behavior as Bucket 1 delete candidates; keep only genuine mechanical contract checks.
   - **Live reality spot-check:** Skim effective/live config and recent `git log --stat` to catch high-frequency writes or active settings violating documented bans.
3. **Classify into 3 mutually exclusive buckets & output action list**
   - **Bucket 1 — Delete candidate:** Redundant prose, rules verified as already enforced in code/CI/types, stale doc/asset drift, parallel duplicate sources and their parity tests, literal-substring or proxy tests (never runtime-parsed Markdown).
   - **Bucket 2 — Convert to executable check:** Mechanically enforceable normative rules not yet enforced; separate **blocking write-time/CI checks** (delete prose once enforced) from **offline/deferred checks** (keep brief write-time guidance or mark deferred).
   - **Bucket 3 — Keep:** Concise irreducible judgment calls (unwritten conventions, tradeoffs, real boundaries); tighten via an installed `writing-for-agents` skill if available, or tighten directly for trigger precision, progressive disclosure, and completion bounds.
   - Output the read-only inventory totals, bucketed findings with file/source evidence, and a human-gated action list.

## Boundaries & Completion Check

- **Out of scope:** Do not debug business/application script logic or deep-scan external sibling repos across symlinks. Do not replace single-doc polish (`writing-for-agents` if installed), single-session log review (`retro` if installed), or `evolve-agent-rules` (control-plane change governance).
- **Complete when:** Target working tree and `.git` stayed untouched; deduplicated inventory (including referenced non-`.md` assets, parallel lists, and boundary/naming checks) has exact UTF-8 chars/lines; runtime-parsed Markdown was grepped and protected; both false-weak enforcers and false-strong/proxy tests plus live config/`git log --stat` were checked read-only; every finding sits in one of the 3 buckets with an explicit human-gated action list.

For evaluation cases, see `references/evaluation.md`.
