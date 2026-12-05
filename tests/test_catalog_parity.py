"""Generic catalog parity across registry/curation/profile/skills and CI mirror-edit guard."""
from __future__ import annotations

from pathlib import Path
import re
import unittest

import yaml

from scripts.build_plugins import GENERATED_DIRS, GENERATED_FILES, PORTABLE_DIRS, PORTABLE_FILES

ROOT = Path(__file__).resolve().parents[1]


class CatalogParityAndCIGuardTest(unittest.TestCase):
    def test_full_catalog_parity_across_registry_curation_profile_and_skills_dir(self):
        skills_doc = yaml.safe_load((ROOT / "registry/skills.yaml").read_text(encoding="utf-8"))
        entries = skills_doc["skills"]
        registry_by_name = {entry["name"]: entry for entry in entries}
        self.assertEqual(len(entries), len(registry_by_name), "Duplicate names in registry/skills.yaml")

        # 1. Parity with registry/curation.yaml
        curation = yaml.safe_load((ROOT / "registry/curation.yaml").read_text(encoding="utf-8"))
        curation_names = [name for group in curation["selected"].values() for name in group]
        self.assertEqual(len(curation_names), len(set(curation_names)), "Duplicate names in registry/curation.yaml")
        self.assertEqual(set(curation_names), set(registry_by_name), "skills.yaml and curation.yaml drifted")
        self.assertEqual(curation["selected_count"], len(registry_by_name))
        external_count = sum(1 for entry in entries if entry["source"] != "maintained")
        self.assertEqual(curation["selected_local_count"], external_count)

        # 2. Parity with profiles/core.yaml (names and exact skill_path)
        profile = yaml.safe_load((ROOT / "profiles/core.yaml").read_text(encoding="utf-8"))
        profile_items = [
            item
            for key, value in profile.items()
            if key.endswith("_skills") and isinstance(value, list)
            for item in value
        ]
        profile_by_name = {item["name"]: item for item in profile_items}
        self.assertEqual(len(profile_items), len(profile_by_name), "Duplicate names in profiles/core.yaml")
        self.assertEqual(set(profile_by_name), set(registry_by_name), "skills.yaml and profiles/core.yaml drifted")
        for name, entry in registry_by_name.items():
            with self.subTest(profile_skill=name):
                self.assertEqual(
                    profile_by_name[name]["path"],
                    entry["skill_path"],
                    f"Path mismatch between skills.yaml and profiles/core.yaml for {name}",
                )
                self.assertTrue((ROOT / entry["skill_path"] / "SKILL.md").is_file(), f"Missing SKILL.md for {name}")

        # 3. Parity with every directory under skills/*/ (no orphan maintained dirs, valid SKILL.md + openai.yaml)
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

    def test_verify_plugins_workflow_blocks_hand_edited_mirrors_before_write(self):
        workflow = yaml.safe_load((ROOT / ".github/workflows/verify-plugins.yml").read_text(encoding="utf-8"))
        # PyYAML 1.1 parses unquoted `on:` as boolean True.
        triggers = workflow.get("on", workflow.get(True))
        pr_paths = set(triggers["pull_request"]["paths"])
        for required_path in (
            "plugins/oydodo-skills/**",
            ".agents/skills/**",
            "registry/skills.yaml",
            "registry/curation.yaml",
            "profiles/core.yaml",
        ):
            self.assertIn(required_path, pr_paths, f"verify-plugins.yml missing PR trigger path: {required_path}")

        steps = workflow["jobs"]["verify"]["steps"]
        check_before_write_idx = None
        write_idx = None
        for idx, step in enumerate(steps):
            run = step.get("run", "")
            if "build_plugins.py --check" in run and "build_plugins.py --write" not in run:
                check_before_write_idx = idx
            if "build_plugins.py --write" in run:
                write_idx = idx
                break

        self.assertIsNotNone(write_idx, "verify-plugins.yml must keep the build_plugins.py --write step")
        self.assertIsNotNone(
            check_before_write_idx,
            "verify-plugins.yml must check PR-modified generated mirrors with --check BEFORE --write",
        )
        self.assertLess(check_before_write_idx, write_idx)

        guard_step = steps[check_before_write_idx]
        guard_run = guard_step["run"]
        self.assertIn("git diff --name-only", guard_run)
        for mirror_path in (
            *(f".agents/{item}" for item in (*PORTABLE_DIRS, *PORTABLE_FILES)),
            *(f"plugins/oydodo-skills/{item}" for item in (*GENERATED_DIRS, *GENERATED_FILES)),
        ):
            self.assertIn(mirror_path, guard_run, f"CI mirror guard missing generated path: {mirror_path}")

    def test_handoff_retired_without_dangling_references(self):
        self.assertFalse((ROOT / "HANDOFF.md").exists(), "Obsolete HANDOFF.md must remain retired")
        for doc in ("AGENTS.md", "PRODUCT.md", "README.md", "docs/skill-lifecycle.md"):
            self.assertNotIn("HANDOFF.md", (ROOT / doc).read_text(encoding="utf-8"), f"Dangling HANDOFF ref in {doc}")


if __name__ == "__main__":
    unittest.main()
