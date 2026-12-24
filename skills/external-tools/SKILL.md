---
name: external-tools
description: "Explicit manual invocation ONLY: consult the catalog of optional, uninstalled-by-default heavy external tools—currently reverse-engineering, behavioral inspection, or clean-room rebuilding of web/desktop apps, games, or binaries (craft-anything). Never auto-triggers, auto-installs, or wires global MCP; skip ordinary coding, routine web development, and mechanical tasks."
disable-model-invocation: true
---

# External Tools

**Purpose:** Maintain a single extensible catalog of heavy external software that stays **uninstalled by default** and **explicitly invoked on demand** (excluded from the `auto` description context budget), without bloating the main bundle with one Skill per tool.

## Core Rules (All Listed Tools)

1. **Uninstalled by default; explicit consent required.** Never silently install binaries, desktop apps, packages, or agent integrations. First run a read-only availability check (for example `command -v <cli>` or checking installed app paths). If missing, explain what problem the tool solves, how to install or run it, and its key limitations and boundaries, then wait for explicit user approval before installing or running anything.
2. **No global always-on MCP wiring.** Never register heavy external tools into global/default MCP configurations where they inject dozens or hundreds of tools into unrelated sessions. Prefer task-scoped CLI subcommands or the standalone desktop app.
3. **Honest fallback & completion.** If the user declines installation or the session has no local host access (such as Web-only chat), fall back to built-in inspection tools and state what cannot be observed. Complete when local availability is verified, any install or execution occurred only after explicit consent, and no global MCP registration or unauthorized side effects were left behind.

## Tool Catalog

### `craft-anything` (`storytold/craft-anything`)

- **Source & status:** [storytold/craft-anything](https://github.com/storytold/craft-anything) — Rust, MIT / Apache-2.0, **early alpha**.
- **Applicable scenarios (upon explicit invocation):** Deconstructing or understanding the runtime behavior of a web page/app, desktop app, game, or compiled binary, or building a reference prototype from observed evidence (multi-viewport screenshots, computed style measurements, disassembly/pseudo-C, Ghidra analysis). Skip for ordinary web or app development where you already own and edit the source repository.
- **Availability check & invocation preference:**
  - Check read-only first: `command -v craft-anything-cli` (or check whether the standalone desktop app is installed on the host).
  - Prefer task-scoped CLI subcommands (`craft-anything-cli commands`, `rebuild`, `doctor`) or the standalone desktop app.
  - **Hard boundary:** Never wire `craft-anything-cli mcp` (~320 tools) into global always-on MCP configuration.
- **Redlines & boundaries:**
  - *Clean room is a tool rule, not an OS sandbox or legal shield:* "clean room" only means the tool avoids reading upstream source code. Use it solely on software or assets you own or have explicit authorization to analyze; never bypass DRM, login/authentication walls, or anti-cheat, and never copy copyrighted assets or proprietary closed-source implementations.
  - *Early-alpha caveat:* Upstream real-world testing is mainly on Claude Code; stability on Codex and other agent adapters is not yet sufficiently verified. Treat adapter behavior as experimental and verify commands against local `--help` and `craft-anything-cli doctor`.

## References

- Install notes, version baseline, and manual routing/boundary evaluation cases: [`references/evaluation.md`](references/evaluation.md).
