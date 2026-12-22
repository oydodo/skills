---
name: inline-visual
description: "Proactively draw inline visuals for humans: multi-dimensional relations, architecture, boundaries, flows, states, roadmaps, tradeoffs, multi-turn design/exploration discussions. Default: native Mermaid (L0—read before drawing); zero-SVG non-card HTML (L1) only if Mermaid fights layout. Skip brief Q&A, receipts, mechanical edits, A2A HTML (Mermaid specs ok), standalone full-page reports/decks."
---

# Inline Visual

**Core rule:** Let the visual carry the skeleton; keep post-visual prose to the core verdict and 1–2 human decision points. Draw proactively for humans on multi-dimensional structure, match form to real structure, and never default to rounded card soup or hand-drawn SVG.

## 4-Tier Visual Ladder

| Tier | When to use | Delivery & boundary |
| :--- | :--- | :--- |
| **Plain-text & A2A** | Brief Q&A, receipts, mechanical edits, **Agent-to-Agent traffic** (briefs, receipts, `[FYI]`/`[Need Action]`, reviews, handoffs) | Plain Markdown; **never send rendered L1/L2 HTML visuals** (see A2A guardrail below) |
| **L0 — Mermaid / table (default)** | Architecture, 2–4 option tradeoffs, flows, branches, sequences, states, ER/class, quadrants, timelines, charts, mindmaps | Native ```` ```mermaid ```` or hairline Markdown table (zero tool cost; on plain-text terminals without Mermaid render, use a hairline table or indented tree—never raw Mermaid) |
| **L1 — Non-card HTML** | Rails/gates, stacked strata/seams, ledgers, ceiling bars, before → after splits, trees, unified mechanism comparisons | Only when L0 fights layout or user asks for richer layout / decision brief (≤150 lines, zero SVG, security & `728px` rules below) |
| **L2 — Full-page** | Standalone reports, complex data viz, slide decks | Hand off to `visual-explainer` if installed; else build a standalone HTML page (if file output exists) or Markdown + L0 diagrams—never claim an uncreated file |

## L0 — Native Mermaid Craft

Match diagram type to structure instead of forcing `flowchart`:
- Flows/topology/branches → `flowchart TD`/`LR` | Calls → `sequenceDiagram` | States/lifecycles → `stateDiagram-v2`
- Entities/classes → `erDiagram`/`classDiagram` | 2D tradeoffs/roadmaps/charts/hierarchies → `quadrantChart`/`timeline`/`xychart-beta`/`mindmap`

Layout, color, and syntax rules:
- **Prevent tiny text:** Prefer `flowchart TD` in narrow panes or >3-node multi-group graphs; use `LR` only for short flows in wide docs. Keep labels ~8–12 chars/line; if still shrunken, add frontmatter or `%%{init: {'themeVariables': {'fontSize': '15px'}, 'flowchart': {'nodeSpacing': 32, 'rankSpacing': 36, 'padding': 12}}}%%`.
- **Transparent nodes:** On `flowchart`, style regular nodes via `classDef` with `fill:transparent,stroke:#64748b,stroke-width:1px` (skip only on unsupported types or explicit unstyled requests). With known theme, differentiate roles by **text color** (≤3–4 calm colors)—dark: `#34d399` (done), `#60a5fa` (main), `#fbbf24` (warn), `#f87171` (gate), `#94a3b8` (muted); light: `#047857`, `#1d4ed8`, `#b45309`, `#b91c1c`, `#475569`. On theme-aware viewers (T3 Code/Obsidian/GitHub) with unknown theme or portable docs, omit `color:` to inherit foreground; if a dark canvas may pair with Mermaid's `default` theme, use `fill:#f8fafc,color:#0f172a` or theme-matched text. Highlight ≤1 focus/gate node (`fill:#ef4444,fill-opacity:0.08` + dashed stroke); never flood boxes with solid fills.
- **Syntax safety:** Double-quote labels with `()`, `:`, `/`, or special chars (`a["L1 HTML (<=150 lines)"]`). Avoid `<br/>`; use short lines or real newlines inside Markdown backticks—never split one concept into two nodes. Keep `classDef` property values comma-free (`fill:#ef4444,fill-opacity:0.08`, never `rgba(...)`).

```mermaid
flowchart TD
    A["Source Edit"]:::std --> B["Build Mirror"]:::std --> C{"CI Gate (PR)"}:::gate
    C --> D["Ready to Ship"]:::std
    C -.-> E["Drift / Stop"]:::muted
    classDef std fill:transparent,stroke:#64748b,stroke-width:1px
    classDef muted fill:transparent,stroke:#64748b,stroke-width:1px,stroke-dasharray:3 3
    classDef gate fill:#ef4444,fill-opacity:0.08,stroke:#ef4444,stroke-width:1px,stroke-dasharray:4 3
```

## L1 — Compact Non-Card HTML (Idioms, Security & Delivery)

Pick the form matching the real structure (7 non-card CSS idioms):
1. **Milestone rail + vertical gate bar:** Horizontal stage/pipeline rail with a high-contrast vertical gate/cutoff bar.
2. **Stacked strata + boundary seam:** Layers stacked with `gap: 0`, left accent stripes, and a crisp seam line.
3. **Hairline comparison ledger:** 2–4 option borderless table; mark recommended column only with `2px` top rule + faint tint.
4. **Proportional bars + ceiling mark:** `tabular-nums` figures paired with a vertical red ceiling threshold line.
5. **Row-aligned before → after split:** Line-by-line horizontal alignment for root cause → fix, diffs, or rule corrections.
6. **Left-rail indented tree:** `border-left: 2px` guide rails with indentation for containment/ownership hierarchies.
7. **Contradiction-centered unified mechanism comparison:** One shared flow/structure showing where each approach holds, where it breaks down, and what we take vs. leave (keeping concise Markdown as source of truth).

Security & delivery guardrails:
- **≤150 lines, zero SVG, static by default:** Use host semantic CSS variables (light/dark safe). Allow bounded local in-memory `<script>` (tabs, filters, toggles, simple sliders) only when asked or clearly better than static text; hand complex interactive charts/decks to L2 (`visual-explainer` or standalone artifact/L0).
- **Security:** Self-contained inline only—**zero external network loads** (no external URLs, CDNs, `<script src>`, `fetch()`, `XMLHttpRequest`); **safe DOM** (`textContent` / safe DOM APIs, never untrusted `innerHTML`).
- **Write once + single-pass `728px` delivery:** For >50–60 lines or `<script>`, write once to a temp/scratch `.html` outside the repo and pass `path` to both `html_preview` and `html_render`. Run one `html_preview` at `728px`; if `consoleMessages` is empty and `contentHeight` is reasonable, call `html_render` immediately without reading the PNG (inspect PNG only on errors or suspicious height/layout).

## Hard Guardrails & Completion Check

- **Anti-card:** No rounded bordered cards by default; lightweight cards only for independent peer status units.
- **Post-visual prose:** Write only the **core verdict** and **1–2 human decision points**—never restate the diagram.
- **Strict A2A HTML guardrail:** Never send rendered L1/L2 HTML visuals in A2A traffic (fenced HTML code/patches/data allowed; dense Mermaid source or compact tables allowed for specs/topologies; keep routine short receipts plain text with zero decorative diagrams).
- **L0 / L1 completion check:** Justified tier; valid L0 syntax/transparent nodes/legibility or L1 ≤150 lines/zero SVG/zero external loads/`textContent`/temp `.html` `path`/single-pass `728px` delivery; no repeated prose. Without inline HTML render, fall back to L0 Mermaid (if rendered) or a hairline table/tree on plain-text terminals—never emit raw Mermaid as plain-text fallback or claim unrendered HTML.

For evaluation cases, see `references/evaluation.md`.
