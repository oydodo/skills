"""Packaging and metadata contract checks for the maintained CodeGraph skill."""
from __future__ import annotations

import json
from pathlib import Path
import re
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/codegraph/SKILL.md"
UPSTREAM = ROOT / "skills/codegraph/references/upstream.md"
METADATA = ROOT / "skills/codegraph/agents/openai.yaml"
BUNDLE = ROOT / "plugins/oydodo-skills"


class CodeGraphSkillContractTest(unittest.TestCase):
    def test_skill_frontmatter_and_metadata(self):
        value = SKILL.read_text(encoding="utf-8")
        match = re.match(r"\A---[ \t]*\n([\s\S]*?)\n---[ \t]*\n", value)
        self.assertIsNotNone(match, "Missing skill frontmatter")
        header = yaml.safe_load(match.group(1))
        self.assertEqual(header["name"], "codegraph")
        self.assertTrue(isinstance(header.get("description"), str) and header["description"].strip())
        info = yaml.safe_load(METADATA.read_text(encoding="utf-8"))
        self.assertEqual(info["interface"]["display_name"], "CodeGraph")

    def test_registry_and_packaging(self):
        catalog = yaml.safe_load((ROOT / "registry/skills.yaml").read_text(encoding="utf-8"))
        items = catalog["skills"]
        (entry,) = [s for s in items if s["name"] == "codegraph"]
        self.assertEqual(entry["source"], "maintained")
        self.assertEqual(entry["skill_path"], "skills/codegraph")

        generated = BUNDLE / "skills/codegraph"
        self.assertTrue((generated / "SKILL.md").is_file())
        self.assertTrue((generated / "agents/openai.yaml").is_file())
        self.assertEqual((generated / "references/upstream.md").read_bytes(), UPSTREAM.read_bytes())

        hook = json.loads((ROOT / "core/hooks.json").read_text(encoding="utf-8"))
        self.assertNotIn("codegraph install", json.dumps(hook))


if __name__ == "__main__":
    unittest.main()
