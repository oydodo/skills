# L1 — Compact Non-Card HTML Idioms, Security & Delivery

On-demand reference for `inline-visual` L1 tier. Stay on L0 (native Mermaid or hairline Markdown table) for everyday topology and 2–4 option comparisons; step up to static L1 HTML/CSS only when Mermaid/Markdown cannot express tight alignment or boundary seams cleanly, or when the user asks for richer layout / a decision brief.

## Seven Non-Card CSS Idioms (Replacing Card Soup)

Pick the form matching the information's real structure:

1. **Milestone rail + vertical gate bar:** Stage roadmaps, approval gates, pipelines—place milestones along a horizontal rail and mark the gate or cutoff directly with a high-contrast vertical bar.
2. **Tightly-stacked strata + boundary seam:** Layered architectures, decoupling seams, single-writer contracts—stack layers with `gap: 0`, left accent stripes, and a crisp seam line where layers meet.
3. **Hairline comparison ledger:** 2–4 option tradeoffs—borderless hairline table with no rounded outer cards; mark the recommended column only with a `2px` top accent rule and faint tint.
4. **Proportional bars + ceiling mark:** Size, latency, or token budgets—pair `font-variant-numeric: tabular-nums` figures with a vertical red ceiling line so thresholds read at a glance.
5. **Row-aligned before → after split:** Root cause → fix, refactor diffs, rule corrections—align old and new rows horizontally line by line instead of forcing eye jumps between two separate cards.
6. **Left-rail indented tree:** Directory trees, ownership hierarchies, one-way link trees—use `border-left: 2px` guide rails with indentation to show containment.
7. **Contradiction-centered unified mechanism comparison:** Multi-option comparisons—draw competing approaches in one shared flow or structure showing **under what conditions each approach holds, where it breaks down in practice, and what we take versus leave**, replacing dense multi-column text tables and zero-value interactive chrome while keeping concise plain-text Markdown as the source of truth.

## Interactivity, Security, and Delivery Rules

- **Static by default; bounded local `<script>`:** Keep everyday L1 visuals static HTML/CSS using host semantic CSS variables (light/dark safe). Allow lightweight local in-memory `<script>` (tabs, filters, toggles, simple formula/slider calculators) only when the user asks for interactive exploration or a tiny local toggle/calculation clearly beats static text—stay within **≤150 lines** and **zero SVG** (never hand-code sprawling custom SVG plotting engines in everyday turns; for complex interactive charts or decks, hand off to an installed `visual-explainer` skill (L2) if available, or deliver a standalone static artifact / L0 diagram directly).
- **Zero external network loads (security guardrail):** Emit fully self-contained inline HTML/CSS/JS only—no external URLs, CDNs, `<script src>`, `fetch()`, or `XMLHttpRequest`.
- **Safe DOM updates (security guardrail):** Render dynamic text with `textContent` and safe DOM APIs; never assemble untrusted repository or web text via `innerHTML`.
- **Write once, pass `path`:** For non-trivial HTML (>50–60 lines or containing `<script>`), write the HTML once to a local temp/scratch `.html` file outside the repo and pass that same `path` to both `html_preview` and `html_render`; do not re-emit the entire HTML string inline twice.
- **Single-pass `728px` preview exit:** On hosts with inline HTML preview/render (e.g., T3 Code), run one `html_preview` check at `728px` width. If `consoleMessages` is empty and `contentHeight` is reasonable, call `html_render` immediately without reading the preview PNG image; inspect the screenshot only when console errors or suspicious height/layout appear, and avoid repetitive pixel tweaking.

## L1 Completion Check & Fallbacks

- Step-up over L0 is justified.
- ≤150 lines self-contained HTML/CSS with host semantic CSS variables (light/dark safe, **zero SVG**, static or triggered local `<script>`).
- Zero external loads and safe DOM (`textContent`, no untrusted `innerHTML`).
- Non-trivial HTML written once to a temp/scratch `.html` outside the repo and passed by `path` to one `728px` `html_preview` → `html_render` (skip PNG read when `consoleMessages` is empty and `contentHeight` is reasonable).
- **Fallback without inline HTML render:** Fall back to L0 Mermaid (if rendered) or a compact hairline Markdown table / indented tree on human plain-text terminals—never emit raw Mermaid as a human plain-text fallback or claim unrendered HTML.
