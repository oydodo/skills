"""Distribution and headless-render smoke checks for pinned visual-explainer."""
from __future__ import annotations

import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "upstream/visual-explainer/plugins/visual-explainer"
BUNDLE = ROOT / "plugins/oydodo-skills"
OUTPUT = BUNDLE / "skills/visual-explainer"
PIN = "5f378868e0ea745a6284b51e710c390f0c76f72c"


class VisualExplainerTest(unittest.TestCase):
    def test_pinned_upstream_and_license(self):
        expected = subprocess.check_output(
            ["git", "-C", str(ROOT), "ls-tree", "HEAD", "--", "upstream/visual-explainer"],
            text=True,
        )
        self.assertIn(PIN, expected)
        self.assertTrue((ROOT / "upstream/visual-explainer/LICENSE").is_file())
        license_text = (ROOT / "upstream/visual-explainer/LICENSE").read_text(
            encoding="utf-8"
        )
        self.assertIn("MIT License", license_text)
        self.assertEqual(
            (BUNDLE / "licenses/visual-explainer-LICENSE").read_text(encoding="utf-8"),
            license_text,
        )
        self.assertTrue((OUTPUT / "kit/vendor/PELE-LICENSE").is_file())

    def test_registry_and_generated_packaging(self):
        catalog = yaml.safe_load((ROOT / "registry/skills.yaml").read_text(encoding="utf-8"))
        (item,) = [e for e in catalog["skills"] if e["name"] == "visual-explainer"]
        self.assertEqual(item["source"], "visual-explainer")
        self.assertEqual(
            item["skill_path"], "upstream/visual-explainer/plugins/visual-explainer"
        )
        self.assertTrue(
            isinstance(item.get("description_override"), str)
            and item["description_override"].strip()
        )

        source = (SOURCE / "SKILL.md").read_text(encoding="utf-8")
        generated = (OUTPUT / "SKILL.md").read_text(encoding="utf-8")
        match = re.match(r"\A---[ \t]*\n([\s\S]*?)\n---[ \t]*\n", generated)
        self.assertIsNotNone(match, "Missing generated frontmatter")
        header = yaml.safe_load(match.group(1))
        self.assertEqual(header["name"], "visual-explainer")
        self.assertTrue(isinstance(header.get("description"), str) and header["description"].strip())
        source_body = re.split(r"\A---[ \t]*\r?\n[\s\S]*?\r?\n---[ \t]*\r?\n", source, maxsplit=1)[1]
        self.assertEqual(source_body, generated[match.end():])

        self.assertTrue((OUTPUT / "kit/render.mjs").is_file())
        self.assertEqual(
            (OUTPUT / "kit/render.mjs").read_bytes(), (SOURCE / "kit/render.mjs").read_bytes()
        )
        self.assertTrue((OUTPUT / "references/style-guide.md").is_file())
        self.assertTrue((OUTPUT / "templates/slide-deck.html").is_file())
        metadata = yaml.safe_load(
            (OUTPUT / "agents/openai.yaml").read_text(encoding="utf-8")
        )
        self.assertEqual(metadata["interface"]["display_name"], "Visual Explainer")

    def test_not_in_global_hook(self):
        hook = json.loads((ROOT / "core/hooks.json").read_text(encoding="utf-8"))
        self.assertNotIn("visual-explainer", json.dumps(hook))

    @unittest.skipUnless(shutil.which("node"), "Node is needed for renderer smoke test")
    def test_headless_render_creates_readable_html(self):
        """Render real bundled assets without browser or network access."""
        with tempfile.TemporaryDirectory(prefix="visual-explainer-test-") as td:
            directory = Path(td)
            source = directory / "status.src.html"
            output = directory / "status.html"
            source.write_text(
                '<!doctype html><html lang="zh-CN" data-register="instrument">'
                '<head><title>项目进度可视化</title>'
                '<link rel="stylesheet" href="kit.css" data-ve-kit></head>'
                '<body><main><header><h1>10 of 12 tasks done</h1></header>'
                '<figure><ve-bars unit="t" max="12" '
                'label="10 of 12 tasks completed">'
                '<ve-bar value="10" hot>done</ve-bar>'
                '<ve-bar value="2">left</ve-bar></ve-bars>'
                '<figcaption>Ten tasks are done, two remain.</figcaption>'
                '</figure></main></body></html>',
                encoding="utf-8",
            )
            p = subprocess.run(
                ["node", str(OUTPUT / "kit/render.mjs"), str(source), "--no-check"],
                text=True,
                capture_output=True,
                timeout=20,
            )
            self.assertEqual(p.returncode, 0, p.stdout + "\n" + p.stderr)
            rendered = output.read_text(encoding="utf-8")
            self.assertIn("项目进度可视化", rendered)
            self.assertIn("<style data-ve-kit>", rendered)
            self.assertIn("<figcaption>", rendered)
            self.assertIn("<svg", rendered)


if __name__ == "__main__":
    unittest.main()
