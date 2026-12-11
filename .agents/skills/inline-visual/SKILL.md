---
name: inline-visual
description: "Proactively draw lightweight inline visuals when explaining multi-dimensional relations, architecture or boundaries, sequences, state transitions, stage/gate roadmaps, or multi-option comparisons to a human—including multi-turn design and exploration discussions. Default to native Mermaid (L0—read before drawing for styling and syntax rules), stepping up to compact zero-SVG non-card HTML (L1) only when Mermaid cannot express tight layout or column alignment cleanly. Skip single-point brief Q&A, command receipts or mechanical edits, and all Agent-to-Agent communication; for standalone full-page reports or slide decks, hand off to an installed visual-explainer skill if available, or build a clean standalone HTML page / structured Markdown report directly."
---

# Inline Visual

**Core rule:** Let the structural visual carry the skeleton; keep the prose after it to the core verdict and 1–2 human decision points. Draw proactively whenever explaining multi-dimensional structure to a human, match the visual form strictly to the information's real structure, and never default to rounded card soup or hand-drawn SVG coordinates.

## 4-Tier Visual Ladder

| Tier | When to use | Delivery form & boundary |
| :--- | :--- | :--- |
| **Plain-text guardrail** | Single-point brief Q&A, command receipts or mechanical edits, **all Agent-to-Agent communication** (briefs, receipts, `[FYI]` / `[Need Action]`, review notes) | Concise plain Markdown; never draw a visual |
| **L0 — Native Mermaid or Markdown table (default fast path)** | Everyday architecture topology, 2–4 option comparisons, flows, decision branches, sequences, state transitions, ER / class relations, quadrants, timelines, numeric charts, mindmaps | Native ```` ```mermaid ```` block or compact **hairline Markdown table** (zero tool cost; renders directly in T3 Code, Obsidian, GitHub, and Mermaid-capable viewers; in plain-text terminals without Mermaid rendering, use a compact hairline Markdown table or indented tree instead of raw Mermaid code) |
| **L1 — Compact non-card HTML (only when L0 fights layout)** | Milestone rails + gate bars, tightly stacked strata + seams, hairline comparison ledgers, proportional bars + ceiling marks, row-aligned before → after splits, left-rail indented trees, unified multi-option mechanism comparisons | Step up only when Mermaid/Markdown cannot express alignment or boundary seams cleanly, or when the user asks for richer visual layout / a decision brief; ≤150 lines self-contained HTML/CSS using host semantic CSS variables, **zero SVG**, static by default (bounded local `<script>`, security, and delivery rules below). On hosts without inline HTML render, fall back to L0 Mermaid when the client renders Mermaid, or to a compact hairline Markdown table / indented tree on plain-text terminals |
| **L2 — Standalone full-page assets** | Standalone reports, complex data visualizations, or user-requested slide decks | Hand off to `visual-explainer` if installed locally; otherwise build a clean self-contained standalone HTML page (when file output is available) or a structured Markdown report with L0 diagrams directly—never claim an uncreated HTML file |

## L0 — Native Mermaid Craft

Pick the true diagram type for the structure instead of forcing everything into `flowchart`:

- Flows, architecture topology, decision branches → `flowchart TD` / `flowchart LR`
- Cross-role calls, protocol handshakes → `sequenceDiagram`
- State machines, lifecycles → `stateDiagram-v2`
- Data entities, class relations → `erDiagram` / `classDiagram`
- 2D tradeoffs, roadmaps, numeric comparisons, hierarchies → `quadrantChart` / `timeline` / `xychart-beta` / `mindmap`

Layout, color, and syntax rules:

- **Prevent tiny shrunken text:** Prefer vertical `flowchart TD` in narrow chat panes or multi-group diagrams (>3 nodes) so wide graphs do not scale down into unreadable text; use `flowchart LR` for short horizontal flows in wide docs. Keep node labels concise (roughly 8–12 chars per line); when narrow panes still shrink text, use Mermaid frontmatter config (or compatibility `%%{init: {'themeVariables': {'fontSize': '15px'}, 'flowchart': {'nodeSpacing': 32, 'rankSpacing': 36, 'padding': 12}}}%%`).
- **Transparent nodes over filled boxes:** On `flowchart` diagrams, style regular nodes via `classDef` with `fill:transparent` and a restrained neutral stroke (`stroke:#64748b,stroke-width:1px`)—skip `classDef` only on Mermaid types without `classDef` support or when an unstyled topology is explicitly requested. When the active theme is known, distinguish meaning by **text color** (at most 3–4 calm colors)—dark theme: `#34d399` (done/active), `#60a5fa` (main/in progress), `#fbbf24` (open/warning), `#f87171` (gate/risk), `#94a3b8` (secondary); light theme: `#047857`, `#1d4ed8`, `#b45309`, `#b91c1c`, `#475569`. On theme-aware viewers (T3 Code, Obsidian, GitHub) when the active theme is unknown or the diagram lives in a portable Markdown file, omit `color:` on regular nodes so text inherits the renderer's matched foreground, and distinguish roles via labels, shapes, or stroke style; on viewers that may pair a dark canvas with Mermaid's unconfigured `default` theme, pair a light neutral fill with dark text (e.g., `fill:#f8fafc,color:#0f172a`) or set an explicit theme-matched text color so labels stay legible. Highlight at most 1 core gate or focus node with a subtle low-opacity tint (`fill:#ef4444,fill-opacity:0.08`) and dashed stroke; never flood boxes with solid fills.
- **Syntax safety:** Double-quote every node label containing parentheses, colons, slashes, or other special characters (e.g., `a["L1 Static HTML (<=150 lines)"]`). Avoid HTML tags such as `<br/>` in labels; keep labels short on one line, or use a Mermaid Markdown string with a real newline inside backticks when one node genuinely carries two lines—never split one conceptual step or gate into two nodes just to wrap text. Keep `classDef` property values comma-free (e.g., `fill:#ef4444,fill-opacity:0.08`, never `rgba(...)`).

Minimal copyable L0 `flowchart TD` skeleton (default for theme-aware viewers; add `color:#...` from the matching dark/light palette when theme is known, or pair `fill:#f8fafc,color:#0f172a` if a viewer may mismatch canvas and Mermaid theme):

```mermaid
flowchart TD
    A["Source Edit"]:::std --> B["Build Mirror"]:::std --> C{"CI Gate (PR)"}:::gate
    C --> D["Ready to Ship"]:::std
    C -.-> E["Drift / Stop"]:::muted
    classDef std fill:transparent,stroke:#64748b,stroke-width:1px
    classDef muted fill:transparent,stroke:#64748b,stroke-width:1px,stroke-dasharray:3 3
    classDef gate fill:#ef4444,fill-opacity:0.08,stroke:#ef4444,stroke-width:1px,stroke-dasharray:4 3
```

## L1 — Seven Non-Card CSS Idioms (Replacing Card Soup)

For everyday architecture topology and 2–4 option comparisons, stay on the **L0 fast path** (native Mermaid or a compact hairline Markdown table). Step up to L1 HTML only when Mermaid/Markdown genuinely cannot express tight layout, strict row/column alignment, or physical boundary seams cleanly—or when the user asks for richer visual layout or a decision brief. Keep everyday L1 visuals static CSS by default and pick the form that fits the structure:

1. **Milestone rail + vertical gate bar:** Stage roadmaps, approval gates, pipelines—place milestones along a horizontal rail and mark the gate or cutoff directly with a high-contrast vertical bar.
2. **Tightly-stacked strata + boundary seam:** Layered architectures, decoupling seams, single-writer contracts—stack layers with `gap: 0`, left accent stripes, and a crisp seam line where layers meet.
3. **Hairline comparison ledger:** 2–4 option tradeoffs—borderless hairline table with no rounded outer cards; mark the recommended column only with a `2px` top accent rule and faint tint.
4. **Proportional bars + ceiling mark:** Size, latency, or token budgets—pair `font-variant-numeric: tabular-nums` figures with a vertical red ceiling line so thresholds read at a glance.
5. **Row-aligned before → after split:** Root cause → fix, refactor diffs, rule corrections—align old and new rows horizontally line by line instead of forcing eye jumps between two separate cards.
6. **Left-rail indented tree:** Directory trees, ownership hierarchies, one-way link trees—use `border-left: 2px` guide rails with indentation to show containment.
7. **Contradiction-centered unified mechanism comparison:** Multi-option comparisons—draw competing approaches in one shared flow or structure showing **under what conditions each approach holds, where it breaks down in practice, and what we take versus leave**, replacing dense multi-column text tables and zero-value interactive chrome while keeping concise plain-text Markdown as the source of truth.

L1 interactivity, security, and delivery rules:

- **Static by default; bounded local `<script>`:** Keep everyday L1 visuals static HTML/CSS. Allow lightweight local in-memory `<script>` (tabs, filters, toggles, simple formula/slider calculators) only when the user asks for interactive exploration or a tiny local toggle/calculation clearly beats static text—stay within ≤150 lines and **zero SVG** (never hand-code sprawling custom SVG plotting engines from scratch in everyday turns; for complex interactive charts or decks, hand off to an installed `visual-explainer` skill (L2) if available, or deliver a standalone static artifact / L0 diagram directly).
- **Zero external network loads (security guardrail):** Emit fully self-contained inline HTML/CSS/JS only—no external URLs, CDNs, `<script src>`, `fetch()`, or `XMLHttpRequest`.
- **Safe DOM updates (security guardrail):** Render dynamic text with `textContent` and safe DOM APIs; never assemble untrusted repository or web text via `innerHTML`.
- **Write once, pass `path`:** For non-trivial HTML (>50–60 lines or containing `<script>`), write the HTML once to a local temp/scratch `.html` file outside the repo and pass that same `path` to both `html_preview` and `html_render`; do not re-emit the entire HTML string inline twice.
- **Single-pass `728px` preview exit:** On hosts with inline HTML preview/render (e.g., T3 Code), run one `html_preview` check at `728px` width. If `consoleMessages` is empty and `contentHeight` is reasonable, call `html_render` immediately without reading the preview PNG image; inspect the screenshot only when console errors or suspicious height/layout appear, and avoid repetitive pixel tweaking.

## Hard Guardrails & Completion Check

- **Anti-card rule:** Never wrap every concept in rounded bordered cards by default; allow lightweight cards only when items are genuinely independent peer status units (such as a status board).
- **Post-visual prose reduction:** After an L0 Mermaid or L1 HTML visual, write only the **core verdict** and **1–2 human decision points**—never restate what the diagram already shows.
- **Strict Agent-to-Agent plain-text guardrail:** Never draw Mermaid or HTML visuals in Agent-to-Agent messages (briefs, receipts, `[FYI]` / `[Need Action]`, review comments).
- **L0 completion check:** Diagram type and orientation fit the structure and pane width; regular `flowchart` nodes apply `fill:transparent` and restrained `classDef` styling (not bare default boxes, unless an unstyled topology was explicitly requested) while keeping text readable on the target theme(s) and highlighting at most 1 core gate/focus node; syntax is valid (special characters quoted, no HTML tags, single concepts not split into separate nodes just to wrap lines); and post-visual prose does not repeat the diagram.
- **L1 completion check:** Step-up over the L0 fast path is justified; ≤150 lines of self-contained HTML/CSS using host semantic CSS variables (light/dark safe, zero SVG; static by default, or lean local in-memory `<script>` only when triggered); zero external network loads and safe DOM updates (`textContent`, no untrusted `innerHTML`); non-trivial HTML written once to a local temp/scratch `.html` file outside the repo and passed by `path` through a single `728px` `html_preview` → `html_render` (skipping PNG image inspection when `consoleMessages` is empty and `contentHeight` is reasonable). On clients without inline HTML render, degrade to L0 Mermaid only when the client renders Mermaid, or to a compact hairline Markdown table / indented tree on plain-text terminals—never emit raw Mermaid code as a plain-text fallback and never claim HTML was rendered.

For evaluation cases, see `references/evaluation.md`.
