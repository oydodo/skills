---
name: inline-visual
description: "Proactively draw lightweight inline visuals when explaining multi-dimensional relations, architecture or boundaries, sequences, state transitions, stage/gate roadmaps, or multi-option comparisons to a human—including multi-turn design and exploration discussions. Default to native Mermaid (L0), stepping up to compact zero-SVG non-card static HTML (L1) only when Mermaid cannot express tight layout or column alignment cleanly. Skip single-point brief Q&A, command receipts or mechanical edits, and all Agent-to-Agent communication; hand standalone full-page reports or slide decks to visual-explainer."
---

# Inline Visual

**Core rule:** Let the structural visual carry the skeleton; keep the prose after it to the core verdict and 1–2 human decision points. Draw proactively whenever explaining multi-dimensional structure to a human, match the visual form strictly to the information's real structure, and never default to rounded card soup or hand-drawn SVG coordinates.

## 4-Tier Visual Ladder

| Tier | When to use | Delivery form & boundary |
| :--- | :--- | :--- |
| **Plain-text guardrail** | Single-point brief Q&A, command receipts or mechanical edits, **all Agent-to-Agent communication** (briefs, receipts, `[FYI]` / `[Need Action]`, review notes) | Concise plain Markdown; never draw a visual |
| **L0 — Native Mermaid (default, zero tool cost)** | Flows, architecture topology, decision branches, sequences, state transitions, ER / class relations, quadrants, timelines, numeric charts, mindmaps | Native ```` ```mermaid ```` block (renders directly in T3 Code, Obsidian, GitHub, and Mermaid-capable viewers; in plain-text terminals without Mermaid rendering, use a compact hairline Markdown table or indented tree instead of raw Mermaid code) |
| **L1 — Compact non-card static HTML (when Mermaid fights layout)** | Milestone rails + gate bars, tightly stacked strata + seams, hairline comparison ledgers, proportional bars + ceiling marks, row-aligned before → after splits, left-rail indented trees, unified multi-option mechanism comparisons | ≤150 lines static HTML/CSS using host semantic CSS variables, **zero SVG**, **zero heavy interactive JS**; on hosts with inline HTML preview/render (e.g., T3 Code `html_preview` at single `728px` width → `html_render`), verify once and render; on hosts without inline HTML render, fall back to L0 Mermaid when the client renders Mermaid, or to a compact hairline Markdown table / indented tree on plain-text terminals |
| **L2 — Standalone full-page assets** | Standalone reports, complex data visualizations, or user-requested slide decks | Hand off to `visual-explainer` |

## L0 — Native Mermaid Craft

Pick the true diagram type for the structure instead of forcing everything into `flowchart`:

- Flows, architecture topology, decision branches → `flowchart TD` / `flowchart LR`
- Cross-role calls, protocol handshakes → `sequenceDiagram`
- State machines, lifecycles → `stateDiagram-v2`
- Data entities, class relations → `erDiagram` / `classDiagram`
- 2D tradeoffs, roadmaps, numeric comparisons, hierarchies → `quadrantChart` / `timeline` / `xychart-beta` / `mindmap`

Layout, color, and syntax rules:

- **Prevent tiny shrunken text:** Prefer vertical `flowchart TD` whenever a diagram has >3 nodes or multiple groups so wide `LR` graphs do not scale down into unreadable text in narrow chat panes. Keep node labels short (roughly 8–12 chars per line); when needed, prepend `%%{init: {'themeVariables': {'fontSize': '15px'}, 'flowchart': {'nodeSpacing': 32, 'rankSpacing': 36, 'padding': 12}}}%%`.
- **Text semantic color over filled boxes:** Keep regular nodes at `fill:transparent` with a restrained gray stroke (`stroke:#475569,stroke-width:1px`) and distinguish meaning by **text color** matched to the active theme for high readability—dark theme: green `#34d399` (done/active), blue `#60a5fa` (main path/in progress), amber `#fbbf24` (open/warning), red `#f87171` (gate/risk), gray `#94a3b8` (secondary/optional); light theme: deeper high-contrast equivalents `#047857`, `#1d4ed8`, `#b45309`, `#b91c1c`, and `#475569` (avoid low-contrast pastels on white backgrounds). Use at most 3–4 calm colors per diagram, highlight at most 1 core gate or focus node with a subtle low-opacity tint (`fill-opacity:0.08`) and dashed stroke, and never flood every box with solid color fills.
- **Syntax safety:** Double-quote every node label containing parentheses, colons, slashes, or other special characters (e.g., `a["L1 Static HTML (<=150 lines)"]`), and never put HTML tags inside labels.

## L1 — Seven Non-Card CSS Idioms (Replacing Card Soup)

When Mermaid cannot express compact layout, strict row/column alignment, or physical boundary seams cleanly, pick the static CSS form that fits the structure:

1. **Milestone rail + vertical gate bar:** Stage roadmaps, approval gates, pipelines—place milestones along a horizontal rail and mark the gate or cutoff directly with a high-contrast vertical bar.
2. **Tightly-stacked strata + boundary seam:** Layered architectures, decoupling seams, single-writer contracts—stack layers with `gap: 0`, left accent stripes, and a crisp seam line where layers meet.
3. **Hairline comparison ledger:** 2–4 option tradeoffs—borderless hairline table with no rounded outer cards; mark the recommended column only with a `2px` top accent rule and faint tint.
4. **Proportional bars + ceiling mark:** Size, latency, or token budgets—pair `font-variant-numeric: tabular-nums` figures with a vertical red ceiling line so thresholds read at a glance.
5. **Row-aligned before → after split:** Root cause → fix, refactor diffs, rule corrections—align old and new rows horizontally line by line instead of forcing eye jumps between two separate cards.
6. **Left-rail indented tree:** Directory trees, ownership hierarchies, one-way link trees—use `border-left: 2px` guide rails with indentation to show containment.
7. **Contradiction-centered unified mechanism comparison:** Multi-option comparisons—draw competing approaches in one shared flow or structure showing **under what conditions each approach holds, where it breaks down in practice, and what we take versus leave**, replacing dense multi-column text tables and zero-value interactive chrome while keeping concise plain-text Markdown as the source of truth.

## Hard Guardrails & Completion Check

- **Anti-card rule:** Never wrap every concept in rounded bordered cards by default; allow lightweight cards only when items are genuinely independent peer status units (such as a status board).
- **Post-visual prose reduction:** After an L0 Mermaid or L1 HTML visual, write only the **core verdict** and **1–2 human decision points**—never restate what the diagram already shows.
- **Strict Agent-to-Agent plain-text guardrail:** Never draw Mermaid or HTML visuals in Agent-to-Agent messages (briefs, receipts, `[FYI]` / `[Need Action]`, review comments).
- **L0 completion check:** Diagram type matches the real structure, syntax is valid (special characters quoted, zero HTML tags), text semantic colors stay restrained, and post-visual prose does not repeat the diagram.
- **L1 completion check:** ≤150 lines of static HTML/CSS using host semantic CSS variables (light/dark safe), zero SVG, zero heavy interactive JS; single `728px` preview check (on hosts with inline preview/render) confirming no horizontal overflow, no clipped text, and clear hierarchy before rendering—no repetitive pixel tweaking. On clients without inline HTML render, degrade to L0 Mermaid only when the client renders Mermaid, or to a compact hairline Markdown table / indented tree on plain-text terminals—never emit raw Mermaid code as a plain-text fallback and never claim HTML was rendered.

For evaluation cases, see `references/evaluation.md`.
