"""Portable .agents distribution contract for native Codex, Pi and DSH."""
from __future__ import annotations

from pathlib import Path
import shutil
import tempfile
import unittest
from unittest import mock
import zipfile

import yaml

import scripts.build_plugins as build_plugins
from scripts.build_plugins import (
    ROOT, BUNDLE, PORTABLE, catalog, parse_skill_frontmatter, portable_sig, versions,
)
from scripts.package_plugins import package_agents


class PortableAgentsTest(unittest.TestCase):
    def test_one_level_skills_are_identical_to_curated_plugin(self):
        expected = {entry["name"] for entry in catalog()[1]}
        self.assertTrue(expected)
        native = {p.parent.name for p in (PORTABLE / "skills").glob("*/SKILL.md")}
        self.assertEqual(native, expected)
        self.assertEqual(
            portable_sig(PORTABLE, from_bundle=False),
            portable_sig(BUNDLE, from_bundle=True),
        )
        self.assertEqual((PORTABLE / "SOUL.md").read_bytes(), (ROOT / "core" / "soul.md").read_bytes())
        self.assertFalse((PORTABLE / "AGENTS.md").exists(),
                         "Portable .agents mirror must not ship AGENTS.md and overwrite user files")
        self.assertTrue((PORTABLE / "plugins" / "marketplace.json").is_file(),
                        "Regeneration must preserve the existing ChatGPT marketplace")
        self.assertFalse((PORTABLE / "hooks").exists(),
                         "Native agents should not receive plugin lifecycle hooks")
        self.assertFalse((PORTABLE / ".codex-plugin").exists())
        self.assertFalse((PORTABLE / ".dsh").exists())

    def test_cross_harness_invocation_policy_and_resources(self):
        entries = catalog()[1]
        expected = {entry["name"] for entry in entries}
        manual_only = {entry["name"] for entry in entries if entry["invocation"] == "manual"}
        self.assertTrue(manual_only)
        for name in sorted(manual_only):
            with self.subTest(manual=name):
                meta = yaml.safe_load(
                    (PORTABLE / "skills" / name / "agents" / "openai.yaml")
                    .read_text(encoding="utf-8")
                )
                header, _ = parse_skill_frontmatter(
                    (PORTABLE / "skills" / name / "SKILL.md").read_bytes(),
                    name,
                )
                self.assertIs(meta["policy"]["allow_implicit_invocation"], False)
                self.assertIs(header.get("disable-model-invocation"), True)
        model_invocable = expected - manual_only
        self.assertTrue(model_invocable)
        for name in sorted(model_invocable):
            with self.subTest(model_invocable=name):
                meta = yaml.safe_load(
                    (PORTABLE / "skills" / name / "agents" / "openai.yaml")
                    .read_text(encoding="utf-8")
                )
                header, _ = parse_skill_frontmatter(
                    (PORTABLE / "skills" / name / "SKILL.md").read_bytes(),
                    name,
                )
                self.assertNotIn("disable-model-invocation", header)
                policy = meta.get("policy")
                if policy is not None:
                    self.assertIsInstance(policy, dict)
                    self.assertIsNot(policy.get("allow_implicit_invocation"), False)
        self.assertEqual(len(expected), 18)
        self.assertTrue((PORTABLE / "skills/codegraph/references/upstream.md").is_file())
        self.assertTrue((PORTABLE / "skills/evolve-agent-rules/references/blinded-check.md").is_file())
        self.assertTrue((PORTABLE / "skills/interview-me/LICENSE").is_file())
        for new_skill in ("design-principles", "project-goals", "empirical-research"):
            with self.subTest(new_elemental_skill=new_skill):
                self.assertTrue((PORTABLE / "skills" / new_skill / "references/evaluation.md").is_file())
                self.assertTrue((PORTABLE / "skills" / new_skill / "LICENSE").is_file())
                meta = yaml.safe_load(
                    (PORTABLE / "skills" / new_skill / "agents/openai.yaml").read_text(encoding="utf-8")
                )
                self.assertIs(meta["policy"]["allow_implicit_invocation"], True)

    def test_portable_zip_install_layout_and_reproducibility(self):
        version, _ = versions()
        with tempfile.TemporaryDirectory() as tmp:
            first, second = Path(tmp) / "first.zip", Path(tmp) / "second.zip"
            package_agents(first)
            package_agents(second)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            with zipfile.ZipFile(first) as z:
                files = set(z.namelist())
                expected = {entry["name"] for entry in catalog()[1]}
                self.assertEqual(
                    {path.split("/")[2] for path in files
                     if path.startswith(".agents/skills/") and path.endswith("/SKILL.md")
                     and path.count("/") == 3}, expected,
                )
                self.assertFalse(any(p.startswith(".agents/plugins/") for p in files))
                self.assertNotIn(".agents/AGENTS.md", files)
                self.assertTrue({".agents/SOUL.md", ".agents/SOURCES.md", ".agents/CHANGELOG.md"}
                                .issubset(files))
                self.assertEqual(z.read(".agents/SOUL.md"), (ROOT / "core" / "soul.md").read_bytes())
                self.assertIn(f"## [{version}]", z.read(".agents/CHANGELOG.md").decode())
                external = {entry["name"] for entry in catalog()[1]
                            if entry["source"] != "maintained"}
                self.assertFalse(external, "Main portable bundle must be self-maintained only")
                self.assertFalse(any(p.startswith(".agents/licenses/") for p in files))
                self.assertIn(".agents/skills/interview-me/LICENSE", files)
                self.assertEqual(
                    z.read(".agents/skills/interview-me/LICENSE"),
                    (ROOT / "skills/interview-me/LICENSE").read_bytes(),
                )
                for new_skill in ("design-principles", "project-goals", "empirical-research"):
                    self.assertIn(f".agents/skills/{new_skill}/LICENSE", files)
                    self.assertIn(f".agents/skills/{new_skill}/references/evaluation.md", files)

    def test_unregistered_portable_entries_fail_check_and_preserve_plugins(self):
        with tempfile.TemporaryDirectory() as tmp:
            temp_portable = Path(tmp) / ".agents"
            shutil.copytree(PORTABLE, temp_portable)
            rogue_skill = temp_portable / "skills" / "unregistered" / "SKILL.md"
            rogue_skill.parent.mkdir(parents=True)
            rogue_skill.write_text("---\nname: unregistered\ndescription: rogue\n---\n", encoding="utf-8")
            rogue_license = temp_portable / "licenses" / "unregistered-LICENSE"
            rogue_license.parent.mkdir(parents=True, exist_ok=True)
            rogue_license.write_text("rogue license", encoding="utf-8")
            marketplace_before = (temp_portable / "plugins" / "marketplace.json").read_bytes()

            with mock.patch.object(build_plugins, "PORTABLE", temp_portable):
                with self.assertRaises(SystemExit) as ctx:
                    build_plugins.sync(check=True)
                self.assertIn("PORTABLE .agents OUT OF SYNC", str(ctx.exception))
                self.assertIn("skills/unregistered/SKILL.md", str(ctx.exception))
                self.assertIn("licenses/unregistered-LICENSE", str(ctx.exception))

                build_plugins.sync(check=False)
                self.assertFalse((temp_portable / "skills" / "unregistered").exists())
                self.assertFalse(rogue_license.exists())
                self.assertEqual(
                    (temp_portable / "plugins" / "marketplace.json").read_bytes(),
                    marketplace_before,
                )
                build_plugins.sync(check=True)


if __name__ == "__main__":
    unittest.main()
