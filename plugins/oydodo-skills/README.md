# oydodo Skills Plugin

**One Plugin, fifteen self-maintained Skills, plus one always-on Soul (`core/soul.md`).** Individual `skills/<name>/SKILL.md` entrypoints remain intact. This is not a merged umbrella Skill or a mandatory fifteen-step workflow. External third-party plugins and upstream skills intended for native installation are tracked separately in [`registry/external.yaml`](../../registry/external.yaml), while optional heavy external software kept uninstalled by default is cataloged in [`skills/external-tools/SKILL.md`](skills/external-tools/SKILL.md).

**Formal release history & Claude handoff:** see the bundled [CHANGELOG.md](CHANGELOG.md). It preserves design decisions, Soul vs on-demand Skill boundaries, and actual deployment/test limits. Read it when onboarding or reviewing changes; it is **not** injected on every session.

This is a **skills-only** Agent Plugin using root `plugin.json` and a backward-compatible `.codex-plugin/plugin.json`. All fifteen maintained Skill contents and references are included directly: Git submodules are NOT required by consumers. The plugin has no connected MCP server or secrets. The bundled [Engineering Principles Skill](skills/engineering-principles/SKILL.md) supplies 13 self-contained foundational software craft heuristics for non-trivial coding, type/boundary design, refactoring, migrations, idempotent workflows, and behavior-first tests (activating only the 1–3 governing rules and skipping non-coding or trivial edits). The bundled [CodeGraph Skill](skills/codegraph/SKILL.md) and [External Tools Skill](skills/external-tools/SKILL.md) are guidance for separately installed tools (the latter keeping heavy external software like `craft-anything` uninstalled by default); neither ever auto-installs executables, creates indexes, or wires global MCP servers. The [inline-visual Skill](skills/inline-visual/SKILL.md) draws lightweight native Mermaid or compact non-card HTML visuals for humans (skipping single-point Q&A, routine receipts, and HTML visuals in Agent-to-Agent traffic, while allowing dense Mermaid source for structural specs), while standalone reports hand off to an optionally installed upstream `visual-explainer` skill (see `registry/external.yaml`) or fall back cleanly to standalone static HTML / structured Markdown. It bundles optional, fail-open **SessionStart / SubagentStart Hooks** for supported local runtimes; web-only installs do not deploy executable hooks.

**Agent quality, governance & explicit-only skills:** `evolve-agent-rules` is the middle-layer two-track governance workflow for behavioral changes to `AGENTS.md`, `SKILL.md`, `core/soul.md`, hooks, registry overrides, or scheduled agent prompts (strictly human-gated; delegates instruction craft to an installed `writing-for-agents` skill or applies those principles directly); `skill-composer` is the ultra-thin top-level meta-skill that dynamically composes 2+ capability layers on demand (degrading cleanly in place for any optional external skill not installed) and exits once down to one atomic skill; `subagent-delegation` is the cross-agent auto-triggered playbook for deciding when to handle tasks directly vs. spawn parallel subagents, downgrading read-only exploration models, and verifying via citations while preserving role and authorization boundaries; `context-audit` is explicit manual or scheduled invocation only for read-only static repo context auditing. Claude's `disable-model-invocation: true` is retained for `context-audit`, and Codex receives `policy.allow_implicit_invocation: false` in its `agents/openai.yaml`. Packaging checks are not proof of Web runtime routing.

## Three-Layer Capability Architecture (L1 / L2 / L3)

```mermaid
flowchart TD
    subgraph L1["Layer 1 (L1) · Values & General Cognition Base · auto"]
        direction TB
        L1_SOUL["`Always-on Soul · core/soul.md
Session-start epistemology, empiricism, emergence & boundary rules`"]:::std
        L1_SELF["`Self-maintained general auto-triggered Skill groups
Judgment & Reasoning: independent-judgment / crux-first-reasoning / interview-me
Exploration & Research: scout / research / codegraph / external-tools
Writing & Visuals: crux-first-writing / direct-prose / inline-visual
Composition & Governance: skill-composer / evolve-agent-rules / subagent-delegation
(context-audit stays explicit manual/scheduled only)`"]:::std
        L1_EXT["`External complementary stack (registry/external.yaml, native install)
ponytail (default on) · mattpocock 7-skill allowlist · visual-explainer · 2 writing upstreams`"]:::std
        L1_SOUL ~~~ L1_SELF ~~~ L1_EXT
    end

    subgraph L2["Layer 2 (L2) · Foundational Engineering Craft · engineering-principles · auto on coding"]
        direction TB
        L2_SCOPE["`Self-contained across all 4 surfaces (incl. Pi) · zero pstack dependency
Activates only 1-3 governing rules on non-trivial code, design, migration, or tests`"]:::std
        L2_G1["`Group 1 · Data, Types & Boundaries (5)
Foundational data first · Model the domain · Boundary discipline · Type-system discipline · Minimize reader load`"]:::std
        L2_G2["`Group 2 · Evolution, Reliability & Leverage (5)
Build the lever · Idempotent operations · Sequence verifiable units · Migrate callers & delete legacy APIs · Outcome-oriented execution`"]:::std
        L2_G3["`Group 3 · Experience, Exploration & Testing (3)
Experience first · Exhaust the design space · Test behavior, not implementation`"]:::std
        L2_SCOPE ~~~ L2_G1 ~~~ L2_G2 ~~~ L2_G3
    end

    subgraph L3["Layer 3 (L3) · Full pstack (24 routes + 60 commands) · explicit manual"]
        direction TB
        L3_OFF["`Auto-enable disabled on all surfaces by default (zero always-on tax)`"]:::muted
        L3_MANUAL["`Manually invoked only when full heavy workflows are needed
/poteto-mode · /sharpen · /reframe · /principle-*`"]:::muted
        L3_OFF --> L3_MANUAL
    end

    L1 -->|"Non-trivial coding / design / migration / tests"| L2
    L2 -.->|"Explicit manual invocation for heavy workflows"| L3

    classDef std fill:transparent,stroke:#64748b,stroke-width:1px
    classDef muted fill:transparent,stroke:#64748b,stroke-width:1px,stroke-dasharray:3 3
```

*Strict non-overlapping boundaries: L1 governs cross-domain reasoning and gates, L2 adds 13 complementary coding heuristics (skipping non-coding and trivial edits), and L3 stays off until explicitly invoked.*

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
the always-on Soul (`core/soul.md`), and the fifteen self-maintained Skills (two reasoning cores, `interview-me`, `scout`, `research`, `crux-first-writing`, `direct-prose`, `inline-visual`, foundational `engineering-principles`, the CodeGraph adapter, the `external-tools` directory, explicit-only `context-audit`, `subagent-delegation`, `evolve-agent-rules`, and `skill-composer`; source-only editing rules live in [`AGENTS.md`](../../AGENTS.md)). External plugins and upstream skills are tracked separately in [`registry/external.yaml`](../../registry/external.yaml).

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
