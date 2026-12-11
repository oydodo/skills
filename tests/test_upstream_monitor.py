"""Contract: submodule inventory and Dependabot monitoring must match curated sources."""
from __future__ import annotations

from configparser import ConfigParser
from pathlib import Path
import subprocess
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
DEPENDABOT = ROOT / ".github/dependabot.yml"
REMOVED_SUBMODULES = {
    "upstream/addyosmani-agent-skills",
    "upstream/mattpocock-skills",
    "upstream/ponytail",
    "upstream/technical-language-skill",
    "upstream/technical-writing",
    "upstream/visual-explainer",
    "upstream/wondelai-skills",
}


class UpstreamMonitorContractTest(unittest.TestCase):
    def test_removed_third_party_submodules_are_absent(self):
        module_config = ConfigParser(interpolation=None)
        module_config.read(ROOT / ".gitmodules", encoding="utf-8")
        declared_paths = {module_config[section]["path"] for section in module_config.sections()}
        self.assertTrue(
            declared_paths.isdisjoint(REMOVED_SUBMODULES),
            f"Removed third-party submodules still declared in .gitmodules: {declared_paths & REMOVED_SUBMODULES}",
        )

        # Verify no gitlink remains in the index for removed submodules.
        index_rows = subprocess.check_output(
            ["git", "-C", str(ROOT), "ls-files", "--stage", "--", "upstream"],
            text=True,
        ).splitlines()
        indexed_paths = {row.split("\t", 1)[1] for row in index_rows if "\t" in row}
        self.assertTrue(
            indexed_paths.isdisjoint(REMOVED_SUBMODULES),
            f"Removed third-party gitlinks still in index: {indexed_paths & REMOVED_SUBMODULES}",
        )

        catalog = yaml.safe_load((ROOT / "registry/skills.yaml").read_text(encoding="utf-8"))
        active_sources = {item["source"] for item in catalog["skills"] if item["source"] != "maintained"}
        self.assertNotIn("deepseek-harness", active_sources)

    def test_dependabot_contract_matches_curated_submodule_count(self):
        catalog = yaml.safe_load((ROOT / "registry/skills.yaml").read_text(encoding="utf-8"))
        sources = {item["source"] for item in catalog["skills"] if item["source"] != "maintained"}
        selected = {catalog["upstreams"][source]["module_path"] for source in sources}

        if not selected:
            self.assertFalse(
                DEPENDABOT.exists(),
                "Do not keep an empty or uncurated .github/dependabot.yml when no curated submodules exist",
            )
            return

        self.assertTrue(DEPENDABOT.is_file(), "Curated submodules exist without .github/dependabot.yml")
        config = yaml.safe_load(DEPENDABOT.read_text(encoding="utf-8"))
        self.assertEqual(config["version"], 2)
        (job,) = config["updates"]
        self.assertEqual(job["package-ecosystem"], "gitsubmodule")
        self.assertEqual(job["directory"], "/")
        self.assertEqual(job["schedule"]["interval"], "weekly")
        self.assertEqual(job["schedule"]["timezone"], "Asia/Taipei")

        wanted = {entry["dependency-name"] for entry in job["allow"]}
        self.assertEqual(len(wanted), len(job["allow"]))
        self.assertEqual(wanted, selected, "Dependabot allow list drifted from selected sources")
        self.assertNotIn("upstream/deepseek-harness", wanted)
        self.assertNotIn("auto-merge", job)
        self.assertGreater(job["open-pull-requests-limit"], 0)


if __name__ == "__main__":
    unittest.main()
