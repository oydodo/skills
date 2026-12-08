"""Check curated Matt skills, source pin and cross-runtime invocation metadata."""
from __future__ import annotations

from pathlib import Path
import re
import subprocess
import unittest

import yaml

from scripts.build_plugins import normalized_skill

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "upstream/mattpocock-skills"
BUNDLE = ROOT / "plugins/oydodo-skills"
PIN = "59db609eb1e18aaf59b63284d0e52255aff0c63c"
MATT_QUALITY_SKILLS = {
    "writing-for-agents": "skills/productivity/writing-for-agents",
    "diagnosing-bugs": "skills/engineering/diagnosing-bugs",
    "retro": "skills/engineering/retro",
}


class MattQualitySkillsTest(unittest.TestCase):
    def test_pinned_matt_submodule_and_registry(self):
        pinned = subprocess.check_output(
            ["git", "-C", str(ROOT), "ls-tree", "HEAD", "--", "upstream/mattpocock-skills"],
            text=True,
        )
        self.assertIn(PIN, pinned)
        registry = yaml.safe_load((ROOT / "registry/skills.yaml").read_text(encoding="utf-8"))
        by_name = {e["name"]: e for e in registry["skills"]}
        for name, source_path in MATT_QUALITY_SKILLS.items():
            with self.subTest(name=name):
                item = by_name[name]
                self.assertEqual(item["source"], "mattpocock")
                self.assertEqual(item["skill_path"], f"upstream/mattpocock-skills/{source_path}")
                self.assertTrue(isinstance(item.get("description_override"), str) and item["description_override"].strip())

    def test_normalize_preserves_claude_manual_only_and_body(self):
        for name, rel in MATT_QUALITY_SKILLS.items():
            with self.subTest(name=name):
                original = (SOURCE / rel / "SKILL.md").read_bytes()
                generated = normalized_skill(original, name, "Narrowed description").decode("utf-8")
                self.assertIn('description: "Narrowed description"', generated)
                original_text = original.decode("utf-8")
                original_body = re.split(r"\A---\s*\n[\s\S]*?\n---\s*\n", original_text, maxsplit=1)[1]
                generated_body = re.split(r"\A---\s*\n[\s\S]*?\n---\s*\n", generated, maxsplit=1)[1]
                self.assertEqual(original_body, generated_body)
                self.assertEqual("disable-model-invocation: true" in generated, name == "retro")
        self.assertIn(
            "disable-model-invocation: true",
            normalized_skill(
                (SOURCE / "skills/engineering/retro/SKILL.md").read_bytes(),
                "retro",
                None,
            ).decode("utf-8"),
        )
        with self.assertRaises(ValueError):
            normalized_skill(
                b"---\nname: retro\ndescription: Test\ndisable-model-invocation: manual\n---\nBody",
                "retro",
                None,
            )

    def test_bundles_license_resources_and_invocation_policy(self):
        lic = (SOURCE / "LICENSE").read_bytes()
        self.assertIn(b"MIT License", lic)
        for name in MATT_QUALITY_SKILLS:
            with self.subTest(name=name):
                packaged = BUNDLE / "skills" / name
                self.assertTrue((packaged / "SKILL.md").is_file())
                self.assertEqual((BUNDLE / "licenses" / f"{name}-LICENSE").read_bytes(), lic)
        self.assertEqual(
            (BUNDLE / "skills/writing-for-agents/SKILL-MECHANICS.md").read_bytes(),
            (SOURCE / "skills/productivity/writing-for-agents/SKILL-MECHANICS.md").read_bytes(),
        )
        self.assertEqual(
            (BUNDLE / "skills/diagnosing-bugs/scripts/hitl-loop.template.sh").read_bytes(),
            (SOURCE / "skills/engineering/diagnosing-bugs/scripts/hitl-loop.template.sh").read_bytes(),
        )

        registry = yaml.safe_load((ROOT / "registry/skills.yaml").read_text(encoding="utf-8"))
        entries = registry["skills"]
        expected_licenses = {
            f"{entry['name']}-LICENSE" for entry in entries if entry["source"] != "maintained"
        }
        actual_licenses = {p.name for p in (BUNDLE / "licenses").iterdir() if p.is_file()}
        self.assertEqual(actual_licenses, expected_licenses)

        explicit_only = {"retro", "context-audit"}
        all_names = {entry["name"] for entry in entries}
        self.assertTrue(explicit_only <= all_names)
        for name in sorted(explicit_only):
            with self.subTest(explicit_only=name):
                front = (BUNDLE / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                header = yaml.safe_load(front.split("---", 2)[1])
                self.assertIs(header.get("disable-model-invocation"), True)
                meta = yaml.safe_load((BUNDLE / "skills" / name / "agents/openai.yaml").read_text(encoding="utf-8"))
                self.assertIs(meta["policy"]["allow_implicit_invocation"], False)
        for name in sorted(all_names - explicit_only):
            with self.subTest(model_invocable=name):
                front = (BUNDLE / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                header = yaml.safe_load(front.split("---", 2)[1])
                self.assertNotIn("disable-model-invocation", header)
                meta = yaml.safe_load((BUNDLE / "skills" / name / "agents/openai.yaml").read_text(encoding="utf-8"))
                self.assertIsNot(meta.get("policy", {}).get("allow_implicit_invocation"), False)


if __name__ == "__main__":
    unittest.main()
