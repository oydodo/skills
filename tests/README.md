# Evaluation

Automated tests in `tests/test_*.py` verify **mechanical build, schema, packaging, hook runtime, and CI contracts** only (never prose substring locks on Skill instructions). Behavioral routing and real-world effectiveness remain manual or blinded evaluations.

- [Build & registry contracts](test_build_plugins.py) verify `registry/skills.yaml` as the single source of truth against every `skills/*/` directory (catching unregistered orphans and validating YAML frontmatter + `agents/openai.yaml`), confirm maintained skill bodies, invocation policy (4 L3 explicit-only skills: `codegraph`, `context-audit`, `external-tools`, `skill-composer`; 11 auto-triggered), and zero stale `licenses/` files in mirrors, unit-test `normalized_skill()` strict validation, verify `--list-submodules` empty output, validate `.github/workflows/verify-plugins.yml` mirror-guard and release-bump step ordering, and test `check_release_bump()` across git scenarios.
- [External manifest contract](test_external_registry.py) verifies `registry/external.yaml` structure, user-confirmation execution gate, strict disjointness from `registry/skills.yaml`, absence of all 11 migrated third-party skills from `registry/skills.yaml` and generated mirrors, `ponytail` upstream default-mode preservation, `mattpocock/skills` strict 7-skill allowlist (no full-repo install), active status of the 2 writing upstreams, plain-link `references` (`deepseek-harness`), and the three-layer boundary keeping `external-tools` in `registry/skills.yaml` while preventing default-uninstalled heavy tools (`craft-anything`) from leaking into `registry/external.yaml` or `core/hooks.json`.
- [Pi Package contract](test_pi_package.py) verifies that repo-root `package.json` exposes the generated `.agents/skills` through Pi's `pi.skills` field without defining executable extensions or install scripts. `pi install git:github.com/oydodo/skills` and `pi update --extensions` must still be tested in a live Pi client.
- [Portable `.agents` distribution tests](test_portable_agents.py) verify the one-level Skill entrypoints in `.agents/skills/`, hash parity with the Plugin output (including maintained reference assets and `interview-me/LICENSE`), preservation of `.agents/plugins/marketplace.json`, explicit-only metadata (`codegraph`, `context-audit`, `external-tools`, `skill-composer`), deterministic ZIP reproducibility, and rejection/pruning of unregistered files. These are **filesystem and packaging checks**; native discovery/triggering in Codex, Pi, and DSH still requires manual runtime testing. Avoid activating the same Skill through both the native directory and a plugin in the same scope.
- [Core SessionStart / SubagentStart Hook tests](test_core_hook.py) exercise both fail-open POSIX shell hooks (`SessionStart` plain text and `SubagentStart` `hookSpecificOutput.additionalContext` JSON with special-character escaping and `SIGPIPE` tolerance) under missing/empty/unreadable core files, failing binaries, closed stdout pipes, and both Plugin-root environment variable forms, verify build-time UTF-8/no-NUL validation in `copy_core()`, verify the always-on `core/soul.md` canonical pointers and byte budget, and check bundled asset parity and `CHANGELOG.md` version alignment. In CI, run these tests **after** rebuilding generated Plugin assets. These are command-level checks, not proof of actual Codex/Claude Code hook invocation.
- [Upstream monitor contract](test_upstream_monitor.py) verifies zero Git submodules (`git ls-files --stage` contains no `160000` gitlinks, `.gitmodules` and `scripts/checkout-dsh-skills.sh` absent) and ensures `.github/dependabot.yml` is omitted when zero curated submodules exist (or tracks curated submodules exactly without `auto-merge` if any are reintroduced).
- [CodeGraph skill tests](test_codegraph_skill.py) verify frontmatter, `agents/openai.yaml`, registry entry, packaged `references/upstream.md` parity, and absence of auto-install commands from `core/hooks.json`. Its CLI/MCP is external, so packaging tests do not establish that an Agent has actually indexed or queried a repository.

[Positive and negative routing cases](core-routing.md) and per-skill `references/evaluation.md` files remain **manual acceptance checks**; static tests do not prove actual client triggering. Formal version history and design rationale live in [CHANGELOG.md](../CHANGELOG.md), which is published with each Plugin ZIP.

Use [crux-first-reasoning behavioral test cases](../skills/crux-first-reasoning/references/evaluation.md) as a **manual** A/B protocol, not as a performance benchmark.

Compare the same model and prompts in three setups:

- A: existing writing skills only (baseline);
- B: A + `skills/independent-judgment/`;
- C: B + `skills/crux-first-reasoning/`.

Score whether outputs identify the dominant goal-relative constraint, distinguish secondary factors, explain decisive evidence, and only then prioritize decision-changing uncertainties; also assess calibration, independence, evidence-driven revision, and reader understanding. Apply the same rubric to all compared outputs; historical scores need re-scoring after criteria change. Record effects across multiple rounds, not just response length. Do not claim validation before testing.

Latest exploratory report: [ChatGPT dogfood — 2026-10-28](chatgpt-dogfood-2026-10-28.md). Package checks are separate from account installation and routing A/B tests.

Mac install smoke test: [ChatGPT desktop Plugin install — 2026-10-29](chatgpt-plugin-install-2026-10-29.md). It verifies 8 bundled entrypoints and enabled config, not cloud sync or auto-routing.

Runtime smoke test after workspace import: [ChatGPT Plugin runtime, 2026-10-29](chatgpt-plugin-runtime-2026-10-29.md). Verifies ChatGPT 8/8 discovery, 14/14 supporting files and helper script; documents the unresolved legacy-name conflict and untested prompt routing.

Actual automatic-trigger dogfood: [2026-10-29 end-to-end routing](chatgpt-plugin-auto-trigger-2026-10-29.md). Six Plugin Skill names confirmed by executed Skill-file reads, one negative control, and local-installation shadowing for the two writing categories.
