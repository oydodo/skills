# oydodo Skills Plugin

**One Plugin, eighteen self-maintained Skills (13 auto-triggered + 5 explicit-only), plus one always-on Soul (`core/soul.md`).** Individual `skills/<name>/SKILL.md` entrypoints remain intact. This is not a merged umbrella Skill or a mandatory eighteen-step workflow. External third-party plugins and upstream skills intended for native installation are tracked separately in [`registry/external.yaml`](../../registry/external.yaml), while optional heavy external software kept uninstalled by default is cataloged in explicit-only [`skills/external-tools/SKILL.md`](skills/external-tools/SKILL.md).

**Formal release history & Claude handoff:** see the bundled [CHANGELOG.md](CHANGELOG.md). It preserves design decisions, Soul vs on-demand Skill boundaries, and actual deployment/test limits. Read it when onboarding or reviewing changes; it is **not** injected on every session.

This is a **skills-only** Agent Plugin using root `plugin.json` and a backward-compatible `.codex-plugin/plugin.json`. All eighteen maintained Skill contents and references are included directly: Git submodules are NOT required by consumers. The plugin has no connected MCP server or secrets. The always-on Soul (`core/soul.md`) points non-mechanical judgment tasks to `use /crux-first-reasoning` (skipping trivial mechanical work), which routes on demand to `project-goals` (dual-track qualitative/quantitative intent alignment & guardrails), `design-principles` (project-specific binary tradeoff constitution), and `empirical-research` (cheapest falsification & single-word `Adopt`/`Adapt`/`Reject`/`Ask` verdict). The bundled [Engineering Principles Skill](skills/engineering-principles/SKILL.md) supplies 11 self-contained cross-repo foundational software craft heuristics for non-trivial coding, architecture/data/type/boundary design, refactoring, migrations, and idempotent workflows (leaving project-specific tradeoff constitutions to `design-principles`, and behavior-first testing / throwaway prototyping to optional external `tdd` and `prototype`). The bundled [CodeGraph Skill](skills/codegraph/SKILL.md) and [External Tools Skill](skills/external-tools/SKILL.md) are guidance for separately installed tools (the latter keeping heavy external software like `craft-anything` uninstalled by default); neither ever auto-installs executables, creates indexes, or wires global MCP servers. The [inline-visual Skill](skills/inline-visual/SKILL.md) draws lightweight native Mermaid or compact non-card HTML visuals for humans (skipping single-point Q&A, routine receipts, and HTML visuals in Agent-to-Agent traffic, while allowing dense Mermaid source for structural specs), while standalone reports hand off to an optionally installed upstream `visual-explainer` skill (see `registry/external.yaml`) or fall back cleanly to standalone static HTML / structured Markdown. It bundles optional, fail-open **SessionStart / SubagentStart Hooks** for supported local runtimes; web-only installs do not deploy executable hooks.

**Governance, delegation & explicit-only skills:** `subagent-delegation` (`agent-ops`, `invocation: auto`) is the cross-agent playbook for deciding when to handle tasks directly vs. spawn parallel subagents, downgrading read-only exploration models, and verifying via citations while preserving role and authorization boundaries. Five maintained skills declare `invocation: manual` in [`registry/skills.yaml`](../../registry/skills.yaml) (invoked only via explicit manual invocation): `evolve-agent-rules` (explicit-only two-track control-plane governance gate for behavioral changes to `AGENTS.md`, `SKILL.md`, `core/soul.md`, hooks, registry overrides, or scheduled agent prompts; auto-invocation disabled), `context-audit` (read-only static repo context audit), `skill-composer` (dynamic 2+ stage composition with early exit), `codegraph` (local CodeGraph CLI/MCP navigation), and `external-tools` (uninstalled-by-default heavy external software catalog). Build checks enforce two structural gates—single-source invocation parity (`disable-model-invocation: true` for Claude/Pi/Antigravity + `policy.allow_implicit_invocation: false` for Codex) and `registry/external.yaml` boundary disjointness—and report objective `auto` description character totals (artificial `12` / `4,000` hard caps removed). Packaging checks are not proof of Web runtime routing.

## Single-Source Orthogonal Architecture (`registry/skills.yaml`)

```mermaid
flowchart TD
    SOUL["`Always-on Soul · core/soul.md
Non-mechanical -> use /crux-first-reasoning
(skip trivial work · docs/soul/ on demand)`"]:::std

    subgraph AUTO["invocation: auto · 13 skills (4,813c folded descriptions, no hard cap)"]
        direction TB
        D_COG["`cognition (5)
crux-first-reasoning · independent-judgment
design-principles · project-goals · interview-me`"]:::std
        D_INV["`investigation (3)
empirical-research · research · scout`"]:::std
        D_ENG["`engineering (1)
engineering-principles`"]:::std
        D_WRT["`writing (2)
crux-first-writing · direct-prose`"]:::std
        D_PRE["`presentation (1)
inline-visual`"]:::std
        D_OPS["`agent-ops (1)
subagent-delegation`"]:::std
        D_COG ~~~ D_ENG ~~~ D_PRE
        D_INV ~~~ D_WRT ~~~ D_OPS
    end

    subgraph MANUAL["invocation: manual · 5 skills (explicit-only)"]
        direction TB
        M_ENG["`engineering (2)
codegraph · external-tools`"]:::muted
        M_OPS["`agent-ops (3 · incl. safety gate)
context-audit · skill-composer
evolve-agent-rules`"]:::muted
        M_ENG ~~~ M_OPS
    end

    SOUL -->|"Non-mechanical judgment"| D_COG
    D_COG -.->|"Step 3 falsification"| D_INV
    AUTO -.->|"Explicit user invocation"| MANUAL

    classDef std fill:transparent,stroke:#64748b,stroke-width:1px
    classDef muted fill:transparent,stroke:#64748b,stroke-width:1px,stroke-dasharray:3 3
```

*This diagram reflects only this repository's single orthogonal source of truth (`registry/skills.yaml`: `invocation` axis × `domain` axis). `core/soul.md` points non-mechanical judgment work to `use /crux-first-reasoning`, which routes Step 1/2/3 on demand to `project-goals` / `design-principles` / `empirical-research`. External third-party plugins and upstream skills live separately in [`registry/external.yaml`](../../registry/external.yaml) and are never mixed into the self-maintained bundle topology.*

## Preferred local Codex / Pi / DSH use: native `.agents`

For **local Codex**, Pi, and DeepSeek Harness, prefer the root [`.agents/skills/`](../../.agents/skills/) generated from the same curated registry (with `.agents/SOUL.md` mirrored from `core/soul.md`). The [portable Agents ZIP](https://github.com/oydodo/skills/releases/latest) can be extracted into a target project or home directory; submodule initialization is not required by consumers. The Plugin remains necessary or useful for ChatGPT Web / Claude Plugin installation and optional Plugin hooks. **Do not install the same 18 Skill names as both native `.agents` and Plugin Skills in one local scope.** DSH may shadow an `.agents` entry with its project `.dsh/skills` copy.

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
4. Open a new ChatGPT conversation and confirm that the eighteen self-maintained Skills are available. Workspace policy and product eligibility still apply.

The plugin bundles no MCP servers, so it does not opt into the MCP-related **Desktop only** restriction. GitHub workspace marketplaces can sync updates automatically (typically daily). The user subsequently confirmed ChatGPT Web import, and a Web conversation demonstrated `grilling` activation. Future sync cadence and iOS support still depend on workspace policy and product availability.

Official docs: [Plugin management — GitHub import](https://learn.chatgpt.com/docs/enterprise/plugin-management).

## Claude Web and Claude Code — one-plugin distribution

The **same eighteen independent `skills/<name>/SKILL.md` files** are compatible with
Claude. Claude uses `.claude-plugin/plugin.json` while ChatGPT uses the existing
`plugin.json` / `.codex-plugin/plugin.json`; no forked Skill content is needed.

### Claude Web (Pro / Max / Team / Enterprise)

**Recommended: import the repository marketplace once, not eighteen individual Skills or repeated ZIPs.**

1. In Claude Web, open **Customize → Plugins → Add → Add marketplace → Add from a repository** (UI labels may differ by rollout).
2. Enter `oydodo/skills` or `https://github.com/oydodo/skills`; add the marketplace, then add the single `oydodo-skills` plugin.
3. Open a new Claude chat. Use `/` or the chat `+` menu to inspect the eighteen self-maintained Skills. Avoid having duplicate old standalone skills enabled.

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
the always-on Soul (`core/soul.md`), and the eighteen self-maintained Skills (`invocation: auto` 13 across `cognition`, `investigation`, `engineering`, `writing`, `presentation`, `agent-ops`, plus `invocation: manual` 5: `context-audit`, `skill-composer`, `evolve-agent-rules`, `codegraph`, `external-tools`; source-only editing rules live in [`AGENTS.md`](../../AGENTS.md)). External plugins and upstream skills are tracked separately in [`registry/external.yaml`](../../registry/external.yaml).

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
