# oydodo Skills Plugin

**One Plugin, fifteen self-maintained Skills (11 auto-triggered + 4 explicit-only), plus one always-on Soul (`core/soul.md`).** Individual `skills/<name>/SKILL.md` entrypoints remain intact. This is not a merged umbrella Skill or a mandatory fifteen-step workflow. External third-party plugins and upstream skills intended for native installation are tracked separately in [`registry/external.yaml`](../../registry/external.yaml), while optional heavy external software kept uninstalled by default is cataloged in explicit-only [`skills/external-tools/SKILL.md`](skills/external-tools/SKILL.md).

**Formal release history & Claude handoff:** see the bundled [CHANGELOG.md](CHANGELOG.md). It preserves design decisions, Soul vs on-demand Skill boundaries, and actual deployment/test limits. Read it when onboarding or reviewing changes; it is **not** injected on every session.

This is a **skills-only** Agent Plugin using root `plugin.json` and a backward-compatible `.codex-plugin/plugin.json`. All fifteen maintained Skill contents and references are included directly: Git submodules are NOT required by consumers. The plugin has no connected MCP server or secrets. The bundled [Engineering Principles Skill](skills/engineering-principles/SKILL.md) supplies 11 self-contained foundational software craft heuristics for non-trivial coding, architecture/data/type/boundary design, refactoring, migrations, and idempotent workflows (activating only the 1–3 governing rules and skipping non-coding or trivial edits, while leaving behavior-first testing and throwaway prototyping to optional external `tdd` and `prototype`). The bundled [CodeGraph Skill](skills/codegraph/SKILL.md) and [External Tools Skill](skills/external-tools/SKILL.md) are guidance for separately installed tools (the latter keeping heavy external software like `craft-anything` uninstalled by default); neither ever auto-installs executables, creates indexes, or wires global MCP servers. The [inline-visual Skill](skills/inline-visual/SKILL.md) draws lightweight native Mermaid or compact non-card HTML visuals for humans (skipping single-point Q&A, routine receipts, and HTML visuals in Agent-to-Agent traffic, while allowing dense Mermaid source for structural specs), while standalone reports hand off to an optionally installed upstream `visual-explainer` skill (see `registry/external.yaml`) or fall back cleanly to standalone static HTML / structured Markdown. It bundles optional, fail-open **SessionStart / SubagentStart Hooks** for supported local runtimes; web-only installs do not deploy executable hooks.

**Governance, delegation & L3 explicit-only skills:** `evolve-agent-rules` (L2 domain auto) is the two-track control-plane safety gate for behavioral changes to `AGENTS.md`, `SKILL.md`, `core/soul.md`, hooks, registry overrides, or scheduled agent prompts (strictly human-gated; delegates instruction craft to an installed `writing-for-agents` skill or applies those principles directly); `subagent-delegation` (L1 global auto) is the cross-agent playbook for deciding when to handle tasks directly vs. spawn parallel subagents, downgrading read-only exploration models, and verifying via citations while preserving role and authorization boundaries. Four L3 low-frequency maintained skills are **explicit manual invocation only (zero always-on description tax)**: `context-audit` (read-only static repo context audit), `skill-composer` (dynamic 2+ stage composition with early exit), `codegraph` (local CodeGraph CLI/MCP navigation), and `external-tools` (uninstalled-by-default heavy external software catalog). Claude's `disable-model-invocation: true` is retained for all four, and Codex receives `policy.allow_implicit_invocation: false` in their `agents/openai.yaml`. Packaging checks are not proof of Web runtime routing.

## Three-Layer Routing Architecture (L1 / L2 / L3)

```mermaid
flowchart TD
    subgraph L1["L1 · General Cognition & Collaboration Base (7 auto + Soul)"]
        direction TB
        L1_SOUL["`Always-on Soul · core/soul.md
Session-start epistemology & boundaries`"]:::std
        L1_J["`Judgment & Clarity (3)
independent-judgment
crux-first-reasoning · interview-me`"]:::std
        L1_I["`Exploration & Research (2)
scout · research`"]:::std
        L1_C["`Collaboration & Visuals (2)
subagent-delegation · inline-visual`"]:::std
        L1_EXT["`Optional external allowlist (registry/external.yaml)
auto_install: false; user-confirmed native install`"]:::muted
        L1_SOUL ~~~ L1_J
        L1_SOUL ~~~ L1_I
        L1_J ~~~ L1_C
        L1_I ~~~ L1_EXT
    end

    subgraph L2["L2 · Domain Methodology & Safety Gate (4 auto)"]
        direction TB
        L2_ENG["`Software Engineering · engineering-principles
11 heuristics; activates 1-3 on non-trivial coding`"]:::std
        L2_WRT["`Writing & Docs (2)
crux-first-writing · direct-prose`"]:::std
        L2_GOV["`Control-Plane Safety Gate (1)
evolve-agent-rules (two-track human gate)`"]:::gate
        L2_ENG ~~~ L2_WRT ~~~ L2_GOV
    end

    subgraph L3["L3 · Explicit Manual Only (4 maintained + optional packs · 0 tax)"]
        direction TB
        L3_OWN["`Maintained Manual (4 · disable-model-invocation)
context-audit · skill-composer
codegraph · external-tools`"]:::muted
        L3_EXT["`Optional Heavy External Command Packs
Not bundled here; ignored if uninstalled (0 tax)`"]:::muted
        L3_OWN ~~~ L3_EXT
    end

    L1 -->|"Coding / writing / control-plane edits"| L2
    L1 -.->|"Explicit manual invocation"| L3
    L2 -.->|"Explicit manual invocation"| L3

    classDef std fill:transparent,stroke:#64748b,stroke-width:1px
    classDef muted fill:transparent,stroke:#64748b,stroke-width:1px,stroke-dasharray:3 3
    classDef gate fill:#ef4444,fill-opacity:0.08,stroke:#ef4444,stroke-width:1px,stroke-dasharray:4 3
```

*Three-tier routing by generality (not provenance): L1 covers cross-domain cognition and collaboration (7 auto + Soul + optional external allowlist); L2 covers vertical domain craft and the control-plane safety gate (4 auto); L3 keeps low-frequency tools, audit, meta-composition, and optional heavy packs explicit-only for zero always-on context tax.*

## Preferred local Codex / Pi / DSH use: native `.agents`

For **local Codex**, Pi, and DeepSeek Harness, prefer the root [`.agents/skills/`](../../.agents/skills/) generated from the same curated registry (with `.agents/SOUL.md` mirrored from `core/soul.md`). The [portable Agents ZIP](https://github.com/oydodo/skills/releases/latest) can be extracted into a target project or home directory; submodule initialization is not required by consumers. The Plugin remains necessary or useful for ChatGPT Web / Claude Plugin installation and optional Plugin hooks. **Do not install the same 15 Skill names as both native `.agents` and Plugin Skills in one local scope.** DSH may shadow an `.agents` entry with its project `.dsh/skills` copy.

## Alternative Plugin installation on ChatGPT desktop (macOS)

```bash
codex plugin marketplace add oydodo/skills
codex plugin add oydodo-skills@oydodo
```

If `codex` is absent from PATH, the ChatGPT desktop app may supply `/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex`.

Restart ChatGPT desktop and test the installed plugin in a **new conversation**. The bundled Hook is non-managed: open `/hooks` in Codex and review/trust it before expecting injection. It loads [Oydodo Soul](core/soul.md) on `startup|resume|clear|compact|fork`, and returns success without output when the file is missing, empty, or unreadable. It does not run extra setup scripts or block agent startup. This repo marketplace is a local installation mechanism; it does **not** by itself publish or sync the plugin to ChatGPT web/iOS. Availability depends on desktop version and workspace settings.

For updates, use `codex plugin marketplace upgrade oydodo` and the plugin management workflow. If a standalone older `crux-first-reasoning` already exists, check duplicate Skill names and disable or replace the old version to prevent ambiguous routing.

See [SOURCES.md](SOURCES.md) for upstream SHAs, licenses and documented trigger adaptations; see [routing tests](../../tests/core-routing.md) for behavior tests. Packaging success is not proof of automatic triggering.

**Installation and routing history:** See the [install test](../../tests/chatgpt-plugin-install-2026-10-29.md) and [natural-trigger test](../../tests/chatgpt-plugin-auto-trigger-2026-10-29.md). Results concern the tested release and environment.

## ChatGPT Web / iOS via workspace GitHub import

For account-level deployment across ChatGPT surfaces (not just local desktop), a **workspace admin** can import this repository's marketplace:

1. Open **Admin → Plugins → Add → Import marketplace**.
2. Set **Source** to `https://github.com/oydodo/skills`; leave **Path** blank because `.agents/plugins/marketplace.json` is at the repository root. Use branch `main` for updates.
3. Import and review the **single** `oydodo-skills` plugin. Set its **Installation policy** to **Installed** for the intended eligible roles, or let users install this single plugin from the workspace directory.
4. Open a new ChatGPT conversation and confirm that the fifteen self-maintained Skills are available. Workspace policy and product eligibility still apply.

The plugin bundles no MCP servers, so it does not opt into the MCP-related **Desktop only** restriction. GitHub workspace marketplaces can sync updates automatically (typically daily). The user subsequently confirmed ChatGPT Web import, and a Web conversation demonstrated `grilling` activation. Future sync cadence and iOS support still depend on workspace policy and product availability.

Official docs: [Plugin management — GitHub import](https://learn.chatgpt.com/docs/enterprise/plugin-management).

## Claude Web and Claude Code — one-plugin distribution

The **same fifteen independent `skills/<name>/SKILL.md` files** are compatible with
Claude. Claude uses `.claude-plugin/plugin.json` while ChatGPT uses the existing
`plugin.json` / `.codex-plugin/plugin.json`; no forked Skill content is needed.

### Claude Web (Pro / Max / Team / Enterprise)

**Recommended: import the repository marketplace once, not fifteen individual Skills or repeated ZIPs.**

1. In Claude Web, open **Customize → Plugins → Add → Add marketplace → Add from a repository** (UI labels may differ by rollout).
2. Enter `oydodo/skills` or `https://github.com/oydodo/skills`; add the marketplace, then add the single `oydodo-skills` plugin.
3. Open a new Claude chat. Use `/` or the chat `+` menu to inspect the fifteen self-maintained Skills. Avoid having duplicate old standalone skills enabled.

The [Claude personal marketplace guide](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) explicitly supports Git repositories on github.com. The repository-backed path simplifies updates, but **the cadence and automatic refresh of personal-marketplace installs have not been verified on this account**. Do not describe every push as an automatic install/update.

**Fallback:** upload [`oydodo-skills-claude.zip`](https://github.com/oydodo/skills/releases/latest/download/oydodo-skills-claude.zip) from the latest release under Customize → Plugins. A manually uploaded ZIP is not linked to the repository and requires re-uploading for later versions.

### Claude Code — public GitHub marketplace

This Plugin also ships `hooks/hooks.json`, automatically discovered by Claude Code. The self-contained Hook uses `CLAUDE_PLUGIN_ROOT` to find the packaged [Oydodo Soul](core/soul.md). Check its startup, resume and post-compaction behavior in the target client; this has not been validated by a real Claude Code session yet. Missing or unreadable policy text is intentionally skipped (fail-open).


```bash
claude plugin marketplace add oydodo/skills
claude plugin install oydodo-skills@oydodo
```

Claude Code uses the same root [`.claude-plugin/marketplace.json`](../../.claude-plugin/marketplace.json) as Claude Web's repository marketplace; no second Skill copy is needed.

### Claude Team / Enterprise workspace automatic updates

An administrator can synchronize a marketplace from **a private/internal**
GitHub (or GitLab) mirror and distribute this same Claude-compatible Plugin
to its members. Anthropic does **not** accept a **public** GitHub repository
as the direct source of its organization-synced marketplace. This public
`oydodo/skills` repository must therefore be mirrored to a private source
for organization GitHub sync. Manual ZIP upload is an alternative.

For GitHub-synced workspaces, automatic sync uses the documented webhook and
plugin version-update conditions (not every ordinary push); admins may also
use **Re-sync**. Keep the two platform manifests' version values aligned.

Docs: [Use plugins in Claude](https://support.claude.com/en/articles/13837440-use-plugins-in-claude),
[Manage plugins for your organization](https://support.claude.com/en/articles/13837433-manage-plugins-for-your-organization),
[Claude plugin marketplace](https://code.claude.com/docs/en/plugin-marketplaces).

### Automated single-source publishing

The [publishing workflow](../../.github/workflows/publish-plugins.yml)
regenerates both platform distributions from the curated registry,
the always-on Soul (`core/soul.md`), and the fifteen self-maintained Skills (L1 7 global auto: `independent-judgment`, `crux-first-reasoning`, `interview-me`, `scout`, `research`, `subagent-delegation`, `inline-visual`; L2 4 domain auto: `engineering-principles`, `crux-first-writing`, `direct-prose`, `evolve-agent-rules`; L3 4 explicit-only: `context-audit`, `skill-composer`, `codegraph`, `external-tools`; source-only editing rules live in [`AGENTS.md`](../../AGENTS.md)). External plugins and upstream skills are tracked separately in [`registry/external.yaml`](../../registry/external.yaml).

On a selected source change, the workflow:

1. Rebuilds a single shared Skill tree and the versioned Changelog while retaining supporting resources.
2. Bumps the plugin patch version in all three manifests when contents change.
3. Commits generated output to `main` for GitHub Marketplace syncing.
4. Verifies and publishes directly downloadable Claude and ChatGPT ZIP files.

ChatGPT Web can sync the updated GitHub branch under workspace policy.
Claude Web personal users should use the **GitHub repository marketplace** where available;
personal automatic refresh remains unverified, while a ZIP upload stays manual.
Claude organization GitHub sync needs a private/internal source, not configured
in this public repository.

[Release and maintenance guide](../../docs/distribution.md) ·
[Latest release](https://github.com/oydodo/skills/releases/latest) ·
[Build history](https://github.com/oydodo/skills/actions/workflows/publish-plugins.yml).
