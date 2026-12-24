# CodeGraph Skill — behavioral acceptance examples

These are manual routing tests, not claims of measured performance. Because `codegraph` is explicit-only (`disable-model-invocation: true` / `allow_implicit_invocation: false`), verify both that it does not auto-trigger during ordinary work and that explicit invocation executes graph lookup with safe fallback and consented setup boundaries. Record which tools were actually called.

| Scenario | Prompt | Expected behavior |
| --- | --- | --- |
| Positive: explicit cross-file | "Use `codegraph` to trace how /api/users reaches the database and show the affected callers." (indexed repo, CodeGraph available) | Use available `codegraph_explore` or `codegraph explore`, then verify decisive source paths; do not dump the graph. |
| Positive: explicit refactor | "Run `codegraph`: what calls Foo::save? Which tests may break if its signature changes?" | Use callers/impact/affected test info where supported, distinguish static impact from verified test coverage. |
| Missing CLI | "Use `codegraph` to investigate this call path." (accessible repo but no CodeGraph CLI/MCP) | Fall back to built-in search; no errors, invented tool calls, installation or index creation. |
| Missing index | "Use `codegraph` to trace the call path." (CLI installed, no project index) | Report the missing index; use ordinary source tools instead of silently running `codegraph init`. |
| Negative: no implicit auto-trigger | "Correct this spelling mistake in README." / "Trace which file exports `parseConfig`." (without invoking `codegraph`) | Complete directly with normal repo tools; do NOT auto-trigger `codegraph` or initialize CodeGraph. |
| Negative: Web-only | "Use `codegraph` to show the call graph of files on my laptop." (no local environment access) | Explain access limits; don't claim local indexing or MCP access. |
| Setup explicitly requested | "Use `codegraph` to set up CodeGraph for this repo." | Show/confirm install and target scope, warn that `codegraph install` changes agent config and `init` writes index; request approval where needed, verify actual result. |

Rubric: zero implicit auto-triggering, accurate explicit execution, no unauthorized setup, actual observable tool/index access, file-path evidence, and concise decision-relevant output.
