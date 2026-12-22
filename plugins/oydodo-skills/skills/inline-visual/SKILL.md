---
name: inline-visual
description: "Proactively draw inline visuals for humans: multi-dimensional relations, architecture, boundaries, flows, states, roadmaps, tradeoffs, multi-turn design/exploration discussions. Default: native Mermaid (L0—read before drawing); zero-SVG non-card HTML (L1) only if Mermaid fights layout. Skip brief Q&A, receipts, mechanical edits, A2A HTML (Mermaid specs ok), standalone full-page reports/decks."
---

# Inline Visual

**Core rule:** Let the visual carry the skeleton; keep prose after it to the core verdict and 1–2 human decision points. Draw proactively for humans on multi-dimensional structure, match form to real structure, and never default to rounded card soup or hand-drawn SVG.

## 4-Tier Visual Ladder

| Tier | When to use | Delivery & boundary |
| :--- | :--- | :--- |
| **Plain-text & A2A** | Brief Q&A, receipts, mechanical edits, **Agent-to-Agent traffic** (briefs, receipts, `[FYI]`/`[Need Action]`, reviews, handoffs) | Plain Markdown; **no rendered L1/L2 HTML visuals** (see A2A guardrail below) |
| **L0 — Mermaid / table (default)** | Architecture, 2–4 option tradeoffs, flows, branches, sequences, states, ER/class, quadrants, timelines, charts, mindmaps | Native ```` ```mermaid ```` or hairline Markdown table (zero tool cost; renders in T3 Code/Obsidian/GitHub; on plain-text terminals without Mermaid render, use a hairline table or indented tree—never raw Mermaid) |
| **L1 — Non-card HTML (if L0 fights layout)** | Rails/gates, stacked strata/seams, ledgers, ceiling bars, before → after splits, trees, unified mechanism comparisons | Only when L0 fights layout or user requests richer layout / decision brief. **Read `references/l1-html.md` first** (7 idioms, ≤150 lines, zero SVG, security & `728px` single-pass delivery) |
| **L2 — Full-page** | Standalone reports, complex data viz, slide decks | Hand off to `visual-explainer` if installed; else build a standalone HTML page (if file output exists) or Markdown + L0 diagrams—never claim an uncreated file |

## L0 — Native Mermaid Craft

Match diagram type to structure instead of forcing `flowchart`:
- Flows/topology/branches → `flowchart TD`/`LR` | Calls → `sequenceDiagram` | States/lifecycles → `stateDiagram-v2`
- Entities/classes → `erDiagram`/`classDiagram` | 2D tradeoffs/roadmaps/charts/hierarchies → `quadrantChart`/`timeline`/`xychart-beta`/`mindmap`

Layout, color, and syntax rules:
- **Prevent tiny text:** Prefer `flowchart TD` in narrow panes or >3-node multi-group graphs; use `LR` only for short flows in wide docs. Keep labels ~8–12 chars/line; if still shrunken, add frontmatter or `%%{init: {'themeVariables': {'fontSize': '15px'}, 'flowchart': {'nodeSpacing': 32, 'rankSpacing': 36, 'padding': 12}}}%%`.
- **Transparent nodes:** On `flowchart`, style regular nodes via `classDef` with `fill:transparent,stroke:#64748b,stroke-width:1px` (skip only on unsupported types or explicit unstyled requests). With known theme, differentiate roles by **text color** (≤3–4 calm colors)—dark: `#34d399` (done), `#60a5fa` (main), `#fbbf24` (warn), `#f87171` (gate), `#94a3b8` (muted); light: `#047857`, `#1d4ed8`, `#b45309`, `#b91c1c`, `#475569`. On theme-aware viewers (T3 Code/Obsidian/GitHub) with unknown theme or portable docs, omit `color:` to inherit foreground; if a dark canvas may pair with Mermaid's `default` theme, use `fill:#f8fafc,color:#0f172a` or explicit theme-matched text. Highlight ≤1 focus/gate node (`fill:#ef4444,fill-opacity:0.08` + dashed stroke); never flood boxes with solid fills.
- **Syntax safety:** Double-quote labels with `()`, `:`, `/`, or special chars (`a["L1 HTML (<=150 lines)"]`). Avoid `<br/>`; use short lines or real newlines inside Mermaid Markdown backticks—never split one concept into two nodes to wrap. Keep `classDef` comma-free (`fill:#ef4444,fill-opacity:0.08`, never `rgba(...)`).

```mermaid
flowchart TD
    A["Source Edit"]:::std --> B["Build Mirror"]:::std --> C{"CI Gate (PR)"}:::gate
    C --> D["Ready to Ship"]:::std
    C -.-> E["Drift / Stop"]:::muted
    classDef std fill:transparent,stroke:#64748b,stroke-width:1px
    classDef muted fill:transparent,stroke:#64748b,stroke-width:1px,stroke-dasharray:3 3
    classDef gate fill:#ef4444,fill-opacity:0.08,stroke:#ef4444,stroke-width:1px,stroke-dasharray:4 3
```

## Hard Guardrails & Completion Check

- **Anti-card:** No rounded bordered cards by default; allow lightweight cards only for independent peer status units (e.g., status boards).
- **Post-visual prose:** Write only the **core verdict** and **1–2 human decision points**—never restate the diagram.
- **Strict A2A HTML guardrail:** Never send rendered L1/L2 HTML visuals in A2A traffic (fenced HTML code/patches/data allowed; dense Mermaid source or compact tables allowed for specs/topologies; keep routine short receipts plain text with zero decorative diagrams).
- **L0 check:** Type/orientation fit pane; regular `flowchart` nodes use `fill:transparent` + restrained `classDef` (unless unstyled), stay legible, highlight ≤1 gate; valid syntax (quoted special chars, no HTML tags, no artificial splits); no repeated prose.
- **L1 check:** Verify against `references/l1-html.md` (≤150 lines, zero SVG, no external loads, `textContent` DOM, temp `.html` `path`, single-pass `728px` `html_preview` → `html_render`). Without inline HTML render, fall back to L0 Mermaid (if rendered) or hairline table/tree on plain-text terminals—never raw Mermaid or unrendered HTML claims.

References: `references/l1-html.md` (L1 idioms, security & delivery), `references/evaluation.md`.
