"""Mechanical contracts for registry/skills.yaml, build_plugins.py, and CI guards."""
from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

import yaml

from scripts.build_plugins import (
    FORBIDDEN_LEGACY_KEYS,
    GENERATED_DIRS,
    GENERATED_FILES,
    MANIFESTS,
    PORTABLE_DIRS,
    PORTABLE_FILES,
    VALID_DOMAINS,
    VALID_INVOCATIONS,
    auto_description_stats,
    catalog,
    check_release_bump,
    normalized_skill,
    source_modules,
    validate_external_boundaries,
    validate_invocation_policy,
)

ROOT = Path(__file__).resolve().parents[1]


class BuildAndRegistryContractTest(unittest.TestCase):
    def test_registry_and_maintained_skills_dirs_and_metadata(self):
        skills_doc, entries = catalog()
        registry_by_name = {entry["name"]: entry for entry in entries}
        self.assertTrue(entries, "registry/skills.yaml must not be empty")
        self.assertEqual(len(entries), len(registry_by_name), "Duplicate names in registry/skills.yaml")
        self.assertGreaterEqual(skills_doc.get("version", 0), 33)
        self.assertNotIn("auto_budget", skills_doc, "Artificial auto_budget caps should not live in registry/skills.yaml")
        self.assertEqual(len(entries), 18)
        for name, expected_domain in (
            ("design-principles", "cognition"),
            ("project-goals", "cognition"),
            ("empirical-research", "investigation"),
        ):
            self.assertIn(name, registry_by_name)
            self.assertEqual(registry_by_name[name]["domain"], expected_domain)
            self.assertEqual(registry_by_name[name]["invocation"], "auto")

        for name, entry in registry_by_name.items():
            with self.subTest(registered_skill=name):
                self.assertIn(entry["domain"], VALID_DOMAINS)
                self.assertIn(entry["invocation"], VALID_INVOCATIONS)
                self.assertTrue(FORBIDDEN_LEGACY_KEYS.isdisjoint(entry))
                self.assertTrue(
                    (ROOT / entry["skill_path"] / "SKILL.md").is_file(),
                    f"Missing SKILL.md for {name}",
                )

        # Every directory under skills/*/ must match a maintained entry in registry/skills.yaml.
        maintained_in_registry = {
            name: entry for name, entry in registry_by_name.items() if entry["source"] == "maintained"
        }
        skills_dirs = {
            path.name
            for path in (ROOT / "skills").iterdir()
            if path.is_dir() and not path.name.startswith(".")
        }
        self.assertEqual(
            skills_dirs,
            set(maintained_in_registry),
            "skills/*/ directories drifted from maintained entries in registry/skills.yaml",
        )
        for name, entry in sorted(maintained_in_registry.items()):
            with self.subTest(maintained_skill=name):
                self.assertEqual(entry["skill_path"], f"skills/{name}")
                skill_dir = ROOT / "skills" / name
                skill_md = skill_dir / "SKILL.md"
                openai_yaml = skill_dir / "agents" / "openai.yaml"
                self.assertTrue(skill_md.is_file(), f"Missing {skill_md}")
                self.assertTrue(openai_yaml.is_file(), f"Missing {openai_yaml}")

                match = re.match(r"\A---[ \t]*\n([\s\S]*?)\n---[ \t]*\n", skill_md.read_text(encoding="utf-8"))
                self.assertIsNotNone(match, f"Missing frontmatter in {skill_md}")
                header = yaml.safe_load(match.group(1))
                self.assertEqual(header["name"], name)
                self.assertTrue(isinstance(header.get("description"), str) and header["description"].strip())

                meta = yaml.safe_load(openai_yaml.read_text(encoding="utf-8"))
                self.assertTrue(meta["interface"]["display_name"])
                self.assertTrue(meta["interface"]["short_description"])

    def test_maintained_skills_preserve_body_invocation_policy_and_clean_mirrors(self):
        _, entries = catalog()
        self.assertTrue(entries)
        self.assertTrue(
            all(entry["source"] == "maintained" for entry in entries),
            "Main bundle registry/skills.yaml must contain only maintained skills",
        )
        self.assertEqual(source_modules(), [])

        list_submodules = subprocess.check_output(
            [sys.executable, str(ROOT / "scripts/build_plugins.py"), "--list-submodules"],
            text=True,
        )
        self.assertEqual(list_submodules, "")

        # Single-source invocation & external boundary gates + objective auto-description telemetry.
        stats = auto_description_stats()
        validate_invocation_policy(check_mirrors=True)
        validate_external_boundaries()

        explicit_only = {entry["name"] for entry in entries if entry["invocation"] == "manual"}
        auto_skills = {entry["name"] for entry in entries if entry["invocation"] == "auto"}
        self.assertEqual(len(auto_skills), 13)
        self.assertEqual(len(explicit_only), 5)
        self.assertEqual(stats["total_count"], len(entries))
        self.assertEqual(stats["auto_count"], len(auto_skills))
        self.assertEqual(stats["manual_count"], len(explicit_only))
        self.assertEqual(stats["total_auto_chars"], sum(stats["per_skill"].values()))
        self.assertGreater(stats["total_auto_chars"], 0)
        self.assertEqual(set(stats["per_skill"]), auto_skills)

        check_output = subprocess.check_output(
            [sys.executable, str(ROOT / "scripts/build_plugins.py"), "--check"],
            text=True,
        )
        self.assertIn(
            f"{len(entries)} skills ({stats['auto_count']} auto, {stats['total_auto_chars']}c auto descriptions)",
            check_output,
        )

        for entry in entries:
            name = entry["name"]
            original = (ROOT / entry["skill_path"] / "SKILL.md").read_text(encoding="utf-8")
            original_body = re.split(r"\A---[ \t]*\r?\n[\s\S]*?\r?\n---[ \t]*\r?\n", original, maxsplit=1)[1]
            for target_root in (f".agents/skills/{name}", f"plugins/oydodo-skills/skills/{name}"):
                with self.subTest(skill=name, target=target_root):
                    generated = (ROOT / target_root / "SKILL.md").read_text(encoding="utf-8")
                    match = re.match(r"\A---[ \t]*\n([\s\S]*?)\n---[ \t]*\n", generated)
                    self.assertIsNotNone(match, f"Missing generated frontmatter for {name}")
                    header = yaml.safe_load(match.group(1))
                    self.assertEqual(header["name"], name)
                    self.assertTrue(isinstance(header.get("description"), str) and header["description"].strip())
                    self.assertEqual(original_body, generated[match.end():])

                    meta = yaml.safe_load((ROOT / target_root / "agents/openai.yaml").read_text(encoding="utf-8"))
                    if name in explicit_only:
                        self.assertIs(header.get("disable-model-invocation"), True)
                        self.assertIs(meta["policy"]["allow_implicit_invocation"], False)
                    else:
                        self.assertNotIn("disable-model-invocation", header)
                        self.assertIsNot(meta.get("policy", {}).get("allow_implicit_invocation"), False)

        # Pure self-maintained bundle has no third-party license files under licenses/.
        for lic_dir in (ROOT / "plugins/oydodo-skills/licenses", ROOT / ".agents/licenses"):
            if lic_dir.exists():
                self.assertEqual([p for p in lic_dir.iterdir() if p.is_file()], [])

    def test_auto_description_stats_and_orthogonal_schema(self):
        def write_skill(repo: Path, name: str, description: str, *, manual: bool = False) -> None:
            sdir = repo / "skills" / name
            (sdir / "agents").mkdir(parents=True, exist_ok=True)
            dmi_line = "disable-model-invocation: true\n" if manual else ""
            (sdir / "SKILL.md").write_text(
                f"---\nname: {name}\ndescription: >-\n  {description}\n{dmi_line}---\nBody\n",
                encoding="utf-8",
            )
            policy_block = (
                "policy:\n  allow_implicit_invocation: false\n"
                if manual
                else "policy:\n  allow_implicit_invocation: true\n"
            )
            (sdir / "agents/openai.yaml").write_text(
                f"interface:\n  display_name: {name}\n  short_description: desc\n{policy_block}",
                encoding="utf-8",
            )

        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / "registry").mkdir()
            # 13 auto skills totaling > 4000 chars + 1 manual skill -> objective stats report without artificial cap failure.
            skills_list = []
            for idx in range(13):
                sname = f"auto-skill-{idx}"
                write_skill(repo, sname, "A" * 350, manual=False)
                skills_list.append({
                    "name": sname,
                    "source": "maintained",
                    "domain": "cognition",
                    "invocation": "auto",
                    "skill_path": f"skills/{sname}",
                })
            write_skill(repo, "manual-skill", "M" * 500, manual=True)
            skills_list.append({
                "name": "manual-skill",
                "source": "maintained",
                "domain": "engineering",
                "invocation": "manual",
                "skill_path": "skills/manual-skill",
            })

            base_doc = {"version": 33, "skills": skills_list}
            (repo / "registry/skills.yaml").write_text(yaml.safe_dump(base_doc, sort_keys=False), encoding="utf-8")
            summary = auto_description_stats(repo)
            self.assertEqual(summary["total_count"], 14)
            self.assertEqual(summary["auto_count"], 13)
            self.assertEqual(summary["manual_count"], 1)
            self.assertEqual(summary["total_auto_chars"], 13 * 350)
            self.assertNotIn("manual-skill", summary["per_skill"])

            # Negative: legacy category / capability_layer fields -> FAIL.
            legacy_doc = dict(base_doc, skills=[
                dict(base_doc["skills"][0], category="reasoning", capability_layer="cognition"),
            ])
            (repo / "registry/skills.yaml").write_text(yaml.safe_dump(legacy_doc, sort_keys=False), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, r"removed legacy classification field"):
                catalog(repo)

    def test_single_source_invocation_policy_rejects_drift(self):
        def setup_repo(
            repo: Path,
            invocation: str,
            *,
            dmi: bool,
            policy_value: object = ...,
            allow_implicit: object = ...,
        ) -> None:
            (repo / "registry").mkdir(parents=True, exist_ok=True)
            sdir = repo / "skills/demo"
            (sdir / "agents").mkdir(parents=True, exist_ok=True)
            dmi_line = "disable-model-invocation: true\n" if dmi else ""
            (sdir / "SKILL.md").write_text(
                f"---\nname: demo\ndescription: Demo skill\n{dmi_line}---\nBody\n",
                encoding="utf-8",
            )
            meta: dict[str, object] = {"interface": {"display_name": "Demo", "short_description": "Demo"}}
            if policy_value is not ...:
                meta["policy"] = policy_value
            elif allow_implicit is not ...:
                meta["policy"] = {"allow_implicit_invocation": allow_implicit}
            (sdir / "agents/openai.yaml").write_text(yaml.safe_dump(meta, sort_keys=False), encoding="utf-8")
            doc = {
                "version": 33,
                "skills": [
                    {"name": "demo", "source": "maintained", "domain": "agent-ops", "invocation": invocation, "skill_path": "skills/demo"},
                ],
            }
            (repo / "registry/skills.yaml").write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")

        cases = [
            ("manual_missing_dmi", "manual", False, ..., False, r"disable-model-invocation: true"),
            ("manual_missing_codex_policy", "manual", True, ..., ..., r"allow_implicit_invocation: false"),
            ("manual_codex_policy_true", "manual", True, ..., True, r"allow_implicit_invocation: false"),
            ("auto_with_dmi_true", "auto", True, ..., ..., r"forbids disable-model-invocation: true"),
            ("auto_with_codex_false", "auto", False, ..., False, r"forbids policy\.allow_implicit_invocation: false"),
            ("auto_policy_non_dict_str", "auto", False, "false", ..., r"invalid policy=.*expected mapping"),
            ("auto_policy_null", "auto", False, None, ..., r"invalid policy=None.*expected mapping"),
            ("manual_policy_list", "manual", True, ["false"], ..., r"invalid policy=.*expected mapping"),
            ("auto_allow_implicit_str_false", "auto", False, ..., "false", r"invalid policy\.allow_implicit_invocation=.*expected boolean"),
            ("auto_allow_implicit_int_zero", "auto", False, ..., 0, r"invalid policy\.allow_implicit_invocation=0.*expected boolean"),
            ("auto_allow_implicit_null", "auto", False, ..., None, r"invalid policy\.allow_implicit_invocation=None.*expected boolean"),
        ]
        for label, invocation, dmi, policy_val, allow_implicit, pattern in cases:
            with self.subTest(case=label), tempfile.TemporaryDirectory() as tmp:
                repo = Path(tmp)
                setup_repo(repo, invocation, dmi=dmi, policy_value=policy_val, allow_implicit=allow_implicit)
                with self.assertRaisesRegex(ValueError, pattern):
                    validate_invocation_policy(repo)

        # Positive cases: matching auto (omitted or True) and matching manual both pass.
        for label, invocation, dmi, allow_implicit in (
            ("valid_auto_omitted", "auto", False, ...),
            ("valid_auto_true", "auto", False, True),
            ("valid_manual", "manual", True, False),
        ):
            with self.subTest(case=label), tempfile.TemporaryDirectory() as tmp:
                repo = Path(tmp)
                setup_repo(repo, invocation, dmi=dmi, allow_implicit=allow_implicit)
                validate_invocation_policy(repo)

    def test_normalized_skill_strict_validation_and_manual_flag(self):
        sample = b"---\nname: sample-src\ndescription: Original desc\ndisable-model-invocation: true\n---\nBody text\n"
        generated = normalized_skill(
            sample,
            "sample-alias",
            "Overridden desc",
            source_name="sample-src",
        ).decode("utf-8")
        self.assertIn("name: sample-alias\n", generated)
        self.assertIn('description: "Overridden desc"\n', generated)
        self.assertIn("disable-model-invocation: true\n", generated)
        self.assertTrue(generated.endswith("---\nBody text\n"))

        with self.assertRaises(ValueError):
            normalized_skill(sample, "sample-alias", None)
        with self.assertRaises(ValueError):
            normalized_skill(sample, "sample-alias", None, source_name="wrong-name")
        with self.assertRaises(ValueError):
            normalized_skill(
                b"---\nname: demo\ndescription: Test\ndisable-model-invocation: manual\n---\nBody\n",
                "demo",
                None,
            )
        for invalid_source_name in ("", "   ", False, 0, [], None):
            with self.subTest(invalid_source_name=invalid_source_name):
                with self.assertRaises(ValueError):
                    normalized_skill(sample, "sample-src", None, source_name=invalid_source_name)

    def test_verify_plugins_workflow_blocks_hand_edited_mirrors_before_write(self):
        workflow = yaml.safe_load((ROOT / ".github/workflows/verify-plugins.yml").read_text(encoding="utf-8"))
        # PyYAML 1.1 parses unquoted `on:` as boolean True.
        triggers = workflow.get("on", workflow.get(True))
        pr_paths = set(triggers["pull_request"]["paths"])
        for required_path in (
            "plugins/oydodo-skills/**",
            ".agents/skills/**",
            "registry/skills.yaml",
        ):
            self.assertIn(required_path, pr_paths, f"verify-plugins.yml missing PR trigger path: {required_path}")

        steps = workflow["jobs"]["verify"]["steps"]
        check_before_write_idx = None
        write_idx = None
        bump_check_idx = None
        for idx, step in enumerate(steps):
            run = step.get("run", "")
            if "build_plugins.py --check" in run and "build_plugins.py --write" not in run and "--check-release-bump" not in run:
                check_before_write_idx = idx
            if "build_plugins.py --write" in run:
                write_idx = idx
            if "build_plugins.py --check-release-bump" in run:
                bump_check_idx = idx

        self.assertIsNotNone(write_idx, "verify-plugins.yml must keep the build_plugins.py --write step")
        self.assertIsNotNone(
            check_before_write_idx,
            "verify-plugins.yml must check PR-modified generated mirrors with --check BEFORE --write",
        )
        self.assertIsNotNone(
            bump_check_idx,
            "verify-plugins.yml must enforce version & CHANGELOG bump vs BASE_SHA after --write",
        )
        self.assertLess(check_before_write_idx, write_idx)
        self.assertLess(write_idx, bump_check_idx)

        guard_step = steps[check_before_write_idx]
        guard_run = guard_step["run"]
        self.assertIn("git diff --name-only", guard_run)
        for mirror_path in (
            *(f".agents/{item}" for item in (*PORTABLE_DIRS, *PORTABLE_FILES)),
            *(f"plugins/oydodo-skills/{item}" for item in (*GENERATED_DIRS, *GENERATED_FILES)),
        ):
            self.assertIn(mirror_path, guard_run, f"CI mirror guard missing generated path: {mirror_path}")

        bump_step = steps[bump_check_idx]
        self.assertEqual(bump_step["env"]["BASE_SHA"], "${{ github.event.pull_request.base.sha }}")
        self.assertIn('build_plugins.py --check-release-bump "$BASE_SHA"', bump_step["run"])

    def test_check_release_bump_enforces_version_and_changelog_vs_base(self):
        def git(repo: Path, *args: str) -> str:
            return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()

        def write_manifests(repo: Path, version: str, description: str = "Base desc") -> None:
            for rel in MANIFESTS:
                path = repo / "plugins" / "oydodo-skills" / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(
                    json.dumps({"name": "oydodo-skills", "version": version, "description": description}) + "\n",
                    encoding="utf-8",
                )

        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            git(repo, "init")
            git(repo, "config", "user.name", "Test")
            git(repo, "config", "user.email", "test@example.com")

            write_manifests(repo, "0.1.24")
            (repo / "plugins/oydodo-skills/README.md").write_text("# Plugin README v1\n", encoding="utf-8")
            for rel in (
                "plugins/oydodo-skills/skills/demo/SKILL.md",
                ".agents/skills/demo/SKILL.md",
            ):
                p = repo / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text("---\nname: demo\ndescription: v1\n---\nBody v1\n", encoding="utf-8")
            (repo / "CHANGELOG.md").write_text("# Changelog\n\n## [0.1.24] - 2026-12-04\n\n- Initial\n", encoding="utf-8")
            (repo / "README.md").write_text("Initial docs\n", encoding="utf-8")
            git(repo, "add", "-A")
            git(repo, "commit", "-m", "base v0.1.24")
            base_sha = git(repo, "rev-parse", "HEAD")

            # Docs-only change: zero packaged files changed -> PASS without version bump
            (repo / "README.md").write_text("Updated docs\n", encoding="utf-8")
            check_release_bump(base_sha, root=repo)

            # Editing packaged README without bumping version -> FAIL
            (repo / "plugins/oydodo-skills/README.md").write_text("# Plugin README v2\n", encoding="utf-8")
            with self.assertRaises(SystemExit) as ctx:
                check_release_bump(base_sha, root=repo)
            self.assertIn("RELEASE VERSION MUST BE NEXT PATCH", str(ctx.exception))
            (repo / "plugins/oydodo-skills/README.md").write_text("# Plugin README v1\n", encoding="utf-8")

            # Editing manifest description without bumping version -> FAIL
            write_manifests(repo, "0.1.24", description="Updated desc")
            with self.assertRaises(SystemExit) as ctx:
                check_release_bump(base_sha, root=repo)
            self.assertIn("RELEASE VERSION MUST BE NEXT PATCH", str(ctx.exception))
            write_manifests(repo, "0.1.24", description="Base desc")

            # Packaged content edited (both mirrors in sync) WITHOUT version bump -> FAIL
            for rel in (
                "plugins/oydodo-skills/skills/demo/SKILL.md",
                ".agents/skills/demo/SKILL.md",
            ):
                (repo / rel).write_text("---\nname: demo\ndescription: v2\n---\nBody v2\n", encoding="utf-8")
            with self.assertRaises(SystemExit) as ctx:
                check_release_bump(base_sha, root=repo)
            self.assertIn("RELEASE VERSION MUST BE NEXT PATCH", str(ctx.exception))

            # Skipped version (0.1.24 -> 0.1.26) -> FAIL
            write_manifests(repo, "0.1.26")
            (repo / "CHANGELOG.md").write_text(
                "# Changelog\n\n## [0.1.26] - 2026-12-05\n\n- Skipped patch\n\n## [0.1.24] - 2026-12-04\n\n- Initial\n",
                encoding="utf-8",
            )
            with self.assertRaises(SystemExit) as ctx:
                check_release_bump(base_sha, root=repo)
            self.assertIn("expected v0.1.25", str(ctx.exception))

            # Version bumped to 0.1.25 WITHOUT matching CHANGELOG entry -> FAIL
            write_manifests(repo, "0.1.25")
            (repo / "CHANGELOG.md").write_text("# Changelog\n\n## [0.1.24] - 2026-12-04\n\n- Initial\n", encoding="utf-8")
            with self.assertRaises(ValueError) as vctx:
                check_release_bump(base_sha, root=repo)
            self.assertIn("No CHANGELOG.md notes for release v0.1.25", str(vctx.exception))

            # Packaged content changed + version bumped 0.1.24 -> 0.1.25 + matching CHANGELOG -> PASS
            (repo / "CHANGELOG.md").write_text(
                "# Changelog\n\n## [0.1.25] - 2026-12-05\n\n- Updated demo\n\n## [0.1.24] - 2026-12-04\n\n- Initial\n",
                encoding="utf-8",
            )
            check_release_bump(base_sha, root=repo)


if __name__ == "__main__":
    unittest.main()
