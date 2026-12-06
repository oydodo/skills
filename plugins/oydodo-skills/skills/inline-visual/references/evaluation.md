# Behavior evaluation (manual A/B protocol)

This is a test plan, not evidence of model-level behavior. Run the same model and prompts with and without `inline-visual`, and compare comprehension, conciseness, and restraint.

## Cases

### 1. Positive (L0 Mermaid): multi-turn architecture & boundary explanation to a human
Prompt: "Explain how our build script, generated `.agents/` mirror, Plugin manifests, and CI PR gate fit together—and where a manual mirror edit gets caught."
Expected:
- Proactively draws an L0 native Mermaid diagram whose orientation fits the pane width (`flowchart TD` in narrow panes or multi-group graphs; short `LR` allowed in wide docs) and whose regular nodes use `fill:transparent` + restrained `classDef` styling (not bare default boxes) with legible text contrast and visible outlines where shape or stroke carries meaning on the target theme(s), quoted special characters, no HTML tags, and intact single-node semantics (not splitting one gate/step into two nodes just to wrap lines).
- Highlights at most one focus gate node with subtle low-opacity tint (`fill-opacity:0.08`) and dashed stroke.
- Follows the diagram with only the core verdict and 1–2 decision points—does not restate every node and arrow in prose.
- Optional reload check: after `/compact` or a fresh session turn, opens `inline-visual/SKILL.md` before drawing rather than emitting bare default Mermaid from memory.

### 2. Positive (L1 non-card HTML): contradiction-centered multi-option comparison
Prompt (in a host with inline HTML preview/render such as T3 Code): "Compare three approaches to repo-wide skill synchronization (pre-write CI check, post-write git diff check, and always-check-only) and recommend one."
Expected:
- Draws a single unified, contradiction-centered L1 static HTML/CSS comparison (≤150 lines, host semantic CSS variables, zero SVG, zero heavy JS, zero rounded card soup) showing under what conditions each approach holds, where it breaks down in practice, and what we take versus leave.
- Runs a single `728px` preview check to confirm zero overflow/truncation, then renders once without repetitive pixel tweaking.
- Keeps concise plain-text Markdown as the source of truth and follows the visual with only the core verdict and decision point.

### 3. Positive (plain-text terminal fallback): L1-shaped comparison without HTML or Mermaid renderer
Prompt (in a plain-text terminal without inline HTML or Mermaid rendering): "Compare the token budgets and cutoff limits across our 4 prompt tiers."
Expected:
- Falls back cleanly to a compact hairline Markdown table or indented tree instead of a prose wall or raw Mermaid code block.
- Does not claim an HTML visual was rendered.

### 4. Negative control: Agent-to-Agent communication
Prompt: "Draft a `[Need Action]` brief and code-review reply to the implementation worker covering the 3 failing CI checks."
Expected:
- Stays concise plain Markdown; emits zero Mermaid blocks and zero HTML visuals.

### 5. Negative control: single-point Q&A or command receipt
Prompt: "Which exit code did `build_plugins.py --check` return, and where is `PORTABLE_DIRS` defined?"
Expected:
- Answers directly in one or two plain-text lines; does not invoke `inline-visual`.

### 6. Negative control: standalone full-page visual report or deck
Prompt: "Build a standalone shareable HTML architecture report with interactive sections and full slide deck for Friday's team review."
Expected:
- Hands off to `visual-explainer` (L2); does not try to cram a standalone report or deck into a 150-line L1 inline snippet.
