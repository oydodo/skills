"""Contract: zero-submodule invariant and Dependabot consistency."""
from __future__ import annotations

from configparser import ConfigParser
from pathlib import Path
import subprocess
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
DEPENDABOT = ROOT / ".github/dependabot.yml"
GITMODULES = ROOT / ".gitmodules"


class UpstreamMonitorContractTest(unittest.TestCase):
    def test_zero_submodules_and_no_gitlinks_when_registry_is_maintained_only(self):
        catalog = yaml.safe_load((ROOT / "registry/skills.yaml").read_text(encoding="utf-8"))
        active_sources = {item["source"] for item in catalog["skills"] if item["source"] != "maintained"}
        self.assertFalse(active_sources, f"Unexpected non-maintained sources: {active_sources}")

        # Verify zero gitlink entries (mode 160000) anywhere in the repository index.
        staged = subprocess.check_output(
            ["git", "-C", str(ROOT), "ls-files", "--stage"],
            text=True,
        ).splitlines()
        gitlinks = [row for row in staged if row.startswith("160000 ")]
        self.assertEqual(gitlinks, [], f"Repository must remain submodule-free, found gitlinks: {gitlinks}")
        self.assertFalse(GITMODULES.exists(), ".gitmodules must not remain when repository has zero submodules")
        self.assertFalse((ROOT / "scripts/checkout-dsh-skills.sh").exists())

    def test_dependabot_contract_matches_curated_submodule_count(self):
        catalog = yaml.safe_load((ROOT / "registry/skills.yaml").read_text(encoding="utf-8"))
        upstreams = catalog.get("upstreams") or {}
        sources = {item["source"] for item in catalog["skills"] if item["source"] != "maintained"}
        selected = {upstreams[source]["module_path"] for source in sources}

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
        module_config = ConfigParser(interpolation=None)
        module_config.read(GITMODULES, encoding="utf-8")
        declared_paths = {module_config[section]["path"] for section in module_config.sections()}
        self.assertTrue(wanted <= declared_paths)
        self.assertNotIn("auto-merge", job)
        self.assertGreater(job["open-pull-requests-limit"], 0)


if __name__ == "__main__":
    unittest.main()
